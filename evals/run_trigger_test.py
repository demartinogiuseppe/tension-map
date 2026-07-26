#!/usr/bin/env python3
"""Windows-compatible trigger calibration runner.

Runs each eval prompt in a clean `claude -p` session where the skill is
installed under <project>/.claude/skills/<name>/, and records whether the
Skill tool was invoked for that skill.

skill-creator's run_eval.py uses select() on pipes, which is POSIX-only, so
this is the same idea reimplemented with threads.
"""

import argparse
import json
import os
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

PRINT_LOCK = threading.Lock()


def run_one(prompt, skill_name, project_root, settings, model, timeout):
    cmd = [
        "claude", "-p", prompt,
        "--output-format", "stream-json",
        "--verbose",
        "--model", model,
        "--settings", settings,
    ]
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
    proc = subprocess.Popen(
        cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        cwd=project_root, env=env, bufsize=1,
        universal_newlines=True, encoding="utf-8", errors="replace",
    )
    verdict = {"triggered": None, "first_tool": None, "error": None}
    start = time.time()

    def reader():
        try:
            for line in proc.stdout:
                line = line.strip()
                if not line:
                    continue
                try:
                    ev = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if ev.get("type") == "assistant":
                    content = ev.get("message", {}).get("content", [])
                    tools = [c for c in content if c.get("type") == "tool_use"]
                    texts = [c for c in content if c.get("type") == "text"
                             and c.get("text", "").strip()]
                    for t in tools:
                        if verdict["first_tool"] is None:
                            verdict["first_tool"] = t.get("name")
                        if t.get("name") == "Skill" and skill_name in str(
                                t.get("input", {}).get("skill", "")):
                            verdict["triggered"] = True
                            return
                        if t.get("name") == "Read" and skill_name in str(
                                t.get("input", {}).get("file_path", "")):
                            verdict["triggered"] = True
                            return
                    if tools:
                        # some other tool: skill was not the first move
                        verdict["triggered"] = False
                        return
                    if texts:
                        verdict["triggered"] = False
                        return
                elif ev.get("type") == "result":
                    if verdict["triggered"] is None:
                        verdict["triggered"] = False
                    return
        except Exception as e:  # noqa: BLE001
            verdict["error"] = repr(e)

    t = threading.Thread(target=reader, daemon=True)
    t.start()
    t.join(timeout)
    if proc.poll() is None:
        proc.kill()
        proc.wait()
    if verdict["triggered"] is None:
        verdict["triggered"] = False
        verdict["error"] = verdict["error"] or "timeout"
    verdict["seconds"] = round(time.time() - start, 1)
    return verdict


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--eval-set", required=True)
    ap.add_argument("--skill-name", required=True)
    ap.add_argument("--project-root", required=True)
    ap.add_argument("--settings", required=True)
    ap.add_argument("--model", default="claude-opus-5")
    ap.add_argument("--runs", type=int, default=3)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--timeout", type=int, default=180)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    data = json.loads(Path(args.eval_set).read_text(encoding="utf-8"))
    if isinstance(data, dict):
        items = ([{"id": x["id"], "query": x["prompt"], "should_trigger": True}
                  for x in data.get("should_trigger", [])] +
                 [{"id": x["id"], "query": x["prompt"], "should_trigger": False}
                  for x in data.get("should_not_trigger", [])])
    else:
        items = [{"id": i + 1, "query": x["query"],
                  "should_trigger": x["should_trigger"]}
                 for i, x in enumerate(data)]

    jobs = []
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {}
        for item in items:
            for r in range(args.runs):
                f = ex.submit(run_one, item["query"], args.skill_name,
                              args.project_root, args.settings, args.model,
                              args.timeout)
                futs[f] = (item, r)
        for f in as_completed(futs):
            item, r = futs[f]
            try:
                v = f.result()
            except Exception as e:  # noqa: BLE001
                v = {"triggered": False, "error": repr(e), "seconds": 0}
            jobs.append({"id": item["id"], "run": r,
                         "should_trigger": item["should_trigger"], **v})
            with PRINT_LOCK:
                mark = "T" if v["triggered"] else "."
                print(f"  id={item['id']:>2} run={r} -> {mark} "
                      f"({v['seconds']}s{' ' + v['error'] if v.get('error') else ''})",
                      file=sys.stderr, flush=True)

    by_id = {}
    for j in jobs:
        by_id.setdefault(j["id"], []).append(j)
    results = []
    for item in items:
        runs = by_id.get(item["id"], [])
        rate = sum(1 for r in runs if r["triggered"]) / max(len(runs), 1)
        ok = (rate >= 0.5) if item["should_trigger"] else (rate < 0.5)
        results.append({
            "id": item["id"], "should_trigger": item["should_trigger"],
            "trigger_rate": rate, "runs": len(runs), "pass": ok,
            "query": item["query"],
        })
    results.sort(key=lambda r: r["id"])
    tp = sum(1 for r in results if r["should_trigger"] and r["pass"])
    tn = sum(1 for r in results if not r["should_trigger"] and r["pass"])
    fn = sum(1 for r in results if r["should_trigger"] and not r["pass"])
    fp = sum(1 for r in results if not r["should_trigger"] and not r["pass"])
    out = {"skill_name": args.skill_name, "model": args.model,
           "runs_per_query": args.runs,
           "confusion": {"true_positive": tp, "true_negative": tn,
                         "false_negative": fn, "false_positive": fp},
           "summary": {"passed": tp + tn, "total": len(results)},
           "results": results, "raw": jobs}
    Path(args.out).write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(json.dumps(out["confusion"]), file=sys.stderr)
    print(f"PASSED {tp + tn}/{len(results)}", file=sys.stderr)


if __name__ == "__main__":
    main()

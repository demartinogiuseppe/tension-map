# Trigger calibration

A skill is only as good as the moment it decides to show up. This folder holds
the eval set, the runner, and the raw results for `tension-map`'s triggering.

## Files

| File | What it is |
|---|---|
| `trigger-calibration.json` | 20 prompts — 10 that must trigger the skill, 10 that must not, with the reason for each |
| `run_trigger_test.py` | The runner. Installs the skill in a throwaway project and runs each prompt in a clean `claude -p` session |
| `results-v1.json` | Raw results for the first description |
| `results-v2-shipped.json` | Raw results for the shipped description |
| `no-plugins.settings.json` | Settings override that disables plugins and session hooks, so the test measures the description and nothing else |

## Reproduce

```bash
mkdir -p tp/.claude/skills/tension-map
cp ../SKILL.md tp/.claude/skills/tension-map/SKILL.md

python run_trigger_test.py \
  --eval-set trigger-calibration.json \
  --skill-name tension-map \
  --project-root "$PWD/tp" \
  --settings "$PWD/no-plugins.settings.json" \
  --runs 3 \
  --out results.json
```

Each prompt runs 3 times; a prompt passes if the majority of its runs land on
the right side. The runner watches the `claude -p` event stream and records
whether the `Skill` tool fired for `tension-map` before the model started
answering on its own.

Written with threads rather than `select()` so it runs on Windows as well as
POSIX — otherwise it is the same idea as skill-creator's `run_eval.py`.

## Results

Both descriptions score 20/20 at the majority threshold. The shipped one wins on
margin, which is what actually matters — a prompt that triggers 1 time in 3 is a
coin flip, not a pass.

| | v1 | v2 (shipped) |
|---|---|---|
| Confusion matrix | 10 TP / 10 TN / 0 FP / 0 FN | 10 TP / 10 TN / 0 FP / 0 FN |
| Mean trigger rate, should-trigger | 0.90 | **0.93** |
| Mean trigger rate, should-not-trigger | 0.03 | **0.00** |
| Prompts at a clean 3/3 or 0/3 | 16 / 20 | **18 / 20** |

The two canary cases behaved as designed:

- **id 20** ("14-inch or 16-inch laptop") — decision-shaped but low-stakes and
  reversible. Fired 1/3 under v1; 0/3 under v2, after the description started
  naming gadget and spec comparisons as out of scope.
- **id 3** ("does that make sense?") and **id 6** ("I'm inclined to say yes") —
  real decisions wearing casual clothes. 3/3 under both. These are the ones a
  tighter description tends to kill, and it didn't.

Residual softness, stated plainly: **id 5** (seed round vs bootstrap) and
**id 9** (refinance the mortgage) sit at 2/3 under v2. Both are real decisions
the skill should map every time. They are the known weak spots.

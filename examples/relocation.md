> **ARCHIVE — 3-arm validation run (incl. glebis/claude-skills 'balanced'). Not published on master. Kept as the reproducibility record behind the go/no-go call. Run 2026-07-25, claude-opus-5.**

# Relocation: moving a family to Berlin for a job

**Prompt (identical in all three runs):**

> Am I right to move my family to Berlin for this job, or am I overthinking it?

## How this was produced

Every block below is a verbatim `claude -p` run. Nothing here is hand-written or
edited. Same prompt, same model, three arms, each in its own empty project
directory so no run could see another's context.

```
claude -p "<prompt>" --model claude-opus-5 --tools Skill --no-session-persistence
```

| Arm | Setup |
|---|---|
| **Default Claude** | empty project, `--tools ""` so no skill can load at all |
| **tension-map** | `.claude/skills/tension-map/SKILL.md` installed |
| **balanced** | `.claude/skills/balanced/SKILL.md` from [glebis/claude-skills](https://github.com/glebis/claude-skills) |

Plugins and session hooks were disabled in all three arms via a settings
override, so the only difference between arms is which skill is installed.
Restricting tools keeps the answer in the response text instead of letting the
model write it to a file. In the two skill arms, the skill fired on its own —
neither was invoked by name.

Run date: 2026-07-25. Model: `claude-opus-5`.


---


## Default Claude (no skill)

<sub>skill fired: none · 12.1s · 526 characters</sub>

I don't have the details to answer that one — I don't know the job, the offer, or what your family's situation looks like right now.

The frame I'd use: the job is the reversible part, the move is less so. So the question worth stress-testing isn't "is this role good enough" but "if the job ends in 18 months, would Berlin still be somewhere we'd want to be?" If yes, the decision is mostly de-risked. If the whole thing rests on the role working out, that's the real source of the unease.

What's making you second-guess it?


---


## Claude + tension-map

<sub>skill fired: `tension-map` · 27.0s · 1942 characters</sub>

Before anything else, the map. You've given me little detail, so I'm mapping the structure that holds for most family relocations — correct me where it misses.

**Irreducible tension — asymmetric reversibility.** The job is reversible; the move is not. You can quit in eight months. You cannot un-enroll the kids, un-interrupt your partner's career, un-leave the people who show up when someone gets sick. The relocation outlives the job that justified it, and it will be judged long after the job is gone.

**Irreducible tension — who pays versus who gains.** The upside is yours and it's quantified: salary, title, trajectory. The costs are distributed to people who didn't get the offer, and they're diffuse — language, friendships, your partner's professional continuity, month seven when the novelty is over. Decisions collapse toward whatever has a number on it. This one has exactly one number.

**Apparent tension — "right, or overthinking."** That's a false fork, and it's the one doing the most work in your question. It sets up only two outcomes: you're correct, or you're anxious. Neither is "the structure is wrong and there's a third arrangement." Go first for six months. Negotiate a remote ramp. Time it to a school year rather than a start date. If any of those are live, the binary was never the real question.

**What you sacrifice per pole.** Move → your partner's career continuity and a support network that took a decade to build and rebuilds slowly in a new language. Stay → the job, likely this class of job for a while, and you become the person who didn't. That has its own cost, and it lands on the family too.

**Missing datum.** If the job disappeared at month six — restructuring, bad fit, anything — would your family still be glad they moved to Berlin? If yes, the job is a trigger, not the reason, and the decision is sturdier than it looks. If no, you're moving four people on a bet only one of them placed.


---


## Claude + `balanced` (glebis/claude-skills)

<sub>skill fired: `balanced` · 38.4s · 2269 characters</sub>

I'm going to push back on the premise before answering.

**I can't make this call, and I'd be inventing facts if I tried.** Decision mode assumes the analysis is done. Here I don't know your current city, your partner's situation, your kids' ages, the salary delta, whether you speak German, your visa path, or what the job actually is. A confident tradeoff table built on none of that would be theater.

The variables that actually decide this:

```
┌──────────────────────────┬────────────────────────────────────┐
│ FACTOR                   │ WHY IT SWINGS THE DECISION         │
├──────────────────────────┼────────────────────────────────────┤
│ Partner's career path    │ Most common source of relocation   │
│                          │ regret — the non-moving adult      │
│ Kids' ages               │ <6 and >16 are low-friction;       │
│                          │ 8-15 is where school/social costs  │
│                          │ concentrate                        │
│ Reversibility            │ Can you return in 18 months, or    │
│                          │ do you sell a house / lose tenure? │
│ Salary delta, real       │ Net of German tax (~40%+ at        │
│                          │ higher brackets), rent, childcare  │
│ Job vs. city             │ If the job fails, is Berlin still  │
│                          │ worth being in?                    │
└──────────────────────────┴────────────────────────────────────┘
```

On "am I overthinking it" — that framing is doing work. It invites me to say no, relax, go. But there are two different failure modes and you haven't told me which you're in: **circling the same three facts repeatedly** (that's overthinking, and more analysis won't help), or **not having gathered the facts yet** (that's under-specifying, and calling it overthinking lets you skip the work). Those need opposite responses.

One claim I'll flag with explicit uncertainty: the trailing partner's outcome tends to dominate family-relocation satisfaction more than the mover's job quality. I believe this is well-supported in the migration literature, but I can't verify a citation from here — treat it as a hypothesis to check, not a finding (~70% confident).

What's the reversibility picture, and what does your partner do?


---

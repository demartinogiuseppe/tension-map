# Relocation: moving a family to Berlin for a job

**Prompt (identical in both runs):**

> Am I right to move my family to Berlin for this job, or am I overthinking it?

## How this was produced

Both blocks below are verbatim `claude -p` runs. Nothing here is hand-written or
edited. Same prompt, same model, two arms, each in its own empty project
directory so neither run could see the other's context.

```
claude -p "<prompt>" --model claude-opus-5 --tools Skill --no-session-persistence
```

| Arm | Setup |
|---|---|
| **Default Claude** | empty project, `--tools ""` so no skill can load at all |
| **tension-map** | `.claude/skills/tension-map/SKILL.md` installed |

Plugins and session hooks were disabled in both arms via a settings override, so
the only difference between them is whether the skill is installed. Restricting
tools keeps the answer in the response text instead of letting the model write it
to a file. In the tension-map arm the skill fired on its own — it was not invoked
by name.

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

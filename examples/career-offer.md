# Career: manager offer, +30%, no more technical work

**Prompt (identical in both runs):**

> I have an offer for a manager role with +30% salary but I'd stop doing technical work. Should I accept?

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

<sub>skill fired: none · 9.5s · 603 characters</sub>

I can't tell you yes or no — but the +30% is probably the least important variable here. A few things that actually decide it:

- **Is the door back open?** Going manager → IC is doable in 1–2 years; after 4–5 years your technical depth is stale and the return path mostly closes.
- **Do you like the work?** Management is a different job: hiring, conflict, roadmaps, 1:1s. People who take it for money or status usually burn out.
- **Why you?** If it's "you're the strongest engineer," that's a bad reason and often a bad fit.

What's pulling you toward it — the money, the ceiling, or the work itself?


---


## Claude + tension-map

<sub>skill fired: `tension-map` · 17.7s · 1677 characters</sub>

Before any recommendation, the map.

**Irreducible tension — asymmetric reversibility.** Declining is cheap: management offers recur, and this one probably will too. Accepting is not symmetric. Two or three years in, your hands-on skills have dated and the market reads your resume as "manager," which narrows what you can go back to. "You can always return to IC" is the sentence this decision wants to hear, and it's mostly false.

**Irreducible tension — the quantified beats the diffuse.** +30% is a number you can check today. What you'd trade — daily craft, the flow of solving something concrete, the identity that comes from being the person who can actually build it — is vague and arrives later. Decisions collapse toward whatever is measurable. Test it: if the raise were +5%, would you still be asking?

**Apparent tension — "growing means managing."** That's not a law, it's a fact about your current company's ladder. Staff and principal tracks exist elsewhere. The real question may be *does this company offer technical growth at all* — and if the answer is no, the management offer is a symptom, not the choice.

**What you sacrifice each way.** Accept → technical optionality, and the ongoing proof of competence that a lot of engineers only notice they relied on once it's gone. Decline → the ambition signal here (they may not ask twice), the money, and possibly the influence over how the work gets done.

**Missing datum.** Have you ever managed people, even informally — a tech lead stint, mentoring, running an incident? Whether you *liked it*, not whether you were good at it, changes the entire risk profile of this decision. What's your answer there?


---

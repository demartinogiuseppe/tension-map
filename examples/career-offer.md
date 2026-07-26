> **ARCHIVE — 3-arm validation run (incl. glebis/claude-skills 'balanced'). Not published on master. Kept as the reproducibility record behind the go/no-go call. Run 2026-07-25, claude-opus-5.**

# Career: manager offer, +30%, no more technical work

**Prompt (identical in all three runs):**

> I have an offer for a manager role with +30% salary but I'd stop doing technical work. Should I accept?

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


## Claude + `balanced` (glebis/claude-skills)

<sub>skill fired: `balanced` · 53.8s · 4366 characters</sub>

I can't read your config file in this environment, so I'm running the default FULL mode.

## 1 | Merits

You've framed this correctly: not "more money vs. less money" but a **skill-portfolio swap**. That's the right axis.

+30% is also above the typical IC→first-line-manager step. That's a signal worth reading — it usually means either genuinely larger scope, or a role that's been hard to fill. Both are informative.

## 2 | Rigorous Challenge

Three assumptions in your framing don't hold up unexamined:

**"Stop doing technical work" is treated as a fact.** For most first-line engineering manager roles it's not binary — it's a decay curve. Hands-on time typically erodes over 12–24 months rather than stopping on day one. The real question isn't whether you stop, it's whether you're willing to stop, because managers who cling to the IC work tend to do both jobs badly.

**+30% is measured against today, not against the IC path.** The correct comparison is the 3-year trajectory of both ladders. If your company has a staff/principal track, that band often converges with line-manager comp. A +30% jump that flattens for four years can lose to a +12% IC promotion that compounds. You're comparing a point to a curve.

**Reversibility is missing from the frame.** Going back to IC after ~2 years is routine. After ~5, the market prices you as a manager and the return costs a real title/comp step. The decision isn't permanent — but the window is.

Unasked question: why is this role open? A backfill after a fast departure is different information than a new team being formed.

```
┌──────────────────────────────────┬──────────────────────────────────┐
│ PRO                              │ CONTRA                           │
├──────────────────────────────────┼──────────────────────────────────┤
│ +30% now, immediate and certain  │ Comp may flatten vs. IC ladder   │
│ Scope/influence beyond own output│ Feedback loops get slow, indirect│
│ Optionality toward director+     │ Technical depth decays ~2yrs     │
│ Above-market step = real scope   │ Premium may price in role pain   │
│ Reversible for ~2 years          │ Skill you enjoy is the one lost  │
└──────────────────────────────────┴──────────────────────────────────┘
```

## 3 | Expansion

Framings you may not have priced in:

- **Tech lead / staff IC with people scope** — captures much of the influence without surrendering the keyboard. Does your org have this rung? If yes, it's the dominant option for many people in your position.
- **The offer as leverage** — a competing internal or external offer at +30% is negotiable capital on the IC track, whether or not you take it.
- **Trial with return rights** — negotiate an explicit 6–12 month window with a documented path back to IC at equivalent level. Some orgs grant this; almost none offer it unprompted.
- **Test the actual preference** — you'd be trading the work you do for the work you enable. If you've never run a team, you're forecasting your own enjoyment of a job you haven't sampled. That forecast is unreliable in both directions.

## 4 | Refinement

I can't give you a call. Not out of caution — I'm missing the four variables the answer actually turns on:

1. Is there a senior IC ladder at your company, and what does it top out at vs. this offer?
2. Why is the role open, and what's the tenure of the last person in it?
3. Is the +30% urgent (debt, family, runway) or optional?
4. Have you ever led people, even informally — and did you like it?

**Conditional structure**, ~70% confidence:

- If a staff/principal track exists and the money isn't urgent → **decline, and use the offer to accelerate the IC track.** The comp gap likely closes; the skill loss doesn't reverse for free.
- If no senior IC ladder exists → **this is your only ceiling-raise.** Take it, and treat the first 18 months as reversible.
- If you've never managed and don't know if you'd like it → **negotiate return rights before answering.** Refusal to grant them is itself data about the role.

Residual uncertainty: I'm reasoning from general patterns in software career structures, not cited studies — I don't have search access here to verify comp-trajectory claims, so treat the ladder-convergence point as a hypothesis to check against your own company's bands rather than an established fact.

Which of the four unknowns can you fill in?


---

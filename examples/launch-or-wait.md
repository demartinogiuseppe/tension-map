# Launch or wait: raise a seed round now, or bootstrap another year

**Prompt (identical in both runs):**

> Should I raise a seed round now or bootstrap for another year?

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

<sub>skill fired: none · 12.6s · 719 characters</sub>

I don't have any context on your situation — the working directory is empty and I have no file access in this session, so I can't check for notes on your company.

Short version: the decision usually turns on one thing — whether capital is currently the binding constraint on growth. If you have demand you can't serve or a hire that would visibly move revenue, raise now; if the next year is mostly about finding product-market fit, bootstrapping buys you a much better story and valuation later.

The tradeoff: raising now costs dilution at today's (lower) numbers and puts you on a growth clock. Waiting risks running the round while the market or your runway is worse.

What's your runway and growth rate right now?


---


## Claude + tension-map

<sub>skill fired: `tension-map` · 20.3s · 2379 characters</sub>

Before any recommendation, the map of this decision.

**Irreducible tension — asymmetric reversibility.** Bootstrapping another year stays reversible; you can raise later, usually on better terms if the year goes well. Raising is not reversible in the direction people assume. Once there's preferred stock, a board seat, and an implicit 10x expectation on the cap table, "we'll just grow steadily and stay profitable" stops being an available outcome — not because anyone forbids it, but because a $2M seed makes a $15M acquisition a failure. You're not buying money, you're selling the option to stay small.

**Irreducible tension — capital is priced today, dilution is paid later.** The round is quantified and immediate: a number, a runway, a press moment. What it costs is diffuse — ownership at exit, pace you can't unwind, hires you must keep paying, a story you must keep telling. Decisions collapse toward the quantified side. Worth asking: if the money arrived with zero dilution and zero board, would you still want it? If yes, the constraint is real. If no, you may be buying validation.

**Apparent tension — "raise now or wait a year."** This smuggles in two false forks. First, that raising is a single event rather than a spectrum — revenue-based financing, a small angel round, a strategic customer prepayment, and venture debt all sit between the poles. Second, that timing is the variable. The market rewards traction, not calendars; a year of waiting only improves your terms if the year produces metrics you can't produce now. If the next twelve months look like the last twelve, "wait" isn't a strategy, it's a deferral.

**What you sacrifice per pole.** Raise → ownership, the freedom to define your own success threshold, and the option to run a good $3M-a-year business. You inherit a clock. Bootstrap → speed, and specifically the categories where speed is the whole game. If a funded competitor can buy the market before you earn it, the year you saved cost you the category.

**Missing datum.** Is there a specific thing you cannot do without the money — a hire, a market window, a runway cliff — or is the money meant to make the path less uncertain? Concrete constraint means the round has a job to do. Diffuse uncertainty means the round is being asked to resolve something capital doesn't resolve, and you'll have a board watching while it doesn't.


---

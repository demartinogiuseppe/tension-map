> **ARCHIVE — 3-arm validation run (incl. glebis/claude-skills 'balanced'). Not published on master. Kept as the reproducibility record behind the go/no-go call. Run 2026-07-25, claude-opus-5.**

# Launch or wait: raise a seed round now, or bootstrap another year

**Prompt (identical in all three runs):**

> Should I raise a seed round now or bootstrap for another year?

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


## Claude + `balanced` (glebis/claude-skills)

<sub>skill fired: `balanced` · 28.3s · 2092 characters</sub>

Decision mode, but the inputs are missing. The call depends on three numbers you haven't given: current runway in months, month-over-month revenue growth, and whether your acquisition channel is repeatable or still hand-to-hand.

```
┌──────────────────────────────┬──────────────────────────────┐
│ RAISE NOW                    │ BOOTSTRAP ANOTHER YEAR       │
├──────────────────────────────┼──────────────────────────────┤
│ Buys time to find the growth │ Starts an 18-24mo clock to   │
│ loop before cash runs out    │ Series A metrics you may miss│
│ Capital compounds a working  │ Dilution at a low-signal     │
│ channel faster than revenue  │ valuation you can't re-price │
│ Market windows close; being  │ Board/investor overhead      │
│ second-funded is expensive   │ pulls you off the product    │
│ Hiring ahead of demand       │ Revenue-funded growth forces │
│                              │ discipline, keeps optionality│
└──────────────────────────────┴──────────────────────────────┘
```

**The call, conditioned:**

- **Repeatable channel + >10% MoM growth + <9 months runway** → raise now. Capital is fuel on a fire that already burns. Waiting costs you compounding, not just time.
- **No repeatable channel yet** → bootstrap. A seed round does not buy product-market fit; it buys a deadline to find it. Raising before you can name the channel converts a survivable search into a failed round.
- **<6 months runway regardless** → raise now, but understand you're raising from weakness. Price will reflect it.

The trap in "bootstrap another year" is that it's rarely a strategy — it's usually a deferral dressed as discipline. Ask what specifically will be true in 12 months that isn't true now, and whether that thing actually requires 12 months or just hasn't been prioritized.

The trap in "raise now" is that the round feels like progress. It isn't. It's a loan against metrics you've promised to produce.

Confidence: ~60% on the conditional structure, low on the specific call without your numbers. Give me runway, growth rate, and channel status and I'll narrow it.


---

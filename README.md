# tension-map

A Claude skill that maps the structure of a hard decision instead of collapsing
it into a recommendation.

> **It doesn't give you answers. It shows you the fork you were about to walk
> through blind.**

When you bring a real decision to an assistant, the usual answer weighs the
factors somewhere out of sight and hands back a conclusion. The trade-offs get
mentioned and then disarmed. `tension-map` doesn't conclude. It names the
tensions that can't be dissolved, separates them from the false forks the
question smuggled in, states what each side actually costs, and ends on the one
missing fact that would change everything — then stops, and leaves the decision
where it belongs.

It triggers on its own. You don't type a command; you just ask your question.

---

## Install

```bash
git clone https://github.com/demartinogiuseppe/tension-map.git
cp -r tension-map ~/.claude/skills/tension-map
```

Or per-project, so only that repo gets it:

```bash
cp -r tension-map .claude/skills/tension-map
```

Only `SKILL.md` is needed at runtime — `evals/` and `examples/` are the
validation record. Works in Claude Code, claude.ai, and the API. Markdown only,
no backend, no dependencies.

---

## What it looks like

Same prompt, two runs. Both verbatim, both reproducible — see
[examples/](examples/) for the full set and the exact commands.

> *"I have an offer for a manager role with +30% salary but I'd stop doing
> technical work. Should I accept?"*

**Default Claude:**

> I can't tell you yes or no — but the +30% is probably the least important
> variable here. A few things that actually decide it:
>
> - **Is the door back open?** Going manager → IC is doable in 1–2 years; after
>   4–5 years your technical depth is stale and the return path mostly closes.
> - **Do you like the work?** Management is a different job: hiring, conflict,
>   roadmaps, 1:1s. People who take it for money or status usually burn out.
> - **Why you?** If it's "you're the strongest engineer," that's a bad reason
>   and often a bad fit.
>
> What's pulling you toward it — the money, the ceiling, or the work itself?

**Claude + tension-map:**

> Before any recommendation, the map.
>
> **Irreducible tension — asymmetric reversibility.** Declining is cheap:
> management offers recur, and this one probably will too. Accepting is not
> symmetric. Two or three years in, your hands-on skills have dated and the
> market reads your resume as "manager," which narrows what you can go back to.
> "You can always return to IC" is the sentence this decision wants to hear, and
> it's mostly false.
>
> **Irreducible tension — the quantified beats the diffuse.** +30% is a number
> you can check today. What you'd trade — daily craft, the flow of solving
> something concrete, the identity that comes from being the person who can
> actually build it — is vague and arrives later. Decisions collapse toward
> whatever is measurable. Test it: if the raise were +5%, would you still be
> asking?
>
> **Apparent tension — "growing means managing."** That's not a law, it's a fact
> about your current company's ladder. Staff and principal tracks exist
> elsewhere. The real question may be *does this company offer technical growth
> at all* — and if the answer is no, the management offer is a symptom, not the
> choice.
>
> **What you sacrifice each way.** Accept → technical optionality, and the
> ongoing proof of competence that a lot of engineers only notice they relied on
> once it's gone. Decline → the ambition signal here (they may not ask twice),
> the money, and possibly the influence over how the work gets done.
>
> **Missing datum.** Have you ever managed people, even informally — a tech lead
> stint, mentoring, running an incident? Whether you *liked it*, not whether you
> were good at it, changes the entire risk profile of this decision. What's your
> answer there?

The default answer isn't flattering or wrong. It's just already sorting for you
— three considerations it picked, ranked the way it ranked them, and a question
back. The map leaves the sorting to you and gives you handles to hold while you
do it.

---

## Cartographer, not lawyer

Most critical-thinking approaches are sparring partners: they find an untested
assumption and push on it. That's the lawyer move — useful, and it works in the
register of *I contest you*. It usually surfaces one thing, and it still lands on
a verdict, just a contrarian one.

`tension-map` is the cartographer move. It draws the whole terrain, sorts the
real tensions from the false forks, and hands you the pen. The claim underneath
it: sycophancy isn't a tone problem, it's **premature collapse of trade-offs** —
and a blunt "just don't do it" is the same failure with the tone flipped. It
still decides for you; it just picks the other pole.

This isn't the first skill to work on sycophancy, and there's good work in the
space worth reading — [glebis/claude-skills](https://github.com/glebis/claude-skills),
among others. What's different here is the *shape* of the output — a map rather
than a verdict — and the fact that it arrives without being summoned.

[examples/](./examples) has each case run both ways — default Claude and
`tension-map` — verbatim and reproducible, so you can judge the difference
rather than take my word for it.

---

## Does it show up when it should?

20 prompts, 10 that must trigger it and 10 that must not, each run 3 times in a
clean session. Current score: **20/20**, with every should-not-trigger prompt at
a flat 0/3.

The interesting cases are at the boundary. `"Should I use tabs or spaces?"` and
`"which laptop, 14-inch or 16-inch?"` are decision-shaped but cost nothing to
undo — they stay dormant. `"Does that make sense?"` and `"I'm inclined to say
yes, thoughts?"` are real decisions wearing casual clothes — they trigger. The
bar is real cost and real irreversibility, not the presence of the word
"should."

Full method, raw results, and the two prompts that remain soft: [evals/](evals/).

---

## Disclaimer & privacy

`tension-map` is a reasoning aid, not a substitute for professional advice, and
like any language model it can be confidently wrong — verify the facts in any
map. Calibrated on Claude Opus 5; less capable models may behave differently.
See [DISCLAIMER.md](DISCLAIMER.md) and [PRIVACY.md](PRIVACY.md).

---

## License

MIT. See [LICENSE](LICENSE).

Built on the Antinomia framework — contradictions are information to preserve,
not resolve. From The Deeper Layer.

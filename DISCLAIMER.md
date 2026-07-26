# Disclaimer

## This is a reasoning tool, not an advisor

`tension-map` changes how a language model responds to a decision: instead of
handing you a recommendation, it maps the decision's tensions and hands the
choice back to you. That is the whole point — **it does not decide for you, and
it is not a substitute for professional advice.**

Many of the decisions this skill engages with carry real financial, legal,
medical, or personal consequences. The maps it produces are a thinking aid, not
counsel. They are not financial advice, legal advice, or medical advice. For
decisions with those stakes, consult a qualified professional. The final
judgment — and its consequences — remain entirely yours.

## It can be wrong

`tension-map` runs on a large language model. Mapping a decision instead of
concluding does **not** make the model immune to error. It can state facts
confidently that are inaccurate, incomplete, or invented — including specific
figures, technical claims, domain terminology, or references. A well-structured
map can be built on a wrong premise and still look convincing.

Treat every factual claim in a map as something to verify, not to trust. The
skill's value is in surfacing the *structure* of a decision — the trade-offs, the
false forks, the missing information — not in guaranteeing the *facts* inside it.

## Model matters

The skill was calibrated and validated on **Claude Opus 5** (see
[`evals/`](evals/) for the method and raw results, and [`examples/`](examples/)
for verbatim runs). Two consequences worth knowing:

- **Triggering is semantic and probabilistic.** The skill decides whether to
  activate by understanding what you're asking, not by matching keywords. On the
  boundary cases this is a judgment, not a rule — the same prompt may occasionally
  activate or stay dormant across sessions.
- **Less capable models may behave differently.** On a smaller or older model,
  the skill may trigger less reliably (typically *under*-triggering — staying
  dormant when it should activate) and may produce maps with less domain
  precision. The output structure holds; the finesse follows the model's
  knowledge of the topic. Validation on models other than Opus 5 has not been
  done systematically.

If the skill doesn't activate when you expect it to, you can always invoke it
explicitly by asking for the tension map directly.

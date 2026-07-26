# Privacy

`tension-map` is a Claude skill: a single Markdown instruction file
(`SKILL.md`). It has no backend, no server, no database, and no telemetry.

- **It collects nothing.** The skill does not gather, store, or transmit any
  data about you or your conversations.
- **It sends nothing to the author.** Installing or using this skill sends no
  information to me or to any third party I control. I receive nothing.
- **Where processing happens.** The skill is instruction text that runs inside
  your own Claude client (Claude Code, claude.ai, or the API). Your prompts and
  the responses are handled by Claude under Anthropic's privacy policy, exactly
  as they would be without the skill installed. This skill adds no data flow of
  its own.
- **What's in this repo.** The prompts in `evals/` and the runs in `examples/`
  are synthetic test material written for validation. They contain no real user
  data.

In short: this skill changes how Claude responds to you. It does not watch,
store, or report what you ask.

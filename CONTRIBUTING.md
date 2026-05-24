# Contributing

Contributions are welcome — bug fixes, sharper rubric criteria, more example reports, and documentation improvements.

## Ground rules

This project grades skills against **Anthropic's published guidance** (see [the basis of the criteria](README.md#what-the-criteria-are-based-on)). Any change to the scoring rubric should be traceable to that guidance — when you add or change a criterion, cite the principle it comes from (e.g., "Building Effective Agents, Appendix 2: ACI design"). The goal is for every score the skill produces to be defensible by pointing at a source, not a matter of taste.

## How to propose a change

1. Open an issue describing the problem or improvement first, so we can agree on direction.
2. Fork, branch, and make your change.
3. If you touch `scripts/gather_metrics.py`, run a quick sanity check against a few real skills and confirm the JSON still parses and the `errors` array behaves as expected. The collector must stay **mechanical** — it computes counts; it does not make semantic judgments.
4. If you change the rubric weights or verdict thresholds, update them consistently in **all** of: `references/evaluation-rubric.md`, `SKILL.md`, and `README.md`.
5. Open a pull request explaining what changed and why, with the supporting Anthropic principle where relevant.

## Style

- Keep `SKILL.md` lean — push detail into `references/`. The skill is itself an example of progressive disclosure.
- Use imperative, concrete instructions in `SKILL.md` (the same standard the skill grades others against).
- Keep documentation honest about scope: this evaluates skill **design**, not runtime behavior.

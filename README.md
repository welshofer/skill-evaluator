# skill-evaluator

A [Claude](https://claude.com/claude-code) **skill that evaluates other skills.** Point it at a skill's directory and it produces a scored, severity-ranked markdown report grading the skill's *design quality* against Anthropic's official [skill-building guidance](https://www.anthropic.com/engineering) and the principles in [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents).

It answers: **"Is this skill well-designed, and what should I fix first?"**

```
You:    evaluate the skill at ./my-plugin/skills/data-viz/
Claude: [runs skill-evaluator]
        → writes skill-evaluation-data-viz.md

        ## Overall Score: 3.65/5
        **Verdict:** GOOD

        | Dimension                        | Score | Weight | Weighted |
        |----------------------------------|-------|--------|----------|
        | Frontmatter Quality              | 4/5   | 25%    | 1.00     |
        | Instruction Clarity & ACI Design | 3/5   | 20%    | 0.60     |
        | ...                              |       |        |          |

        ### Top improvement suggestions
        1. Description has no WHEN clause … (before/after rewrite)
```

---

## What the criteria are based on

Every score this skill produces is grounded in **Anthropic's own published guidance** — not in personal opinion or arbitrary style preferences. The rubric is derived from two primary sources:

- **[The Complete Guide to Building Skills for Claude](https://www.anthropic.com/engineering)** — Anthropic's official skill-authoring guidance. Drives the frontmatter, progressive-disclosure, instruction-clarity, composability, and examples criteria.
- **[Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)** — Anthropic's engineering guidance on agent design. Drives the ACI (Agent-Computer Interface) design checks, the workflow-pattern fitness guide, ground-truth verification, stopping conditions, and the simplicity/transparency principles in Agentic Design Alignment.

The intent is that **every criticism in a report can be traced to a specific principle in that guidance** — each rubric dimension in [`references/evaluation-rubric.md`](references/evaluation-rubric.md) cites the chapter or section it comes from (e.g., "Guide, Ch. 2" or "Building Effective Agents, Appendix 2"). Contributions that change the rubric are expected to cite their source the same way (see [CONTRIBUTING.md](CONTRIBUTING.md)).

> This project applies Anthropic's publicly documented guidance. It is an independent tool and is **not affiliated with or endorsed by Anthropic**.

## What it evaluates

Skills are graded on **seven weighted dimensions**. The weights reflect what actually determines whether a skill works — frontmatter is weighted highest because if Claude never loads the skill, nothing else matters.

| # | Dimension | Weight | What it checks |
|---|-----------|:-----:|----------------|
| 1 | **Frontmatter Quality** | 25% | Name format, description effectiveness (WHAT + WHEN), trigger-phrase coverage, platform-appropriate fields |
| 2 | **Instruction Clarity & ACI Design** | 20% | Imperative steps, concrete tool calls, poka-yoke, self-documenting parameters |
| 3 | **Progressive Disclosure** | 15% | Lean SKILL.md, detail pushed to `references/`, scripts in `scripts/` |
| 4 | **Composability** | 10% | Works alongside other skills, clear scope boundaries, negative triggers |
| 5 | **Error Handling & Verification** | 10% | Troubleshooting, failure modes, ground-truth checkpoints, stopping conditions |
| 6 | **Examples & Documentation** | 10% | Concrete input→action→result scenarios, before/after |
| 7 | **Agentic Design Alignment** | 10% | Simplicity, transparency, right workflow pattern, human-in-the-loop |

Each dimension is scored 1–5 against the detailed rubric in [`references/evaluation-rubric.md`](references/evaluation-rubric.md). The weighted average maps to a verdict:

| Weighted average | Verdict |
|------------------|---------|
| 4.5 – 5.0 | **EXCELLENT** |
| 3.5 – 4.4 | **GOOD** |
| 2.5 – 3.4 | **NEEDS IMPROVEMENT** |
| below 2.5 | **NEEDS MAJOR REVISION** |

Findings are categorized by severity — **Critical** (skill won't function), **Major** (significantly reduced effectiveness), **Minor** (polish) — and the report ends with up to three concrete before/after improvement suggestions, prioritized by severity.

## Installation

This is a single-skill repository. Install it by placing it where Claude looks for skills.

### Claude Code

```bash
git clone https://github.com/welshofer/skill-evaluator.git ~/.claude/skills/skill-evaluator
```

That's it — Claude Code discovers skills under `~/.claude/skills/`. Restart any running session (or start a new one) and the skill is available.

### Claude Desktop / claude.ai

Skills are uploaded through the app's skill/capabilities UI. Note that the Desktop/Web platform only recognizes the `name` and `description` frontmatter fields; the `argument-hint` and `user-invocable` fields used here are Claude Code extensions and are simply ignored there. See [`docs/installation.md`](docs/installation.md) for the full walkthrough and platform differences.

### Requirements

- **Claude Code**, Claude Desktop, or claude.ai
- **Python 3** for the bundled metrics collector (standard library only; [PyYAML](https://pyyaml.org/) is used if present but the script degrades gracefully without it)

## Usage

Ask Claude to evaluate a skill by name or by path:

```
evaluate the frontend-design skill
grade my skill at ./my-plugin/skills/data-viz/
how good is my skill at ~/.claude/skills/pptx/?
```

Claude will:

1. **Locate the skill** and infer its target platform (Claude Code vs Desktop/Web) from the frontmatter.
2. **Gather mechanical metrics** by running `scripts/gather_metrics.py` (see [How it works](docs/how-it-works.md)).
3. **Score** all seven dimensions against the rubric.
4. **Identify issues** by severity and **generate** before/after fixes for the top findings.
5. **Write** the report to `skill-evaluation-<skill-name>.md` in the current directory.

The skill is **non-destructive** — it only reads the target skill and writes one new report file. It is designed to run alongside `skill-creator` as a quality checkpoint at any point in a skill's development.

## Example reports

The [`examples/`](examples/) directory contains complete sample reports across the verdict range:

| Example | Verdict |
|---------|---------|
| [`sample-evaluation-excellent.md`](examples/sample-evaluation-excellent.md) | EXCELLENT |
| [`sample-evaluation.md`](examples/sample-evaluation.md) | NEEDS IMPROVEMENT |
| [`sample-evaluation-weak.md`](examples/sample-evaluation-weak.md) | NEEDS MAJOR REVISION |

## Repository layout

```
skill-evaluator/
├── SKILL.md                     # The skill itself (instructions Claude follows)
├── references/                  # Level-3 detail, loaded only when needed
│   ├── evaluation-rubric.md     #   Full 1–5 criteria for all 7 dimensions
│   ├── output-template.md       #   Exact report structure
│   └── troubleshooting.md       #   Edge-case handling
├── scripts/
│   └── gather_metrics.py        # Mechanical-count collector (poka-yoke)
├── examples/                    # Complete sample reports
└── docs/                        # This documentation
    ├── installation.md
    └── how-it-works.md
```

## What it does *not* do

This skill evaluates skill **design**. It does **not**:

- Execute or test scripts bundled with the target skill
- Evaluate the runtime behavior or output quality of the target skill
- Assess asset files (images, templates) beyond noting their presence

For general code review, plugin validation, or runtime testing, use a different tool.

## Documentation

- [Installation guide](docs/installation.md) — per-platform setup and frontmatter differences
- [How it works](docs/how-it-works.md) — the evaluation workflow and the metrics collector
- [Evaluation rubric](references/evaluation-rubric.md) — the full scoring criteria
- [Contributing](CONTRIBUTING.md) — how to propose changes
- [Changelog](CHANGELOG.md)

## License

[MIT](LICENSE) © welshofer

The evaluation criteria are derived from Anthropic's publicly published guidance on building skills and effective agents. This project is not affiliated with or endorsed by Anthropic.

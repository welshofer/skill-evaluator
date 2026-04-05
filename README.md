# Skill Evaluator

A Claude Code skill that evaluates other skills against Anthropic's official guidance and produces formatted markdown assessment reports.

## What It Does

Scores skills across 7 weighted dimensions:

| Dimension | Weight |
|-----------|--------|
| Frontmatter Quality | 25% |
| Instruction Clarity & ACI Design | 20% |
| Progressive Disclosure | 15% |
| Composability | 10% |
| Error Handling & Verification | 10% |
| Examples & Documentation | 10% |
| Agentic Design Alignment | 10% |

Produces a detailed markdown report with an overall score, issue categorization (Critical/Major/Minor), and concrete improvement suggestions with before/after examples.

## Installation

Copy the `skill-evaluator` folder to your Claude Code skills directory:

```bash
cp -r skill-evaluator ~/.claude/skills/
```

Or, if you're using a plugin:

```bash
cp -r skill-evaluator ~/.claude/plugins/<your-plugin>/skills/
```

## Usage

In Claude Code, invoke the skill with:

```
/skill-evaluator <path-to-skill>
```

Or ask naturally:

- "evaluate the frontend-design skill"
- "grade my skill at ./my-plugin/skills/data-viz/"
- "how good is my skill?"

The evaluator will produce a `skill-evaluation-{skill-name}.md` file in your current working directory.

## Supported Platforms

The evaluator can assess skills targeting:

- **Claude Code** — supports extended frontmatter fields (`allowed-tools`, `user-invocable`, etc.)
- **Claude Desktop / claude.ai** — stricter YAML validation (only `name` and `description`)
- **Both** — applies the stricter Desktop/Web rules

## Structure

```
skill-evaluator/
├── SKILL.md                                  # Main skill instructions
├── references/
│   ├── evaluation-rubric.md                  # Scoring criteria (1-5) for all 7 dimensions
│   └── output-template.md                    # Exact markdown template for reports
└── examples/
    ├── sample-evaluation.md                  # Example: NEEDS IMPROVEMENT verdict
    ├── sample-evaluation-excellent.md        # Example: EXCELLENT verdict
    └── sample-evaluation-weak.md             # Example: NEEDS MAJOR REVISION verdict
```

## Grading

| Weighted Average | Verdict |
|-----------------|---------|
| 4.5 - 5.0 | EXCELLENT |
| 3.5 - 4.4 | GOOD |
| 2.5 - 3.4 | NEEDS IMPROVEMENT |
| Below 2.5 | NEEDS MAJOR REVISION |

## Based On

Evaluation criteria are derived from:

- [The Complete Guide to Building Skills for Claude](https://docs.anthropic.com/en/docs/build-with-claude/skills)
- [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents)

## License

[MIT](LICENSE)

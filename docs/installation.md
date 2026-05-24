# Installation

`skill-evaluator` is a single-skill repository: the repository root *is* the skill. Installation means putting these files where your Claude client looks for skills.

## Claude Code

Claude Code automatically discovers skills in `~/.claude/skills/<skill-name>/`. Clone this repo directly into that location:

```bash
git clone https://github.com/welshofer/skill-evaluator.git ~/.claude/skills/skill-evaluator
```

Start a new Claude Code session (or restart a running one). Verify the skill loaded:

```
what skills are available?
```

You should see `skill-evaluator` listed. Then:

```
evaluate the skill at ./path/to/some/skill/
```

### Updating

```bash
cd ~/.claude/skills/skill-evaluator && git pull
```

### Project- or plugin-scoped install

If you prefer to vendor the skill inside a specific project or plugin instead of installing it globally, copy the directory under that project's skills location (for example `<project>/.claude/skills/skill-evaluator/`). The skill resolves its own `references/`, `scripts/`, and `examples/` paths relative to `SKILL.md`, so it works from any location.

## Claude Desktop / claude.ai

Desktop and web upload skills through the app's skill/capabilities interface rather than a filesystem path. Package the skill folder as the app expects and upload it.

**Important platform difference:** the Desktop/Web YAML parser only recognizes the `name` and `description` frontmatter fields. This skill's `SKILL.md` also declares `argument-hint` and `user-invocable`, which are **Claude Code extensions**. On Desktop/Web they are ignored rather than fatal, but if you maintain a Desktop-only fork, the cleanest approach is to keep only `name` and `description` in the frontmatter.

> The skill itself understands this distinction — when you ask it to evaluate a skill, it infers the target platform from the frontmatter and applies the correct validation rules. See [how-it-works.md](how-it-works.md).

## Requirements

| Requirement | Why |
|-------------|-----|
| Claude Code, Claude Desktop, or claude.ai | Runs the skill |
| Python 3 | Runs `scripts/gather_metrics.py`, which collects mechanical counts |
| PyYAML *(optional)* | Used for exact YAML frontmatter parsing if installed; the script falls back to a built-in parser otherwise |

No third-party Python packages are required. The metrics collector uses only the standard library, with PyYAML as an optional enhancement.

## Uninstalling

```bash
rm -rf ~/.claude/skills/skill-evaluator
```

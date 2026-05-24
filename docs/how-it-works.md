# How it works

`skill-evaluator` is itself a Claude skill — `SKILL.md` is a set of instructions Claude follows when you ask it to evaluate a skill. This document explains the workflow and the one piece of real code in the repo: the metrics collector.

## The evaluation workflow

`SKILL.md` defines a six-step **prompt chain**. Each step is simpler than the whole and produces input for the next — the pattern Anthropic recommends when a task decomposes into fixed sequential subtasks.

1. **Determine platform & locate the skill.** Claude infers whether the target skill is for *Claude Code* or *Claude Desktop/Web* from its frontmatter (Code-specific fields like `allowed-tools` or `argument-hint` imply Claude Code). The platform changes which frontmatter fields are valid, so it's resolved up front.
2. **Gather metrics.** Claude runs `scripts/gather_metrics.py` against the target skill to get exact, mechanical counts — never tallied by hand. (See below.)
3. **Score against the rubric.** Each of the seven dimensions is scored 1–5 using [`references/evaluation-rubric.md`](../references/evaluation-rubric.md).
4. **Identify issues** by severity: Critical / Major / Minor, each with a file location and a fix.
5. **Generate improvement suggestions** — up to three, prioritized by severity, each with a concrete before/after.
6. **Write the report** to `skill-evaluation-<name>.md`, then read it back to verify the score arithmetic matches the verdict threshold.

### Why this is a prompt chain, not an agent

The steps are genuinely sequential and the number of steps is fixed and known in advance — so there is no need for an orchestrator, routing, or autonomous looping. The skill deliberately uses the *simplest pattern that works*, which is exactly what it grades other skills on (dimension 7, Agentic Design Alignment).

### Verification checkpoints

The workflow has two ground-truth checkpoints to keep errors from compounding:

- A **verification gate** after metrics (SKILL.md word count > 0, description present, name present) that adjusts scores deterministically when a target is broken rather than crashing.
- A **post-write check** that re-reads the report and confirms the weighted score sum matches the stated verdict, rewriting **once** if not — with an explicit bounded stopping condition so it never loops.

## The metrics collector

[`scripts/gather_metrics.py`](../scripts/gather_metrics.py) is a **poka-yoke** (error-proofing device). Its entire job is to compute the *mechanical* counts the evaluator would otherwise have to tally by hand — which is exactly the kind of bookkeeping language models get wrong. By moving counting into deterministic code, the model is freed to focus on judgment.

```bash
python3 scripts/gather_metrics.py <skill-dir-or-SKILL.md-path>
```

It emits a single JSON object on stdout:

```jsonc
{
  "skill_dir": "...",
  "skill_md_path": "...",
  "errors": [],                  // non-fatal issues; CRITICAL-prefixed ones force score floors
  "body_word_count": 842,        // body only — frontmatter excluded
  "frontmatter": {
    "fields_present": ["description", "name"],
    "name": "data-viz",
    "name_is_kebab_case": true,
    "name_has_reserved_word": false,    // "claude" / "anthropic" are forbidden in names
    "name_matches_folder": true,
    "description_char_count": 670,      // computed AFTER YAML block-scalar folding
    "description_under_1024": true,
    "description_has_xml_brackets": false,
    "description_word_count": 98
  },
  "structure": {
    "references": { "file_count": 3, "text_word_count": 1200, ... },
    "support_dirs_present": ["references", "scripts"],
    "readme_present": false
  },
  "preflight": {                 // satisfies the Step-2 verification gate
    "body_word_count_gt_0": true,
    "description_char_count_gt_0": true,
    "name_present": true
  }
}
```

### What it does and does not decide

The collector handles **mechanical** facts only. It does **not** make the semantic judgments — whether the description contains both a WHAT and a WHEN, how many distinct trigger phrases it has, whether the description is properly quoted for a Desktop target. It surfaces inputs for those (`fields_present`, `description_has_xml_brackets`, etc.) but leaves the judgment to Claude.

### Robustness

- **No PyYAML?** The script prefers `yaml.safe_load`, but if PyYAML is not installed it falls back to a built-in parser that correctly folds block scalars (`description: >`), so the rendered description count stays accurate.
- **Broken frontmatter?** A missing opening `---` counts the whole file as body; a missing *closing* `---` yields no well-defined body (reported as 0) plus a `CRITICAL` error — never silently folding frontmatter into the body count.
- **Empty / null fields?** A null `name:` is normalized to an empty string so the "name present" gate isn't fooled by a literal `"None"`.

### Exit codes

| Code | Meaning |
|------|---------|
| `0` | Metrics emitted (inspect the `errors` array for non-fatal issues) |
| `2` | Target not found / no `SKILL.md` |

## Progressive disclosure

The repo practices the three-level model it grades:

- **Level 1 — frontmatter** (`name` + `description`): always in context; just enough for Claude to decide when to load the skill.
- **Level 2 — `SKILL.md` body**: the workflow, loaded when the skill is relevant.
- **Level 3 — `references/`, `scripts/`, `examples/`**: detailed rubric, the collector, and sample reports, read only when a step needs them.

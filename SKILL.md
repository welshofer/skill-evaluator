---
name: skill-evaluator
description: "Evaluate a Claude skill (Code, Desktop, or claude.ai) against Anthropic's official guidance and produce a formatted markdown assessment report with scores across 7 dimensions. Use when user says \"evaluate skill\", \"assess skill quality\", \"grade my skill\", \"skill assessment\", \"audit skill\", \"how good is my skill\", \"review my skill\", \"skill scorecard\", \"rate my skill\", \"skill report\", or wants a comprehensive written evaluation with improvement suggestions saved to a file. Do NOT use for general code review or plugin validation — use code-review or plugin-validator skills instead."
argument-hint: "<skill-path-or-name>"
user-invocable: true
---

# Skill Evaluator

Produce a comprehensive, formatted markdown assessment of a target skill, grounded in Anthropic's official skill-building guidance and effective-agents principles.

## Instructions

### Step 1: Determine Target Platform and Locate the Skill

**Platform gate:** Before evaluating, determine the target platform. Ask the user:

> "Which platform is this skill targeting? (1) Claude Code, (2) Claude Desktop / claude.ai, or (3) Both?"

If the user has already stated the platform in their message, skip the question. Record the answer as the **target platform** — it affects frontmatter validation throughout the evaluation.

After determining the platform, proceed through Steps 2-6 autonomously. The remaining workflow creates a new markdown file (non-destructive) and does not require further user input.

**Platform differences:**
- **Claude Code** supports `allowed-tools`, `user-invocable`, `argument-hint`, and other extended frontmatter fields.
- **Claude Desktop / claude.ai** uses stricter YAML validation: only `name` and `description` are recognized. Fields like `allowed-tools` will cause import failures. Descriptions with unescaped quotes in unquoted YAML strings may also fail validation.
- **Both** — the skill must satisfy the stricter Desktop/Web rules while noting any Claude Code-specific features that would need to be added in a Code-only variant.

**Locate the skill.** The user may provide:
- A path to a SKILL.md file
- A skill name (search under `~/.claude/skills/`, `~/.claude/plugins/`, and the current working directory)
- A skill folder

Read the SKILL.md file and all supporting files (references/, scripts/, assets/, examples/).

If the skill cannot be found, report the paths searched and ask the user for the full path. If SKILL.md is missing from the folder, score Frontmatter Quality as 1/5, note it as a Critical issue, and evaluate any other files present. If frontmatter YAML is malformed (missing `---` delimiters, invalid syntax), score Frontmatter Quality as 1/5 and include the parse error in the report. If SKILL.md has no body content beyond frontmatter, produce the full report — empty sections will naturally reflect the gaps.

### Step 2: Gather Metrics

Collect the following data points from the skill. If any metric cannot be obtained (file unreadable, binary content, empty directory), record "N/A" for that metric and note it as a Minor issue in Step 4.

**Structural metrics:**
- SKILL.md word count (body only, excluding frontmatter)
- Number of supporting directories present (references/, scripts/, assets/, examples/)
- Number of files in each supporting directory
- Total reference material word count

**Frontmatter metrics:**
- All fields present — which fields to check depends on the **target platform**:
  - **Claude Code:** name, description, and optionally allowed-tools, license, metadata, compatibility, user-invocable, argument-hint
  - **Claude Desktop / claude.ai:** name and description only. Flag any other fields (e.g., allowed-tools) as a **Major issue** — they will cause YAML validation failures on import.
  - **Both:** only name and description should be in frontmatter (Desktop constraint). Note Claude Code-specific fields that could be added for a Code-only variant.
- Description character count
- Whether name uses kebab-case
- Whether description contains both WHAT and WHEN components
- Whether description contains XML angle brackets (forbidden)
- Whether name contains "claude" or "anthropic" (forbidden)
- **Desktop/Web only:** Whether description is properly quoted (double-quoted with escaped inner quotes, or using YAML block scalar `>`) — unquoted strings with embedded quotes may fail strict YAML parsers

**Verification gate:** Before proceeding, confirm: SKILL.md word count > 0, description character count > 0, and at least the name field is present. If SKILL.md body is empty (word count = 0), proceed but score Instruction Clarity as 1/5.

### Step 3: Evaluate Against Rubric

Read this skill's own `references/evaluation-rubric.md` (under the skill-evaluator directory, not the target skill's). Score each dimension on a 1-5 scale using its criteria.

The seven evaluation dimensions are:
1. **Frontmatter Quality** -- name format, description effectiveness, trigger coverage
2. **Instruction Clarity & ACI Design** -- specificity, actionability, imperative form, tool format design, poka-yoke, self-documenting parameters
3. **Progressive Disclosure** -- appropriate use of the three-level system
4. **Composability** -- works alongside other skills, no assumption of exclusivity
5. **Error Handling & Verification** -- troubleshooting guidance, edge cases, failure modes, ground-truth verification checkpoints, stopping conditions for iterative behavior
6. **Examples & Documentation** -- concrete scenarios, before/after, expected outputs
7. **Agentic Design Alignment** -- simplicity, transparency, workflow pattern fitness, complexity justification, human-in-the-loop checkpoints

### Step 4: Identify Issues

Categorize findings by severity:
- **Critical** -- Prevents the skill from functioning (missing SKILL.md, broken frontmatter, no description)
- **Major** -- Significantly reduces effectiveness (vague description, no trigger phrases, excessive SKILL.md length, missing error handling)
- **Minor** -- Opportunities for polish (missing metadata, no examples, style inconsistencies)

### Step 5: Generate Improvement Suggestions

For the top 3 issues by severity, provide:
- The specific problem
- Why it matters (citing the relevant principle)
- A concrete fix with before/after examples

### Step 6: Write the Assessment File

Write the assessment to a markdown file. Save to the current working directory as `skill-evaluation-{skill-name}.md`.

Read this skill's own `references/output-template.md` (under the skill-evaluator directory) for the exact assessment file structure. Follow it precisely.

For complete examples of finished evaluation reports across different verdict levels, see this skill's own `examples/` directory: `sample-evaluation.md` (NEEDS IMPROVEMENT), `sample-evaluation-excellent.md` (EXCELLENT), and `sample-evaluation-weak.md` (NEEDS MAJOR REVISION).

**Verification gate:** After writing, read back the first 20 lines of the output file to confirm it was written correctly and the Overall Score line is present.

## Troubleshooting

Common edge cases and how to handle them:

| Situation | Action |
|-----------|--------|
| Skill folder exists but is empty | Score all dimensions as 1/5. Report as Critical: "No SKILL.md found." |
| SKILL.md exists but references/ files are missing or unreadable | Evaluate what's available. Note missing references as a Minor issue. Score Progressive Disclosure based on what exists. |
| Binary files in the skill folder (images, compiled assets) | Skip word counts for binary files. Note their presence in the structure tree. Only count text-based files for reference word counts. |
| Skill name given but not found in `~/.claude/skills/` or `~/.claude/plugins/` | Also search the current working directory and `~/.claude/plugins/*/skills/`. Report all paths searched, then ask the user for the full path. |
| SKILL.md is over 8,000 words | Flag as a Major issue in both Progressive Disclosure and Instruction Clarity. The skill likely needs content moved to references/. |
| Frontmatter has extra unknown fields | Not an error — note them in the Frontmatter Analysis but do not penalize. |

## Examples

### Evaluate by name
**User:** "evaluate the frontend-design skill"
**Actions:** Search `~/.claude/skills/` and `~/.claude/plugins/` for `frontend-design/SKILL.md` → Read all files → Gather metrics → Score against rubric → Write `skill-evaluation-frontend-design.md`
**Result:** Assessment file saved to current directory. Example excerpt:
```
## Overall Score: 3.65/5

| Dimension                        | Score | Weight | Weighted |
|----------------------------------|-------|--------|----------|
| Frontmatter Quality              | 4/5   | 25%    | 1.00     |
| Instruction Clarity & ACI Design | 3/5   | 20%    | 0.60     |
| Progressive Disclosure           | 4/5   | 15%    | 0.60     |
| ...                              |       |        |          |

**Verdict:** GOOD
```

### Evaluate by path
**User:** "grade my skill at ./my-plugin/skills/data-viz/"
**Actions:** Read `./my-plugin/skills/data-viz/SKILL.md` and supporting files → Full evaluation workflow → Write `skill-evaluation-data-viz.md`
**Result:** Assessment file with all 7 dimensions scored, issues categorized by severity, and top 3 improvement suggestions with before/after examples.

### Evaluate a broken skill
**User:** "evaluate the skill at ./experiments/half-baked/"
**Actions:** Search for SKILL.md → Found but frontmatter missing `---` delimiters → Score Frontmatter Quality as 1/5, note Critical issue → Evaluate remaining content → Write `skill-evaluation-half-baked.md`
**Result:** Assessment file with Critical issue flagged. Example excerpt:
```
## Overall Score: 1.95/5

### Critical (1)
1. **SKILL.md, line 1** — Frontmatter missing `---` delimiters. Claude cannot parse
   the name or description, so the skill will never be loaded.
   **Fix:** Add `---` before and after the YAML block.

**Verdict:** NEEDS MAJOR REVISION
```

## Important Guidelines

- Be constructive, not punitive. The goal is to help the skill author improve.
- Always find positive aspects even in weak skills.
- Ground every criticism in a specific principle from Anthropic's guidance.
- Provide concrete before/after examples for the top 3 suggestions.
- The suggested improved description is the single highest-value output -- invest effort here.
- If the skill is already excellent, say so and suggest only minor refinements.
- Do NOT inflate scores. A score of 3 means "functional but room to improve" and is perfectly acceptable.

## Scope Boundaries

This skill evaluates skill **design** — frontmatter, instructions, progressive disclosure, composability, error handling, examples, and agentic alignment. It does NOT:
- Execute or test scripts bundled with the target skill
- Evaluate the runtime behavior or output quality of the target skill
- Assess asset files (images, templates) beyond noting their presence

# Assessment File Template

Use this exact structure for the output file:

```markdown
# Skill Evaluation: {skill-name}

> Evaluated: {date}
> Evaluator: Claude Skill Evaluator
> Target platform: {Claude Code | Claude Desktop / claude.ai | Both} ({inferred | stated by user} — {reasoning, e.g. "frontmatter contains argument-hint, allowed-tools"})
> Guidance: Anthropic Skill-Building Guide + Building Effective Agents

---

## Overall Score: {weighted-average}/5

| Dimension | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Frontmatter Quality | {n}/5 | 25% | {w} |
| Instruction Clarity & ACI Design | {n}/5 | 20% | {w} |
| Progressive Disclosure | {n}/5 | 15% | {w} |
| Composability | {n}/5 | 10% | {w} |
| Error Handling & Verification | {n}/5 | 10% | {w} |
| Examples & Documentation | {n}/5 | 10% | {w} |
| Agentic Design Alignment | {n}/5 | 10% | {w} |

**Verdict:** {EXCELLENT | GOOD | NEEDS IMPROVEMENT | NEEDS MAJOR REVISION}

- EXCELLENT: 4.5-5.0
- GOOD: 3.5-4.4
- NEEDS IMPROVEMENT: 2.5-3.4
- NEEDS MAJOR REVISION: below 2.5

---

## Executive Summary

{2-3 sentence assessment of the skill's overall quality, strongest aspects, and primary area for improvement.}

---

## Frontmatter Analysis

**Current frontmatter:**
```yaml
{paste full frontmatter}
```

### Name
- Format: {PASS/FAIL} -- {details}

### Description
- Contains WHAT: {YES/NO} -- {what component identified}
- Contains WHEN: {YES/NO} -- {trigger phrases identified}
- Length: {n} characters ({assessment})
- Trigger phrase coverage: {assessment of breadth}

### Suggested Improved Description
```yaml
description: {improved version}
```

---

## Instruction Quality

- **Word count:** {n} words ({assessment})
- **Writing style:** {imperative/mixed/passive}
- **Specificity:** {concrete/vague/mixed}
- **Structure:** {well-organized/needs-work}

### Strengths
{bullet list}

### Issues
{bullet list with severity tags}

---

## Progressive Disclosure Assessment

### Current Structure
```
{skill-name}/
├── SKILL.md           ({n} words)
├── references/        ({n} files, {n} total words)
├── scripts/           ({n} files)
├── assets/            ({n} files)
└── examples/          ({n} files)
```

### Assessment
{Is the three-level system used effectively? Is SKILL.md appropriately lean? Are detailed docs in references/?}

### Recommendations
{Specific suggestions for restructuring}

---

## Agentic Design Alignment

Assessment against Anthropic's Building Effective Agents principles:

| Principle | Assessment |
|-----------|-----------|
| Simplicity | {Does the skill avoid unnecessary complexity?} |
| Transparency | {Are planning steps visible to users?} |
| Composability | {Works alongside other skills?} |
| Workflow pattern fitness | {Does it use the right pattern (chaining/routing/parallelization/orchestrator-workers/evaluator-optimizer/simple augmented LLM) for its use case?} |
| Complexity justification | {Is the architecture proportional to the problem?} |
| Human-in-the-loop | {Does it specify when to pause for user input vs. proceed autonomously, especially before irreversible actions?} |
| ACI design | {Are tool formats natural, error-proofed, and self-documenting?} |

---

## Issues

### Critical ({count})
{numbered list with file location, issue, and fix}

### Major ({count})
{numbered list with file location, issue, and fix}

### Minor ({count})
{numbered list with file location, issue, and fix}

---

## Improvement Suggestions

### Priority 1: {title}
**Problem:** {description}
**Why it matters:** {principle citation}
**Fix:**
```
{before}
```
becomes:
```
{after}
```

### Priority 2: {title}
{same structure}

### Priority 3: {title}
{same structure}

---

## What's Working Well

{bullet list of positive aspects -- always include at least 2-3 items}

---

## Checklist Status

- [ ] or [x] Folder named in kebab-case
- [ ] or [x] SKILL.md file exists (exact spelling)
- [ ] or [x] YAML frontmatter has --- delimiters
- [ ] or [x] name field: kebab-case, no spaces, no capitals
- [ ] or [x] description includes WHAT and WHEN
- [ ] or [x] Description properly quoted for target platform (Desktop/Web requires quoted or block scalar)
- [ ] or [x] No XML tags in frontmatter
- [ ] or [x] No unsupported fields for target platform (Desktop/Web: only name + description)
- [ ] or [x] Instructions are clear and actionable
- [ ] or [x] Tool specifications follow ACI design principles (natural formats, error-proofed, self-documenting)
- [ ] or [x] Error handling included
- [ ] or [x] Ground-truth verification checkpoints at key stages (for multi-step skills)
- [ ] or [x] Stopping conditions defined for iterative/looping behavior
- [ ] or [x] Human-in-the-loop checkpoints before irreversible actions
- [ ] or [x] Examples provided
- [ ] or [x] Progressive disclosure used appropriately
- [ ] or [x] SKILL.md under 5,000 words
- [ ] or [x] No README.md in skill folder
- [ ] or [x] Workflow pattern appropriate for the use case
```

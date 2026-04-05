# Skill Evaluation: code-formatter

> Evaluated: 2026-03-15
> Evaluator: Claude Skill Evaluator
> Target platform: Claude Code
> Guidance: Anthropic Skill-Building Guide + Building Effective Agents

---

## Overall Score: 3.20/5

| Dimension | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Frontmatter Quality | 3/5 | 25% | 0.75 |
| Instruction Clarity & ACI Design | 4/5 | 20% | 0.80 |
| Progressive Disclosure | 3/5 | 15% | 0.45 |
| Composability | 4/5 | 10% | 0.40 |
| Error Handling & Verification | 3/5 | 10% | 0.30 |
| Examples & Documentation | 2/5 | 10% | 0.20 |
| Agentic Design Alignment | 3/5 | 10% | 0.30 |

**Verdict:** NEEDS IMPROVEMENT

- EXCELLENT: 4.5-5.0
- GOOD: 3.5-4.4
- NEEDS IMPROVEMENT: 2.5-3.4
- NEEDS MAJOR REVISION: below 2.5

---

## Executive Summary

The code-formatter skill has a solid instructional core with clear, imperative steps and good composability awareness. However, its description lacks trigger phrases (relying on a single vague "when you need to format code"), it has no examples directory despite handling multiple languages, and the error handling covers only the happy path. Addressing the description and adding examples would likely push this into GOOD territory.

---

## Frontmatter Analysis

**Current frontmatter:**
```yaml
---
name: code-formatter
description: Format source code files using project-configured formatters. Supports JavaScript, TypeScript, Python, Go, and Rust. Detects the project's formatter (Prettier, Black, rustfmt, gofmt) and applies it.
---
```

### Name
- Format: **PASS** -- `code-formatter` is kebab-case, matches folder name, no reserved words

### Description
- Contains WHAT: **YES** -- "Format source code files using project-configured formatters"
- Contains WHEN: **NO** -- No trigger phrases. The description reads as a capability statement, not a trigger guide.
- Length: **234 characters** (well under 1024 limit)
- Trigger phrase coverage: **Poor** -- No phrases like "format my code", "run the formatter", "fix formatting", "auto-format", "lint and format". Claude may not know when to load this skill.

### Suggested Improved Description
```yaml
description: "Format source code files using the project's configured formatter (Prettier, Black, rustfmt, gofmt). Supports JavaScript, TypeScript, Python, Go, and Rust. Use when user says \"format my code\", \"run the formatter\", \"fix formatting\", \"auto-format this file\", \"apply prettier\", \"run black\", or asks to clean up code style. Do NOT use for linting rule changes or ESLint/Pylint configuration -- use linter-config skill instead."
```

---

## Instruction Quality

- **Word count:** 1,842 words (good -- lean and focused)
- **Writing style:** Imperative (consistently: "Detect the project's formatter", "Run the formatter", "Report the results")
- **Specificity:** Concrete (specific tool calls: `npx prettier --write`, `black {file}`, `rustfmt {file}`)
- **Structure:** Well-organized (3 steps: detect, format, report)

### Strengths
- Each formatter has its exact CLI invocation specified -- no ambiguity
- Detection logic is concrete: "Check for `.prettierrc`, `pyproject.toml [tool.black]`, `rustfmt.toml`"
- Output format is clearly defined: changed files list with before/after diff summary

### Issues
- **[Minor]** Step 2 says "Run the formatter" but doesn't specify what to do if the formatter binary is not installed. Should include a check-and-install or a clear error message.
- **[Minor]** No guidance on handling files with mixed formatting (e.g., a JS file that also contains embedded CSS).

---

## Progressive Disclosure Assessment

### Current Structure
```
code-formatter/
├── SKILL.md           (1,842 words)
├── references/        (0 files -- not present)
├── scripts/           (0 files -- not present)
├── assets/            (0 files -- not present)
└── examples/          (0 files -- not present)
```

### Assessment
SKILL.md is lean at 1,842 words, which is good. However, the skill handles 5 languages with different formatters, and the detection logic for each could benefit from a `references/formatter-detection.md` file. The lack of any supporting directories means all formatter-specific details are inline.

### Recommendations
1. Create `references/formatter-detection.md` with detailed detection logic, config file formats, and fallback behavior for each supported language.
2. Create `examples/` with at least one example showing a multi-file format run with mixed languages.
3. Consider a `scripts/detect-formatter.sh` that programmatically detects the project formatter, reducing the chance of Claude misidentifying it.

---

## Agentic Design Alignment

Assessment against Anthropic's Building Effective Agents principles:

| Principle | Assessment |
|-----------|-----------|
| Simplicity | **Good.** Three-step chain (detect -> format -> report) is the right level of complexity. |
| Transparency | **Partial.** The detection step runs silently. Should report which formatter was detected and why before proceeding. |
| Composability | **Good.** Doesn't assume exclusive access. Could be called after a linter skill. |
| Workflow pattern fitness | **Correct.** Prompt chaining fits -- fixed sequential steps where each feeds the next. |
| Complexity justification | **Proportional.** No over-engineering. |
| Human-in-the-loop | **Missing.** The skill formats files without confirmation. Should pause before applying changes to warn the user how many files will be modified, especially for project-wide formatting. |
| ACI design | **Good.** CLI commands are natural and well-specified. File paths as arguments are clear. |

---

## Issues

### Critical (0)
None.

### Major (2)
1. **SKILL.md, frontmatter** -- Description has no WHEN component and no trigger phrases. Claude may fail to load this skill when the user asks to format code, since the description doesn't match common user phrasings.
   **Fix:** Add trigger phrases and a negative trigger (see Suggested Improved Description above).

2. **SKILL.md, Step 2** -- No confirmation before formatting files. For project-wide formatting (potentially hundreds of files), this is a high-impact action that should pause for user confirmation.
   **Fix:** Add before Step 2: "If more than 5 files will be formatted, list the files and ask the user for confirmation before proceeding."

### Minor (3)
1. **SKILL.md, Step 1** -- No fallback behavior if no formatter config is detected. Should specify: "If no formatter configuration is found, ask the user which formatter to use rather than guessing."
2. **Skill directory** -- No `examples/` directory. A multi-language formatting example would demonstrate expected behavior.
3. **SKILL.md, Step 2** -- No handling for formatter not being installed. Should check if the binary exists and provide installation instructions if missing.

---

## Improvement Suggestions

### Priority 1: Add trigger phrases to description
**Problem:** The description has no WHEN component. It describes what the skill does but not when Claude should load it.
**Why it matters:** Per Anthropic's guide (Ch. 2), the description must include trigger phrases users would actually say. Without them, Claude's skill-loading heuristic may not match this skill to "format my code" or "run prettier."
**Fix:**
```
description: Format source code files using project-configured formatters. Supports JavaScript, TypeScript, Python, Go, and Rust. Detects the project's formatter (Prettier, Black, rustfmt, gofmt) and applies it.
```
becomes:
```
description: "Format source code files using the project's configured formatter (Prettier, Black, rustfmt, gofmt). Supports JavaScript, TypeScript, Python, Go, and Rust. Use when user says \"format my code\", \"run the formatter\", \"fix formatting\", \"auto-format this file\", \"apply prettier\", \"run black\", or asks to clean up code style. Do NOT use for linting rule changes or ESLint/Pylint configuration -- use linter-config skill instead."
```

### Priority 2: Add human-in-the-loop checkpoint before formatting
**Problem:** The skill formats files without user confirmation, even for project-wide operations that could modify hundreds of files.
**Why it matters:** Per "Building Effective Agents": "Agents can then pause for human feedback at checkpoints or when encountering blockers." Formatting is a write operation across potentially many files -- a classic case where confirmation adds value.
**Fix:**
```
### Step 2: Run the Formatter
Run the detected formatter on the target files.
```
becomes:
```
### Step 2: Confirm and Run the Formatter
If more than 5 files will be formatted, list the files and ask the user for confirmation before proceeding. For single-file or small batches (5 or fewer), proceed directly.
Run the detected formatter on the confirmed file set.
```

### Priority 3: Add examples directory
**Problem:** No examples exist. The skill handles 5 languages with different formatters, but there's no concrete demonstration of expected behavior.
**Why it matters:** Per Anthropic's guide (Ch. 2), examples should show "User says -> Actions taken -> Result." For a multi-language skill, examples help Claude understand the detection-to-execution flow for each language.
**Fix:**
Create `examples/multi-language-format.md`:
```markdown
### Format a mixed JS/Python project
**User:** "format all the code in this project"
**Actions:**
1. Detect formatters: found `.prettierrc` (JS/TS) and `pyproject.toml [tool.black]` (Python)
2. Identify 12 JS files and 8 Python files (20 total -- over threshold, ask user)
3. User confirms
4. Run `npx prettier --write` on 12 JS files
5. Run `black` on 8 Python files
**Result:** "Formatted 20 files (12 JS via Prettier, 8 Python via Black). 6 files had changes."
```

---

## What's Working Well

- **Clean three-step architecture.** Detect-format-report is the right decomposition for this task. No over-engineering.
- **Specific CLI invocations.** Each formatter has its exact command specified, eliminating ambiguity about flags and arguments.
- **Lean SKILL.md.** At 1,842 words, the body is well under the 3,000-word target while covering 5 languages.
- **Good composability.** The skill doesn't assume exclusive access and could naturally follow a linter or code-review skill.

---

## Checklist Status

- [x] Folder named in kebab-case
- [x] SKILL.md file exists (exact spelling)
- [x] YAML frontmatter has --- delimiters
- [x] name field: kebab-case, no spaces, no capitals
- [ ] description includes WHAT and WHEN
- [x] Description properly quoted for target platform
- [x] No XML tags in frontmatter
- [x] No unsupported fields for target platform
- [x] Instructions are clear and actionable
- [x] Tool specifications follow ACI design principles (natural formats, error-proofed, self-documenting)
- [ ] Error handling included
- [ ] Ground-truth verification checkpoints at key stages (for multi-step skills)
- [x] Stopping conditions defined for iterative/looping behavior (N/A -- single-pass)
- [ ] Human-in-the-loop checkpoints before irreversible actions
- [ ] Examples provided
- [x] Progressive disclosure used appropriately
- [x] SKILL.md under 5,000 words
- [x] No README.md in skill folder
- [x] Workflow pattern appropriate for the use case

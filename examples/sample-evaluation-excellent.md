# Skill Evaluation: api-client-gen

> Evaluated: 2026-03-20
> Evaluator: Claude Skill Evaluator
> Target platform: Claude Code
> Guidance: Anthropic Skill-Building Guide + Building Effective Agents

---

## Overall Score: 4.70/5

| Dimension | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Frontmatter Quality | 5/5 | 25% | 1.25 |
| Instruction Clarity & ACI Design | 5/5 | 20% | 1.00 |
| Progressive Disclosure | 5/5 | 15% | 0.75 |
| Composability | 5/5 | 10% | 0.50 |
| Error Handling & Verification | 4/5 | 10% | 0.40 |
| Examples & Documentation | 4/5 | 10% | 0.40 |
| Agentic Design Alignment | 4/5 | 10% | 0.40 |

**Verdict:** EXCELLENT

- EXCELLENT: 4.5-5.0
- GOOD: 3.5-4.4
- NEEDS IMPROVEMENT: 2.5-3.4
- NEEDS MAJOR REVISION: below 2.5

---

## Executive Summary

The api-client-gen skill is an excellent, well-structured skill that generates typed API client code from OpenAPI specs. Its frontmatter is model-quality with comprehensive trigger phrases and negative triggers, and its progressive disclosure is textbook — a lean 1,600-word SKILL.md backed by detailed language-specific references. The primary areas for improvement are adding verification checkpoints after code generation and expanding examples to cover error-path specs.

---

## Frontmatter Analysis

**Current frontmatter:**
```yaml
---
name: api-client-gen
description: "Generate typed API client code from an OpenAPI/Swagger spec. Supports TypeScript, Python, Go, and Rust. Produces fully typed request/response models, error handling, and authentication helpers. Use when user says \"generate an API client\", \"create a typed client from this spec\", \"build SDK from OpenAPI\", \"scaffold API bindings\", \"generate types from swagger\", or asks to create client code from an API specification. Do NOT use for writing API server code — use api-server skill instead. Do NOT use for testing APIs — use api-tester skill instead."
argument-hint: "<openapi-spec-path> [--lang ts|py|go|rs]"
---
```

### Name
- Format: **PASS** -- `api-client-gen` is kebab-case, matches folder name, no reserved words

### Description
- Contains WHAT: **YES** -- "Generate typed API client code from an OpenAPI/Swagger spec"
- Contains WHEN: **YES** -- 6 specific trigger phrases covering natural user phrasings
- Length: **612 characters** (well under 1024 limit)
- Trigger phrase coverage: **Excellent** -- covers "generate", "create", "build", "scaffold", plus two negative triggers

### Suggested Improved Description
```yaml
description: "Generate typed API client code from an OpenAPI/Swagger spec. Supports TypeScript, Python, Go, and Rust. Produces fully typed request/response models, error handling, and authentication helpers. Use when user says \"generate an API client\", \"create a typed client from this spec\", \"build SDK from OpenAPI\", \"scaffold API bindings\", \"generate types from swagger\", \"codegen from spec\", or asks to create client code from an API specification. Do NOT use for writing API server code — use api-server skill instead. Do NOT use for testing APIs — use api-tester skill instead."
```

Minor addition: "codegen from spec" as a trigger phrase.

---

## Instruction Quality

- **Word count:** 1,600 words (excellent — lean and focused)
- **Writing style:** Imperative (consistently: "Parse the OpenAPI spec", "Generate typed models", "Write the client module", "Validate the output compiles")
- **Specificity:** Concrete (specific output file structures per language, exact type mappings, auth pattern templates)
- **Structure:** Well-organized (5 steps: parse → models → client → auth → validate)

### Strengths
- Each language has its exact output structure specified: `src/api/models.ts`, `src/api/client.ts`, etc.
- Type mappings are explicit: `string → string`, `integer → number`, `array → T[]`
- Auth helpers cover Bearer, API Key, and OAuth2 patterns with concrete code skeletons
- Step 5 (validate) checks that generated code compiles — a built-in verification checkpoint

### Issues
- **[Minor]** Step 5 says "Validate the output compiles" but doesn't specify what to do if compilation fails. Should include a retry-or-report path.

---

## Progressive Disclosure Assessment

### Current Structure
```
api-client-gen/
├── SKILL.md           (1,600 words)
├── references/        (4 files, 3,200 total words)
│   ├── typescript-patterns.md   (900 words)
│   ├── python-patterns.md       (800 words)
│   ├── go-patterns.md           (750 words)
│   └── rust-patterns.md         (750 words)
├── scripts/           (0 files — not present)
├── assets/            (0 files — not present)
└── examples/          (2 files, 1,400 total words)
    ├── petstore-example.md      (800 words)
    └── auth-example.md          (600 words)
```

### Assessment
Textbook progressive disclosure. SKILL.md is lean at 1,600 words with the core workflow. Language-specific type mappings, patterns, and idioms are properly separated into per-language reference files. Two examples show concrete input/output for common cases.

### Recommendations
1. Consider adding `examples/error-paths.md` showing generation from a spec with error response schemas.
2. A `scripts/validate-output.sh` could programmatically check compilation across all supported languages.

---

## Agentic Design Alignment

Assessment against Anthropic's Building Effective Agents principles:

| Principle | Assessment |
|-----------|-----------|
| Simplicity | **Excellent.** 5-step sequential chain is the right pattern for parse → generate → validate. |
| Transparency | **Excellent.** Each step produces visible output files. The validation step reports compilation results. |
| Composability | **Excellent.** Two negative triggers point to adjacent skills. Could chain with api-tester after generation. |
| Workflow pattern fitness | **Correct.** Prompt chaining with a validation gate at the end. |
| Complexity justification | **Proportional.** 4 languages × 3 auth patterns justifies the reference file structure. |
| Human-in-the-loop | **Good.** Could benefit from a confirmation before writing files to a non-empty output directory. |
| ACI design | **Excellent.** argument-hint shows expected format. Output format is natural (source code files). |

---

## Issues

### Critical (0)
None.

### Major (0)
None.

### Minor (2)
1. **SKILL.md, Step 5** — No failure path if generated code doesn't compile. Should specify: "If compilation fails, report the error and attempt to fix the generated code. If the fix fails after one retry, report the issue and write the output anyway."
2. **examples/** — No example showing generation from a spec with error response schemas (4xx/5xx). This is a common real-world case.

---

## Improvement Suggestions

### Priority 1: Add compilation failure handling
**Problem:** Step 5 validates compilation but doesn't specify what happens on failure.
**Why it matters:** Per "Building Effective Agents": ground-truth verification requires acting on the result, not just checking. A verification step without a failure path is incomplete.
**Fix:**
```
### Step 5: Validate
Validate the output compiles.
```
becomes:
```
### Step 5: Validate
Validate the output compiles. If compilation fails, report the error and attempt to fix the generated code. If the fix fails after one retry, write the output with a warning comment at the top of each affected file.
```

### Priority 2: Add error-path example
**Problem:** Both examples show happy-path specs (200 responses). No example covers error schemas.
**Why it matters:** Per Anthropic's guide, examples should cover edge cases. Error response schemas (4xx/5xx with typed error bodies) are common in real-world OpenAPI specs.
**Fix:**
Create `examples/error-paths.md` showing generation from a spec with `components/schemas/Error` and 400/404/500 response definitions.

### Priority 3: Add human-in-the-loop for non-empty output directories
**Problem:** The skill writes generated files without checking if the output directory already contains code.
**Why it matters:** Per "Building Effective Agents": "Agents can then pause for human feedback at checkpoints." Overwriting existing files is a potentially destructive action that warrants confirmation.
**Fix:**
Add to Step 3: "If the output directory already contains files, list the files that will be overwritten and ask for confirmation before proceeding."

---

## What's Working Well

- **Model-quality frontmatter.** 6 trigger phrases, 2 negative triggers, descriptive argument-hint with flag syntax. This is how descriptions should be written.
- **Per-language reference files.** Each supported language gets its own reference document with idiomatic patterns, avoiding a bloated SKILL.md.
- **Built-in validation step.** Checking that generated code compiles is a concrete verification checkpoint most code-generation skills miss.
- **Auth pattern coverage.** Bearer, API Key, and OAuth2 are the three patterns that cover 95%+ of real-world APIs.

---

## Checklist Status

- [x] Folder named in kebab-case
- [x] SKILL.md file exists (exact spelling)
- [x] YAML frontmatter has --- delimiters
- [x] name field: kebab-case, no spaces, no capitals
- [x] description includes WHAT and WHEN
- [x] Description properly quoted for target platform
- [x] No XML tags in frontmatter
- [x] No unsupported fields for target platform
- [x] Instructions are clear and actionable
- [x] Tool specifications follow ACI design principles
- [x] Error handling included
- [x] Ground-truth verification checkpoints at key stages
- [ ] Stopping conditions defined for iterative/looping behavior (compilation retry needs explicit bound)
- [x] Human-in-the-loop checkpoints before irreversible actions
- [x] Examples provided
- [x] Progressive disclosure used appropriately
- [x] SKILL.md under 5,000 words
- [x] No README.md in skill folder
- [x] Workflow pattern appropriate for the use case

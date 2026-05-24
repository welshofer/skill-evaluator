# Skill Evaluation Rubric

Scoring criteria for each dimension, derived from Anthropic's "The Complete Guide to Building Skills for Claude" and "Building Effective Agents" engineering blog post.

## Contents
1. [Frontmatter Quality (25%)](#1-frontmatter-quality-25-weight)
2. [Instruction Clarity (20%)](#2-instruction-clarity-20-weight)
3. [Progressive Disclosure (15%)](#3-progressive-disclosure-15-weight)
4. [Composability (10%)](#4-composability-10-weight)
5. [Error Handling & Verification (10%)](#5-error-handling--verification-10-weight)
6. [Examples & Documentation (10%)](#6-examples--documentation-10-weight)
7. [Agentic Design Alignment (10%)](#7-agentic-design-alignment-10-weight)
8. [Verdict Thresholds](#verdict-thresholds)

---

## 1. Frontmatter Quality (25% weight)

The frontmatter is the most important part of a skill -- it determines whether Claude loads the skill at all.

| Score | Criteria |
|-------|----------|
| 5 | Name is kebab-case matching folder. Description clearly states WHAT the skill does, WHEN to use it with 3+ specific trigger phrases, and key capabilities. Under 1024 chars. No XML. Frontmatter fields are appropriate for the target platform (see platform-specific rules below). For Claude Code: optional fields (allowed-tools, metadata, license, compatibility) present where relevant. For Desktop/Web: only name and description, properly quoted. |
| 4 | Name correct. Description has WHAT and WHEN with 2+ trigger phrases. Minor gaps in trigger coverage. |
| 3 | Name correct. Description has WHAT but WHEN is vague or has only 1 trigger phrase. |
| 2 | Name has issues (underscores, mixed case). Description is generic ("helps with projects"). Missing WHEN entirely. |
| 1 | Missing frontmatter delimiters, missing required fields, or contains XML brackets. Name uses reserved words. |

### Key principles (from Guide, Ch. 2):
- Description structure: `[What it does] + [When to use it] + [Key capabilities]`
- Must include trigger phrases users would actually say
- Under 1024 characters, no XML angle brackets
- Name in kebab-case, matching folder name
- No "claude" or "anthropic" in name

### Platform-specific frontmatter rules

**Claude Code:**
- Supports extended fields: `allowed-tools`, `user-invocable`, `argument-hint`, `license`, `metadata`, `compatibility`
- `allowed-tools` is optional but useful for restricting tool access (security, cost control)
- Both quoted and unquoted description strings are accepted

**Claude Desktop / claude.ai:**
- Only `name` and `description` are recognized. Any other fields (e.g., `allowed-tools`) will cause YAML validation failures on import.
- Descriptions must be properly quoted: either double-quoted with escaped inner quotes (`\"`) or using YAML block scalar (`>`)
- Unquoted strings containing `"`, `:`, `#`, or other YAML special characters may fail strict validation

**Evaluating for "Both" platforms:**
- Apply the stricter Desktop/Web rules to frontmatter
- Note any Claude Code-specific features (like `allowed-tools`) as recommendations for a Code-only variant, not as missing fields

---

## 2. Instruction Clarity (20% weight)

Instructions must be specific enough that Claude can follow them without ambiguity. Where the skill specifies tool usage patterns, those patterns should follow ACI (Agent-Computer Interface) design principles.

| Score | Criteria |
|-------|----------|
| 5 | All instructions use imperative/infinitive form. Every step is concrete with specific tool calls, parameters, or outputs. Includes validation criteria at each stage. Expected outputs described. Tool specifications follow ACI best practices (see below). |
| 4 | Mostly imperative form. Steps are concrete. Minor gaps in specificity (e.g., one step says "validate" without specifying how). Tool usage mostly well-specified. |
| 3 | Mix of imperative and passive. Some steps are vague ("handle errors appropriately"). Key workflow is clear but details missing. Tool formats functional but not optimized. |
| 2 | Predominantly passive/descriptive. Multiple vague steps. Claude would need to improvise significantly. Tool usage ambiguous or poorly specified. |
| 1 | Instructions are aspirational statements rather than actionable steps. No clear workflow. |

### Key principles (from Guide, Ch. 2):
- Use imperative form: "Run `python scripts/validate.py`" not "You should validate"
- Include expected outputs: "Expected output: [describe what success looks like]"
- Be specific: `CRITICAL: Before calling create_project, verify: [list]`
- Put critical instructions at the top with `## Important` or `## Critical` headers

### From "Building Effective Agents":
- "Invest in clear tool documentation including example usage, edge cases, and input requirements"
- Keep formats "close to what the model has seen naturally occurring in text"

### ACI (Agent-Computer Interface) design criteria

When a skill specifies how to use tools, formats, or parameters, evaluate against these principles from Appendix 2 of "Building Effective Agents":

| Criterion | What to look for |
|-----------|-----------------|
| **Token-friendly format** | Does the skill give the model enough room to "think" before writing itself into a corner? Prefer formats that allow streaming output over those requiring upfront counts (e.g., markdown over diffs with chunk headers). |
| **Natural format** | Are output/input formats close to what the model has seen in naturally occurring text? Markdown > JSON-with-escaping. Plain text > complex structured formats. |
| **No formatting overhead** | Does the skill avoid requiring the model to maintain accurate counts, escape strings, or track line numbers? These are common error sources. |
| **Poka-yoke (error-proofing)** | Are tool arguments designed to prevent mistakes? E.g., requiring absolute paths instead of relative paths, using enums instead of free-text for known categories, providing defaults for optional params. |
| **Self-documenting parameters** | Would a "junior developer" understand each parameter from its name and description alone? Are similar tools clearly disambiguated? |

---

## 3. Progressive Disclosure (15% weight)

Skills use a three-level system to minimize token usage while maintaining expertise.

| Score | Criteria |
|-------|----------|
| 5 | SKILL.md is lean (under 3,000 words). Detailed docs in references/. SKILL.md references these clearly. Supporting scripts in scripts/. Templates in assets/. Each level serves its purpose. |
| 4 | SKILL.md under 5,000 words. Some reference material properly separated. Clear pointers to supporting files. |
| 3 | SKILL.md is self-contained but reasonable length (under 5,000 words). No references/ but content doesn't obviously need splitting. |
| 2 | SKILL.md over 5,000 words with content that should be in references/. Or has references/ but SKILL.md doesn't link to them. |
| 1 | SKILL.md is massive (>8,000 words) with everything inline. Or references exist but are broken/unreferenced. |

### Key principles (from Guide, Ch. 1):
- **Level 1 (YAML frontmatter):** Always in system prompt. Just enough to decide when to load.
- **Level 2 (SKILL.md body):** Loaded when relevant. Full instructions and guidance.
- **Level 3 (Linked files):** Discovered as needed. Detailed docs, examples, scripts.
- "Keep SKILL.md under 5,000 words"
- "Move detailed docs to references/ and link to them"

---

## 4. Composability (10% weight)

Skills should work alongside other skills without conflict.

| Score | Criteria |
|-------|----------|
| 5 | Explicitly designed for composition. Doesn't assume exclusive access. Clear scope boundaries. Uses negative triggers to avoid overlap with related skills. |
| 4 | Works well alongside others. Reasonable scope. No assumption of exclusivity. |
| 3 | Generally composable but scope could overlap with common skills. No explicit boundary-setting. |
| 2 | Assumes it handles broad categories that overlap with other likely skills. |
| 1 | Explicitly assumes it's the only skill active. Overrides or conflicts with standard capabilities. |

### Key principles (from Guide, Ch. 1):
- "Claude can load multiple skills simultaneously. Your skill should work well alongside others, not assume it's the only capability available."
- Use negative triggers to disambiguate: "Do NOT use for simple data exploration (use data-viz skill instead)"

### From "Building Effective Agents":
- "Simple, composable patterns rather than complex frameworks"
- Tools should have clear, non-overlapping responsibilities

---

## 5. Error Handling & Verification (10% weight)

Skills should anticipate failure modes, verify progress through environment feedback, and bound iterative behavior.

| Score | Criteria |
|-------|----------|
| 5 | Comprehensive troubleshooting section. Common errors listed with cause and solution. Graceful degradation paths. Rollback instructions for multi-step workflows. Ground-truth verification checkpoints at key stages. Explicit stopping conditions for any iterative or looping behavior. |
| 4 | Key errors covered. Solutions provided. Some verification checkpoints present. Stopping conditions implied but not explicit. Some gaps in edge cases. |
| 3 | Basic error handling. Mentions that errors can occur but limited guidance. No verification checkpoints. No stopping conditions for iterative steps. |
| 2 | Minimal error handling. "Handle errors appropriately" without specifics. No awareness of compounding errors in multi-step workflows. |
| 1 | No error handling or troubleshooting guidance at all. |

### Key principles (from Guide, Ch. 2):
- Include error handling sections with specific error messages, causes, and solutions
- For multi-step workflows, include rollback instructions
- "For critical validations, consider bundling a script that performs the checks programmatically"

### From "Building Effective Agents":
- **Ground-truth verification:** "During execution, it's crucial for the agents to gain 'ground truth' from the environment at each step (such as tool call results or code execution) to assess its progress." Skills with multi-step workflows should specify verification checkpoints — e.g., "after generating the file, read it back to confirm correctness."
- **Stopping conditions:** "It's also common to include stopping conditions (such as a maximum number of iterations) to maintain control." Skills that involve loops, retries, or iterative refinement should define explicit bounds (e.g., "retry up to 3 times", "iterate until score > 4.0 or 5 rounds, whichever comes first").
- **Compounding errors:** "Autonomous nature increases costs and compounds errors." Each unverified step in a multi-step workflow is an opportunity for errors to compound. The more autonomous the skill, the more important verification checkpoints become.
- **Sandboxed testing:** "Extensive sandboxed testing and appropriate guardrails remain essential."

---

## 6. Examples & Documentation (10% weight)

Concrete examples demonstrate intended usage and expected outcomes.

| Score | Criteria |
|-------|----------|
| 5 | Multiple examples covering common scenarios and edge cases. Each shows user input, expected actions, and result. Examples reference specific tool calls or outputs. |
| 4 | 2+ examples covering the main use case. Clear input/output expectations. |
| 3 | 1 example or examples that are too brief to be useful. |
| 2 | Examples mentioned but incomplete or hypothetical. |
| 1 | No examples at all. |

### Key principles (from Guide, Ch. 2):
- Include examples showing: User says -> Actions taken -> Result
- Use case definitions should include Trigger, Steps, and Result
- "Iterate on a single challenging task until Claude succeeds, then extract the winning approach"

---

## 7. Agentic Design Alignment (10% weight)

How well the skill follows Anthropic's principles for effective agent design.

| Score | Criteria |
|-------|----------|
| 5 | Uses the simplest pattern that works (no unnecessary orchestration). Steps are transparent to the user. Tools are well-specified. Avoids over-engineering. Uses the appropriate workflow pattern for the use case (see pattern guide below). Includes human-in-the-loop checkpoints where stakes or ambiguity warrant them. Defines stopping conditions for any iterative or looping workflows. |
| 4 | Generally simple and transparent. Appropriate pattern choice. Minor areas of unnecessary complexity. Human checkpoints present for high-stakes steps. Stopping conditions implied but not explicit. |
| 3 | Functional but uses more complexity than needed. Or pattern choice is suboptimal for the use case. No human checkpoints even where they'd add value. No stopping conditions for iterative steps. |
| 2 | Over-engineered for what it does. Opaque decision-making. Wrong pattern for the problem. No consideration of when to pause for user input. |
| 1 | Unnecessarily complex architecture. Black-box behavior. Would be better as a simple prompt. |

### Key principles (from "Building Effective Agents"):
- **Simplicity:** "The most effective teams use simple, composable patterns rather than complex frameworks"
- **Transparency:** "Explicitly show agent planning steps for user understanding and trust"
- **Start simple:** "Start with simple prompts, optimize them with comprehensive evaluation, and add multi-step agentic systems only when simpler solutions fall short"
- **Complexity justification:** Complexity must be justified by the task. A skill that implements an orchestrator-worker pattern for a simple sequential task is over-engineered. Evaluate whether the skill's architecture is proportional to its problem.
- **Human-in-the-loop:** "Agents can then pause for human feedback at checkpoints or when encountering blockers." Skills should specify when to check with the user vs. proceed autonomously — especially before irreversible actions.
- **Stopping conditions:** "It's also common to include stopping conditions (such as a maximum number of iterations) to maintain control." Skills with loops or iterative refinement should have explicit bounds.
- **Tool design:** "Craft thorough Agent-Computer Interfaces through meticulous tool specification"

### Workflow pattern fitness guide

When evaluating, assess whether the skill uses the right pattern for its use case:

| Pattern | When it fits | Red flag if used when... |
|---------|-------------|------------------------|
| **Prompt chaining** | Task decomposes into fixed sequential subtasks; each step is simpler than the whole | The steps aren't truly sequential or intermediate gates aren't needed |
| **Routing** | Distinct input categories need specialized handling; classification is reliable | Categories overlap heavily or a single prompt handles all cases well |
| **Parallelization** | Independent subtasks can run simultaneously, or multiple perspectives improve confidence | Subtasks depend on each other's output |
| **Orchestrator-workers** | Subtasks can't be predicted in advance; the number and nature of steps depend on input | The task is predictable and fixed — use chaining instead |
| **Evaluator-optimizer** | Clear evaluation criteria exist; iterative refinement measurably improves output | No clear quality signal to evaluate against, or one pass is sufficient |
| **Simple augmented LLM** | A single well-prompted call with retrieval/tools is sufficient | The skill adds orchestration layers that don't improve outcomes |

---

## Verdict Thresholds

| Weighted Average | Verdict |
|-----------------|---------|
| 4.5 - 5.0 | EXCELLENT |
| 3.5 - 4.4 | GOOD |
| 2.5 - 3.4 | NEEDS IMPROVEMENT |
| Below 2.5 | NEEDS MAJOR REVISION |

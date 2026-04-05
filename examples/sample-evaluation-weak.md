# Skill Evaluation: quick-deploy

> Evaluated: 2026-03-20
> Evaluator: Claude Skill Evaluator
> Target platform: Claude Code
> Guidance: Anthropic Skill-Building Guide + Building Effective Agents

---

## Overall Score: 1.90/5

| Dimension | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Frontmatter Quality | 2/5 | 25% | 0.50 |
| Instruction Clarity & ACI Design | 2/5 | 20% | 0.40 |
| Progressive Disclosure | 2/5 | 15% | 0.30 |
| Composability | 3/5 | 10% | 0.30 |
| Error Handling & Verification | 1/5 | 10% | 0.10 |
| Examples & Documentation | 1/5 | 10% | 0.10 |
| Agentic Design Alignment | 2/5 | 10% | 0.20 |

**Verdict:** NEEDS MAJOR REVISION

- EXCELLENT: 4.5-5.0
- GOOD: 3.5-4.4
- NEEDS IMPROVEMENT: 2.5-3.4
- NEEDS MAJOR REVISION: below 2.5

---

## Executive Summary

The quick-deploy skill attempts to handle deployment to multiple cloud providers but suffers from critical gaps: a vague description with no trigger phrases, no error handling for a workflow that runs destructive commands in production, and no examples. The skill's biggest risk is its lack of human-in-the-loop checkpoints — it runs `terraform apply` and pushes Docker images without confirmation. Significant revision is needed before this skill is safe to use.

---

## Frontmatter Analysis

**Current frontmatter:**
```yaml
---
name: quick_deploy
description: Deploy applications to cloud providers. Handles AWS, GCP, and Azure deployments with Docker and Terraform.
---
```

### Name
- Format: **FAIL** -- `quick_deploy` uses underscores instead of kebab-case. Should be `quick-deploy`.

### Description
- Contains WHAT: **YES** -- "Deploy applications to cloud providers"
- Contains WHEN: **NO** -- No trigger phrases at all. The description is a capability statement.
- Length: **107 characters** (very short — room to add trigger phrases)
- Trigger phrase coverage: **None** -- No phrases like "deploy this", "push to prod", "ship to AWS", "deploy to staging"

### Suggested Improved Description
```yaml
description: "Deploy applications to AWS, GCP, or Azure using Docker and Terraform. Use when user says \"deploy this\", \"push to prod\", \"ship to AWS\", \"deploy to staging\", \"terraform apply\", \"deploy to cloud\", or asks to deploy an application to a cloud provider. Do NOT use for CI/CD pipeline configuration — use ci-setup skill instead. Do NOT use for local Docker development — use docker-dev skill instead."
```

---

## Instruction Quality

- **Word count:** 6,200 words (over-long — should be under 5,000)
- **Writing style:** Mixed (some imperative, some passive: "The deployment should be configured...", "It is recommended to...")
- **Specificity:** Mixed (AWS steps are concrete with exact CLI commands; GCP and Azure sections say "follow similar steps")
- **Structure:** Needs work (no numbered steps, long prose paragraphs, cloud providers not clearly separated)

### Strengths
- AWS section has specific `aws ecs` and `terraform` commands
- Dockerfile templates are provided inline

### Issues
- **[Major]** At 6,200 words, SKILL.md exceeds the 5,000-word guideline. Cloud-provider-specific details should be in `references/`.
- **[Major]** GCP and Azure sections say "follow similar steps as AWS" without specifying the actual commands — Claude would need to improvise significantly.
- **[Major]** No numbered steps. The workflow is described in prose paragraphs, making it hard to follow.
- **[Minor]** Mixed writing style. Some sections use imperative form, others are passive/descriptive.

---

## Progressive Disclosure Assessment

### Current Structure
```
quick-deploy/
├── SKILL.md           (6,200 words)
├── references/        (0 files — not present)
├── scripts/           (0 files — not present)
├── assets/            (0 files — not present)
└── examples/          (0 files — not present)
```

### Assessment
Everything is inline in a 6,200-word SKILL.md. No supporting directories exist. The Dockerfile templates, cloud-provider-specific commands, and Terraform configs should all be in `references/`. The three-level system is not used at all.

### Recommendations
1. Create `references/aws-deploy.md`, `references/gcp-deploy.md`, `references/azure-deploy.md` with provider-specific commands and configs.
2. Create `references/dockerfile-templates.md` for the inline Dockerfile content.
3. Create `examples/` with at least one end-to-end deployment example.
4. Reduce SKILL.md to the core workflow (detect provider → configure → build → deploy → verify), targeting under 2,000 words.

---

## Agentic Design Alignment

Assessment against Anthropic's Building Effective Agents principles:

| Principle | Assessment |
|-----------|-----------|
| Simplicity | **Over-engineered.** Tries to handle 3 cloud providers, 2 deployment tools (Docker + Terraform), and multiple app types in a single skill. Should be split or use routing. |
| Transparency | **Poor.** No numbered steps. Workflow is embedded in prose. Claude's plan would not be visible to the user. |
| Composability | **Acceptable.** Doesn't assume exclusivity, but also doesn't define boundaries with related skills. |
| Workflow pattern fitness | **Wrong pattern.** Should use routing (classify provider → dispatch to provider-specific chain) instead of one massive prompt. |
| Complexity justification | **Disproportionate.** A single skill handling AWS + GCP + Azure + Docker + Terraform is too broad for the complexity level it implements. |
| Human-in-the-loop | **Critical gap.** The skill runs `terraform apply` and `docker push` — destructive, production-affecting commands — without any confirmation checkpoint. This is the most serious issue. |
| ACI design | **Poor.** No argument-hint. No structured way to specify provider, environment, or app type. |

---

## Issues

### Critical (1)
1. **SKILL.md, deployment steps** — The skill runs `terraform apply` and pushes Docker images to production registries without any human confirmation. These are irreversible, production-affecting actions that absolutely require a checkpoint.
   **Fix:** Add before any deployment command: "List the resources that will be created/modified and ask the user for explicit confirmation before running `terraform apply` or `docker push`."

### Major (4)
1. **SKILL.md, frontmatter** — Name uses underscores (`quick_deploy`). Must be kebab-case (`quick-deploy`).
   **Fix:** Rename folder and update name field to `quick-deploy`.

2. **SKILL.md, frontmatter** — Description has no WHEN component and no trigger phrases. Claude may not load this skill when the user says "deploy this app."
   **Fix:** See Suggested Improved Description above.

3. **SKILL.md, body** — At 6,200 words, exceeds the 5,000-word guideline with cloud-provider details that should be in `references/`.
   **Fix:** Move provider-specific sections to `references/aws-deploy.md`, `references/gcp-deploy.md`, `references/azure-deploy.md`.

4. **SKILL.md, GCP/Azure sections** — Instructions say "follow similar steps as AWS" without specifying actual commands. Claude would need to improvise the entire GCP and Azure deployment.
   **Fix:** Write complete, concrete instructions for each provider in the respective reference files.

### Minor (2)
1. **Skill directory** — No `examples/` directory. A deployment is a complex, multi-step operation — at least one end-to-end example is essential.
2. **SKILL.md, frontmatter** — No `argument-hint`. Users should know the skill accepts a provider and environment argument.

---

## Improvement Suggestions

### Priority 1: Add human-in-the-loop before destructive commands
**Problem:** The skill runs `terraform apply` and `docker push` to production without user confirmation.
**Why it matters:** Per "Building Effective Agents": "Agents can then pause for human feedback at checkpoints or when encountering blockers." Running infrastructure changes and pushing to production registries are textbook cases for confirmation. This is a safety issue, not just a quality issue.
**Fix:**
```
Run `terraform apply` to create the infrastructure.
Push the Docker image to the registry.
```
becomes:
```
Show the user the `terraform plan` output. List all resources that will be created, modified, or destroyed. Ask for explicit confirmation before running `terraform apply`.

After building the Docker image, show the image tag and target registry. Ask for confirmation before running `docker push`.
```

### Priority 2: Fix name to kebab-case
**Problem:** Folder and name field use `quick_deploy` (underscores) instead of `quick-deploy` (kebab-case).
**Why it matters:** Per Anthropic's guide (Ch. 2): name must be kebab-case, matching the folder name. Underscores may cause skill-loading failures on some platforms.
**Fix:**
```yaml
name: quick_deploy
```
becomes:
```yaml
name: quick-deploy
```
And rename the folder from `quick_deploy/` to `quick-deploy/`.

### Priority 3: Move provider details to references/
**Problem:** All three cloud providers' commands, configs, and Terraform templates are inline in a 6,200-word SKILL.md.
**Why it matters:** Per Anthropic's guide: "Keep SKILL.md under 5,000 words" and "Move detailed docs to references/ and link to them." Provider-specific details are Level 3 material that should be loaded only when needed.
**Fix:**
```
quick_deploy/
└── SKILL.md           (6,200 words, everything inline)
```
becomes:
```
quick-deploy/
├── SKILL.md           (~1,500 words, core workflow only)
└── references/
    ├── aws-deploy.md
    ├── gcp-deploy.md
    └── azure-deploy.md
```

---

## What's Working Well

- **AWS section is detailed.** The AWS deployment steps include specific `aws ecs`, `docker build`, and `terraform` commands with concrete parameters. If the GCP and Azure sections matched this quality, the instruction score would be significantly higher.
- **Dockerfile templates are useful.** The inline Dockerfile examples for Node.js and Python apps are practical starting points (though they should be in `references/`).

---

## Checklist Status

- [ ] Folder named in kebab-case (uses underscores)
- [x] SKILL.md file exists (exact spelling)
- [x] YAML frontmatter has --- delimiters
- [ ] name field: kebab-case, no spaces, no capitals (uses underscores)
- [ ] description includes WHAT and WHEN (missing WHEN)
- [x] Description properly quoted for target platform
- [x] No XML tags in frontmatter
- [x] No unsupported fields for target platform
- [ ] Instructions are clear and actionable (GCP/Azure sections vague)
- [ ] Tool specifications follow ACI design principles (no argument-hint, no structured params)
- [ ] Error handling included (none)
- [ ] Ground-truth verification checkpoints at key stages (none)
- [x] Stopping conditions defined for iterative/looping behavior (N/A — single-pass)
- [ ] Human-in-the-loop checkpoints before irreversible actions (runs terraform apply without confirmation)
- [ ] Examples provided (none)
- [ ] Progressive disclosure used appropriately (everything inline at 6,200 words)
- [ ] SKILL.md under 5,000 words (6,200 words)
- [x] No README.md in skill folder
- [ ] Workflow pattern appropriate for the use case (should use routing, not single prompt)

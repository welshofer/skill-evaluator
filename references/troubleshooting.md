# Troubleshooting

Common edge cases and how to handle them:

| Situation | Action |
|-----------|--------|
| Skill folder exists but is empty | Score all dimensions as 1/5. Report as Critical: "No SKILL.md found." |
| SKILL.md exists but references/ files are missing or unreadable | Evaluate what's available. Note missing references as a Minor issue. Score Progressive Disclosure based on what exists. |
| Binary files in the skill folder (images, compiled assets) | Skip word counts for binary files. Note their presence in the structure tree. Only count text-based files for reference word counts. |
| Skill name given but not found in `~/.claude/skills/` or `~/.claude/plugins/` | Also search the current working directory and `~/.claude/plugins/*/skills/`. Report all paths searched, then ask the user for the full path. |
| SKILL.md is over 8,000 words | Flag as a Major issue in both Progressive Disclosure and Instruction Clarity. The skill likely needs content moved to references/. |
| Frontmatter has extra unknown fields | Not an error — note them in the Frontmatter Analysis but do not penalize. |
| Skill-evaluator's own reference files (rubric, template) are missing | Use the embedded fallback dimensions and weights from Step 3. Note in the report header. See Step 3 self-dependency check. |
| Output file already exists in the current directory | Append a date suffix: `skill-evaluation-{name}-{YYYYMMDD}.md`. Do not silently overwrite. |
| Verification gate fails (missing score line or mismatched verdict) | Recompute and rewrite the scorecard section **once**. If it still mismatches after that single rewrite, emit the report with an explicit "⚠ score-arithmetic discrepancy" note rather than rewriting again — do not loop. |

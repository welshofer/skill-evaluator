#!/usr/bin/env python3
"""Collect structural and frontmatter metrics for a target skill.

Poka-yoke for the skill-evaluator workflow: this script computes the MECHANICAL
counts the evaluator would otherwise tally by hand (body/reference word counts,
the post-block-scalar description character count, file inventories) so the
model never has to maintain accurate counts itself. It does NOT make semantic
judgments — WHAT/WHEN coverage, trigger-phrase counting, and description
quoting remain the model's job; this script only surfaces inputs for them
(fields_present, description_has_xml_brackets, etc.). Output is a single JSON
object on stdout.

Usage:
    python3 scripts/gather_metrics.py <skill-dir-or-SKILL.md-path>

Exit codes:
    0  metrics emitted (check the "errors" array for non-fatal issues)
    2  target not found / no SKILL.md
"""

import json
import os
import re
import sys

TEXT_EXTS = {".md", ".txt", ".rst", ".json", ".yaml", ".yml", ".py", ".sh", ".js", ".ts"}
SUPPORT_DIRS = ["references", "scripts", "assets", "examples"]
RESERVED_NAME_WORDS = ("claude", "anthropic")


def word_count(text: str) -> int:
    return len(text.split())


def split_frontmatter(raw: str):
    """Return (frontmatter_text, body_text, error_or_None).

    Frontmatter must be a leading block delimited by '---' lines.
    """
    # Opening delimiter must be a '---' line on its own (allow CRLF / trailing spaces).
    if not re.match(r"^---[ \t]*\r?\n", raw):
        return None, raw, "missing opening '---' frontmatter delimiter"
    # Match leading ---\n ... \n---\n. The content group is either "non-empty
    # content ending in a newline" or "empty" — this requires the closing '---'
    # to start its own line (so a value ending in '---' is not mistaken for the
    # delimiter) while still allowing an empty frontmatter block (---\n---\n).
    m = re.match(r"^---[ \t]*\r?\n(.*?\r?\n|)---[ \t]*\r?\n?(.*)$", raw, re.DOTALL)
    if not m:
        # Opening '---' was present but no closing delimiter follows, so there
        # is no well-defined body. Return "" rather than the whole file, or the
        # frontmatter block would be miscounted as body (body_word_count).
        return None, "", "missing closing '---' frontmatter delimiter"
    return m.group(1), m.group(2), None


def parse_frontmatter_fallback(fm_text: str) -> dict:
    """Best-effort frontmatter parser used only when PyYAML is unavailable.

    Handles top-level ``key: value`` pairs and block scalars (``>``/``|`` with
    optional chomping/indent indicators). Block-scalar bodies are folded (``>``)
    or newline-joined (``|``) so a multi-line ``description: >`` is captured in
    full rather than truncated to the indicator character. This is an
    approximation, not a YAML implementation — it exists so the rendered
    description count stays meaningful without PyYAML.
    """
    fm: dict = {}
    lines = fm_text.splitlines()
    i = 0
    while i < len(lines):
        mm = re.match(r"^([A-Za-z0-9_-]+):[ \t]*(.*)$", lines[i])
        if not mm:
            i += 1
            continue
        key, val = mm.group(1), mm.group(2).strip()
        i += 1
        if val[:1] in ("|", ">"):
            folded = val[0] == ">"
            block = []
            while i < len(lines):
                cur = lines[i]
                if cur.strip() == "":
                    block.append("")
                elif cur[:1].isspace():  # indented continuation of the scalar
                    block.append(cur.strip())
                else:
                    break  # a new top-level key ends the block
                i += 1
            while block and block[0] == "":
                block.pop(0)
            while block and block[-1] == "":
                block.pop()
            fm[key] = (" " if folded else "\n").join(block)
        else:
            fm[key] = val
    return fm


def main():
    if len(sys.argv) != 2:
        print("usage: gather_metrics.py <skill-dir-or-SKILL.md-path>", file=sys.stderr)
        sys.exit(2)

    target = os.path.abspath(sys.argv[1])
    if os.path.isdir(target):
        skill_dir = target
        skill_md = os.path.join(target, "SKILL.md")
    else:
        skill_md = target
        skill_dir = os.path.dirname(target)

    result = {
        "skill_dir": skill_dir,
        "skill_md_path": skill_md,
        "errors": [],
        "frontmatter": {},
        "structure": {},
    }

    if not os.path.isfile(skill_md):
        result["errors"].append("CRITICAL: SKILL.md not found at expected path")
        print(json.dumps(result, indent=2))
        sys.exit(2)

    with open(skill_md, "r", encoding="utf-8", errors="replace") as fh:
        raw = fh.read()

    fm_text, body, fm_err = split_frontmatter(raw)
    if fm_err:
        result["errors"].append(f"CRITICAL: {fm_err}")

    result["body_word_count"] = word_count(body)

    # Parse frontmatter (prefer PyYAML; degrade gracefully).
    fm = {}
    if fm_text is not None:
        try:
            import yaml  # type: ignore

            fm = yaml.safe_load(fm_text) or {}
            if not isinstance(fm, dict):
                result["errors"].append("frontmatter did not parse to a mapping")
                fm = {}
        except ImportError:
            result["errors"].append("PyYAML unavailable; frontmatter parsed heuristically")
            fm = parse_frontmatter_fallback(fm_text)
        except Exception as exc:  # malformed YAML
            result["errors"].append(f"CRITICAL: frontmatter YAML parse error: {exc}")

    name = str(fm.get("name", "")).strip() if fm.get("name") is not None else ""
    desc = str(fm.get("description", "")).strip() if fm.get("description") is not None else ""

    result["frontmatter"] = {
        "fields_present": sorted(fm.keys()),
        "name": name,
        "name_is_kebab_case": bool(re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name)),
        "name_has_reserved_word": any(w in name.lower() for w in RESERVED_NAME_WORDS),
        "name_matches_folder": name == os.path.basename(skill_dir.rstrip("/")),
        "description_char_count": len(desc),
        "description_under_1024": len(desc) < 1024,
        "description_has_xml_brackets": ("<" in desc and ">" in desc),
        "description_word_count": word_count(desc),
    }

    # Structure inventory.
    dirs_present = []
    for d in SUPPORT_DIRS:
        dpath = os.path.join(skill_dir, d)
        if os.path.isdir(dpath):
            try:
                entries = sorted(os.listdir(dpath))
            except OSError as exc:
                result["errors"].append(f"could not list {d}/: {exc}")
                continue
            files = [
                f for f in entries
                if not f.startswith(".") and os.path.isfile(os.path.join(dpath, f))
            ]
            total_words = 0
            counted = []
            for f in files:
                ext = os.path.splitext(f)[1].lower()
                if ext in TEXT_EXTS:
                    try:
                        with open(os.path.join(dpath, f), "r", encoding="utf-8", errors="replace") as ff:
                            total_words += word_count(ff.read())
                        counted.append(f)
                    except OSError as exc:
                        result["errors"].append(f"could not read {d}/{f}: {exc}")
            dirs_present.append(d)
            result["structure"][d] = {
                "file_count": len(files),
                "files": files,
                "text_word_count": total_words,
                "counted_text_files": counted,
            }

    result["structure"]["support_dirs_present"] = dirs_present
    result["structure"]["support_dir_count"] = len(dirs_present)
    result["structure"]["readme_present"] = os.path.isfile(os.path.join(skill_dir, "README.md"))

    # Verification-gate pre-flight (mirrors Step 2 of SKILL.md).
    result["preflight"] = {
        "body_word_count_gt_0": result["body_word_count"] > 0,
        "description_char_count_gt_0": result["frontmatter"]["description_char_count"] > 0,
        "name_present": bool(name),
    }

    print(json.dumps(result, indent=2))
    sys.exit(0)


if __name__ == "__main__":
    main()

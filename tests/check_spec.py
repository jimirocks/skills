#!/usr/bin/env python3
"""Validate all skills under skills/ against the agentskills.io specification.

Checks:
- SKILL.md exists with YAML frontmatter
- `name`: 1..64 chars, lowercase alphanumeric + single hyphens, matches directory
- `description`: 1..1024 chars, non-empty
- Spec-only frontmatter keys (portability across OpenCode, Claude, Codex, Cursor)
- Body budget: < 500 lines and < 20,000 chars (~5,000 tokens)
- Bundled paths referenced in SKILL.md exist and stay one level deep
- No `tests/` directory bundled inside an installable skill

Usage:
    python3 tests/check_spec.py [skills_dir]

Exit codes: 0 clean, 1 findings, 2 input error.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

SPEC_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
REF_RE = re.compile(r"(?<![A-Za-z0-9_/-])((?:references|scripts|assets)/[A-Za-z0-9_./-]+)")


def parse_frontmatter(text: str):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, 0, lines
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            data: dict[str, str] = {}
            current_key: str | None = None
            for raw in lines[1:idx]:
                if not raw.strip() or raw.lstrip().startswith("#"):
                    continue
                if raw.startswith((" ", "\t")) and current_key is not None:
                    data[current_key] = (data[current_key] + " " + raw.strip()).strip()
                    continue
                m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", raw)
                if m:
                    current_key = m.group(1)
                    val = m.group(2).strip()
                    if val in (">", "|", ">-", "|-"):
                        val = ""
                    data[current_key] = val.strip("'\"")
            return data, idx, lines
    return None, 0, lines


def check_skill(skill_dir: Path) -> list[str]:
    errors: list[str] = []
    skill_md = skill_dir / "SKILL.md"
    rel = skill_dir.as_posix()

    if not skill_md.is_file():
        return [f"{rel}: missing SKILL.md"]

    if (skill_dir / "tests").exists():
        errors.append(f"{rel}/tests: test fixtures must live outside the installable skill directory")

    text = skill_md.read_text(encoding="utf-8")
    fm, fm_end, lines = parse_frontmatter(text)
    if fm is None:
        return [f"{skill_md}:1: missing YAML frontmatter (--- block)"]

    unknown = sorted(set(fm) - SPEC_KEYS)
    if unknown:
        errors.append(f"{skill_md}:1: non-spec frontmatter key(s) hurt portability: {', '.join(unknown)}")

    name = fm.get("name", "")
    if not name:
        errors.append(f"{skill_md}:1: missing required 'name'")
    else:
        if len(name) > 64:
            errors.append(f"{skill_md}:1: 'name' exceeds 64 chars ({len(name)})")
        if not NAME_RE.fullmatch(name):
            errors.append(
                f"{skill_md}:1: 'name' must be lowercase alphanumeric + single hyphens, got {name!r}"
            )
        if name != skill_dir.name:
            errors.append(
                f"{skill_md}:1: 'name' ({name!r}) must match directory name ({skill_dir.name!r})"
            )

    desc = fm.get("description", "")
    if not desc:
        errors.append(f"{skill_md}:1: missing required 'description'")
    elif len(desc) > 1024:
        errors.append(f"{skill_md}:1: 'description' exceeds 1024 chars ({len(desc)})")

    compat = fm.get("compatibility", "")
    if compat and len(compat) > 500:
        errors.append(f"{skill_md}:1: 'compatibility' exceeds 500 chars ({len(compat)})")

    body_lines = lines[fm_end + 1 :]
    body_text = "\n".join(body_lines)
    if len(body_lines) >= 500:
        errors.append(f"{skill_md}:{fm_end + 2}: body has {len(body_lines)} lines (spec budget < 500)")
    if len(body_text) > 20_000:
        errors.append(
            f"{skill_md}:{fm_end + 2}: body has {len(body_text)} chars (~>5k tokens; move detail to references/)"
        )

    seen_refs: set[str] = set()
    in_sources = False
    for lineno, line in enumerate(body_lines, start=fm_end + 2):
        if line.startswith("## "):
            heading = line[3:].strip().lower()
            in_sources = heading in {"sources", "zdroje", "attribution", "credits"}
        if in_sources:
            continue
        for raw_ref in REF_RE.findall(line):
            cleaned = raw_ref.rstrip(".,;:)`'\"")
            if not cleaned or cleaned.endswith("/"):
                continue
            if cleaned in seen_refs:
                continue
            seen_refs.add(cleaned)
            parts = Path(cleaned).parts
            if len(parts) > 2:
                errors.append(
                    f"{skill_md}:{lineno}: reference '{cleaned}' is nested >1 level deep"
                )
            target = skill_dir / cleaned
            if not target.is_file():
                errors.append(f"{skill_md}:{lineno}: referenced file '{cleaned}' does not exist")

    return errors


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("skills")
    if not root.is_dir():
        print(f"check_spec: directory not found: {root}", file=sys.stderr)
        return 2

    skill_dirs = sorted(p for p in root.iterdir() if p.is_dir() and not p.name.startswith("."))
    if not skill_dirs:
        print(f"check_spec: no skill directories under {root}", file=sys.stderr)
        return 2

    all_errors: list[str] = []
    for sd in skill_dirs:
        errs = check_skill(sd)
        all_errors.extend(errs)
        if not errs:
            text = (sd / "SKILL.md").read_text(encoding="utf-8")
            fm, fm_end, lines = parse_frontmatter(text)
            body_lines = len(lines) - (fm_end + 1)
            desc_len = len((fm or {}).get("description", ""))
            print(f"OK  {sd.name}: description={desc_len}/1024 chars, body={body_lines}/500 lines")

    for err in all_errors:
        print(f"ERR {err}")

    if all_errors:
        print(f"\n{len(all_errors)} spec finding(s) across {len(skill_dirs)} skill(s).")
        return 1

    print(f"\nAll {len(skill_dirs)} skill(s) conform to agentskills.io specification.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

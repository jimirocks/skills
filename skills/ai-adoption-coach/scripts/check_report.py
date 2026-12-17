#!/usr/bin/env python3
"""Validate an ai-adoption-coach report. Reports findings only; never rewrites.

Usage:
    python3 check_report.py ai-adoption-report.md
    python3 check_report.py --no-fail report.md
    cat report.md | python3 check_report.py -

Exit codes: 0 clean, 1 findings, 2 input error.

Structural keys (headings, table labels, bold keys, frontmatter) are English;
prose values may be in any language. "no evidence" / "bez důkazu" are valid values.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

# dimension -> (frontmatter key, max level, Numbers row prefix, Evidence key)
DIMENSIONS = [
    ("self", "self", 8, "You", "You"),
    ("furthest", "furthest", 8, "Furthest teammate", "Furthest"),
    ("beginner", "beginner", 8, "Starting out", "Starting out"),
    ("system", "system", 4, "System", "System"),
    ("activity", "activity", 5, "Activity", "Activity"),
]
TEAM_ONLY = {"furthest", "beginner", "activity"}
MODES = {"team", "solo", "plan-only"}
NO_EVIDENCE = {"no evidence", "bez důkazu"}
PLAN_KEYS = ["Shift", "First step (14 days)", "Milestone (3 months)"]


def parse_frontmatter(lines):
    """Return (dict, end_line_index) or (None, 0) when missing."""
    if not lines or lines[0].strip() != "---":
        return None, 0
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            data = {}
            for line in lines[1:i]:
                m = re.match(r"^([a-z-]+):\s*(.*?)\s*(?:#.*)?$", line)
                if m:
                    data[m.group(1)] = m.group(2).strip()
            return data, i
    return None, 0


def as_int(value):
    if value is None or value in ("null", "~", ""):
        return None
    try:
        return int(value)
    except ValueError:
        return "invalid"


def section_ranges(lines):
    """Map '## Heading' -> (start, end) line indexes (0-based, end exclusive)."""
    heads = [(i, ln[3:].strip()) for i, ln in enumerate(lines) if ln.startswith("## ")]
    out = {}
    for j, (i, name) in enumerate(heads):
        end = heads[j + 1][0] if j + 1 < len(heads) else len(lines)
        out[name] = (i, end)
    return out


def is_placeholder(text):
    return bool(re.search(r"<[^>]*>", text))


def check(path, text):
    findings = []

    def add(line, rule, message):
        findings.append({"path": path, "line": line + 1, "rule": rule, "message": message})

    lines = text.splitlines()
    fm, fm_end = parse_frontmatter(lines)
    if fm is None:
        add(0, "frontmatter", "missing YAML frontmatter (--- block with mode/self/… keys)")
        return findings

    mode = fm.get("mode")
    if mode not in MODES:
        add(0, "mode", f"mode must be one of {sorted(MODES)}, got {mode!r}")
        mode = "team"  # continue with strictest checks

    plan_raw = fm.get("plan", "false")
    if plan_raw not in ("true", "false"):
        add(0, "plan-flag", f"plan must be true/false, got {plan_raw!r}")
    plan = plan_raw == "true"

    # --- frontmatter numbers -------------------------------------------------
    values = {}
    for key, fm_key, max_level, _, _ in DIMENSIONS:
        raw = fm.get(fm_key)
        if raw is None:
            add(0, "frontmatter", f"missing key '{fm_key}' (use null when not assessed)")
            values[key] = None
            continue
        num = as_int(raw)
        values[key] = num
        if num == "invalid":
            add(0, "range", f"{fm_key}: not an integer or null: {raw!r}")
        elif num is not None and not 1 <= num <= max_level:
            add(0, "range", f"{fm_key}: {num} outside 1–{max_level}")
        if mode == "solo" and key in TEAM_ONLY and num is not None:
            add(0, "solo", f"{fm_key}: must be null in solo mode")
        if mode == "plan-only" and num is not None:
            add(0, "plan-only", f"{fm_key}: must be null in plan-only mode")
        if mode == "team" and num is None:
            add(0, "missing-number", f"{fm_key}: required in team mode")
    if mode == "solo" and values.get("self") is None:
        add(0, "missing-number", "self: required in solo mode")
    if mode == "plan-only" and not plan:
        add(0, "plan-only", "plan-only mode requires plan: true")

    sections = section_ranges(lines)

    def body(name):
        if name not in sections:
            return None
        start, end = sections[name]
        return lines[start + 1:end]

    # --- Numbers table -------------------------------------------------------
    if mode != "plan-only":
        nums = body("Numbers")
        if nums is None:
            add(fm_end, "numbers-section", "missing '## Numbers' section")
        else:
            rows = {}
            for offset, ln in enumerate(nums):
                if not ln.strip().startswith("|"):
                    continue
                cells = [c.strip() for c in ln.strip().strip("|").split("|")]
                if len(cells) < 3 or cells[0] == "Question" or set(cells[0]) <= {"-", " "}:
                    continue
                rows[cells[0]] = (cells, sections["Numbers"][0] + 1 + offset)
            for key, fm_key, max_level, row_prefix, _ in DIMENSIONS:
                if mode == "solo" and key in TEAM_ONLY:
                    continue
                match = next((label for label in rows if label.startswith(row_prefix)), None)
                if match is None:
                    add(sections["Numbers"][0], "numbers-row", f"missing row '{row_prefix}'")
                    continue
                cells, line = rows[match]
                m = re.fullmatch(r"(\d+)\s*/\s*(\d+)", cells[1])
                if not m:
                    add(line, "numbers-level", f"{row_prefix}: level must look like 'X/{max_level}', got {cells[1]!r}")
                else:
                    got, scale = int(m.group(1)), int(m.group(2))
                    if scale != max_level:
                        add(line, "numbers-level", f"{row_prefix}: scale must be /{max_level}, got /{scale}")
                    if isinstance(values.get(key), int) and got != values[key]:
                        add(line, "numbers-mismatch", f"{row_prefix}: table {got} != frontmatter {values[key]}")
                if not cells[2] or is_placeholder(cells[2]):
                    add(line, "numbers-rationale", f"{row_prefix}: missing one-sentence rationale")

    # --- Evidence bullets ----------------------------------------------------
    if mode != "plan-only":
        ev = body("Evidence")
        if ev is None:
            add(fm_end, "evidence-section", "missing '## Evidence' section")
        else:
            bullets = {}
            for offset, ln in enumerate(ev):
                m = re.match(r"^-\s+\*\*([^*]+):\*\*\s*(.*)$", ln.strip())
                if m:
                    bullets[m.group(1)] = (m.group(2), sections["Evidence"][0] + 1 + offset)
            for key, _, _, _, ev_key in DIMENSIONS:
                if mode == "solo" and key in TEAM_ONLY:
                    continue
                if ev_key not in bullets:
                    add(sections["Evidence"][0], "evidence-bullet", f"missing bullet '**{ev_key}:**'")
                    continue
                value, line = bullets[ev_key]
                if not value or is_placeholder(value):
                    add(line, "evidence-empty", f"{ev_key}: empty evidence; write a concrete example or 'no evidence'")

    # --- Notes ---------------------------------------------------------------
    if mode != "plan-only":
        notes = body("Notes")
        if notes is None:
            add(fm_end, "notes-section", "missing '## Notes' section")
        elif not any(re.match(r"^-\s+\*\*Role:\*\*\s*\S", ln.strip()) for ln in notes):
            add(sections["Notes"][0], "notes-role", "missing non-empty '**Role:**' bullet")

    # --- Mindmap -------------------------------------------------------------
    if mode != "plan-only":
        mm = body("Mindmap")
        if mm is None:
            add(fm_end, "mindmap-section", "missing '## Mindmap' section")
        else:
            start = sections["Mindmap"][0]
            block, in_fence = [], False
            for offset, ln in enumerate(mm):
                if ln.strip().startswith("```"):
                    if in_fence:
                        break
                    in_fence = True
                    continue
                if in_fence:
                    block.append((start + 1 + offset, ln))
            if not any(ln.strip() == "mindmap" for _, ln in block):
                add(start, "mindmap-syntax", "no fenced mermaid block with a 'mindmap' line")
            nodes = [(i, ln) for i, ln in block if ln.strip() and ln.strip() != "mindmap"]
            if len(nodes) <= 1:
                add(start, "mindmap-empty", "mindmap has no branches beyond the root")
            for i, ln in nodes:
                stripped = ln.strip()
                if stripped.startswith("root"):
                    continue
                if re.search(r"[()\"'\[\]{}]", stripped):
                    add(i, "mindmap-node", f"parentheses/quotes/brackets in node: {stripped!r}")

    # --- Plan ----------------------------------------------------------------
    plan_body = body("Plan")
    if plan:
        if plan_body is None:
            add(fm_end, "plan-section", "plan: true but '## Plan' section missing")
        else:
            bullets = {}
            for offset, ln in enumerate(plan_body):
                m = re.match(r"^-\s+\*\*([^*]+):\*\*\s*(.*)$", ln.strip())
                if m:
                    bullets[m.group(1)] = (m.group(2), sections["Plan"][0] + 1 + offset)
            for key in PLAN_KEYS:
                if key not in bullets:
                    add(sections["Plan"][0], "plan-bullet", f"missing bullet '**{key}:**'")
                    continue
                value, line = bullets[key]
                if not value or is_placeholder(value):
                    add(line, "plan-empty", f"{key}: empty value")
            first = bullets.get("First step (14 days)", ("", 0))[0]
            if first and not is_placeholder(first):
                en = re.search(r"\bwhen\b.+\bI(?:['’]ll|\s+will)\b", first, re.IGNORECASE)
                cs = re.search(r"\bkdyž\b.+\budělám\b", first, re.IGNORECASE)
                if not (en or cs):
                    add(bullets["First step (14 days)"][1], "first-step-shape",
                        "first step should keep the 'When X, I'll Y' shape (Czech: 'Když X, udělám Y')")
    elif plan_body is not None:
        filled = [ln for ln in plan_body if re.match(r"^-\s+\*\*", ln.strip())
                  and not is_placeholder(ln) and ln.split(":**", 1)[-1].strip()]
        if filled:
            add(sections["Plan"][0], "plan-flag", "Plan section filled but frontmatter says plan: false")

    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+", help="report files, or - for stdin")
    parser.add_argument("--no-fail", action="store_true", help="exit 0 even with findings")
    args = parser.parse_args()

    sources = []
    for raw in args.paths:
        if raw == "-":
            sources.append(("<stdin>", sys.stdin.read()))
            continue
        p = Path(raw)
        try:
            sources.append((str(p), p.read_text(encoding="utf-8")))
        except OSError as error:
            print(f"check_report: {error}", file=sys.stderr)
            return 2

    findings = []
    for path, text in sources:
        findings += check(path, text)
    findings.sort(key=lambda f: (f["path"], f["line"], f["rule"]))

    for f in findings:
        print(f"{f['path']}:{f['line']}: {f['rule']}: {f['message']}")

    if findings:
        print(f"\n{len(findings)} finding(s) in {len(sources)} file(s).")
        return 0 if args.no_fail else 1

    print(f"OK: {len(sources)} report(s) valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

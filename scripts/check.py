#!/usr/bin/env python3
"""Integrity checks for the Maraheel skill. Run: python3 scripts/check.py"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "maraheel"
errors: list[str] = []


def err(msg: str) -> None:
    errors.append(msg)


# 1. Frontmatter (Claude Skill rules)
text = (SKILL / "SKILL.md").read_text("utf-8")
m = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
if not m:
    err("SKILL.md: missing YAML frontmatter")
else:
    fm = m.group(1)
    name = re.search(r"^name:\s*(.+)$", fm, re.M)
    desc = re.search(r"^description:\s*(.+)$", fm, re.M)
    if not name or not re.fullmatch(r"[a-z0-9-]{1,64}", name.group(1).strip()):
        err("SKILL.md: name must be 1-64 chars of a-z, 0-9, '-'")
    if not desc:
        err("SKILL.md: description missing")
    else:
        d = desc.group(1).strip()
        if len(d) > 1024:
            err(f"SKILL.md: description is {len(d)} chars (max 1024)")
        if "<" in d or ">" in d:
            err("SKILL.md: description must not contain < or >")

# 2. Every referenced file exists
md_files = list(SKILL.rglob("*.md"))
for f in md_files:
    for ref in re.findall(r"`((?:references|templates)/[\w./<>-]+\.md)`", f.read_text("utf-8")):
        if "<" in ref:
            continue  # pattern like playbooks/<from>-<to>.md
        if not (SKILL / ref).exists():
            err(f"{f.relative_to(ROOT)}: references missing file {ref}")
for i in range(5):
    if not (SKILL / f"references/playbooks/{i}-{i+1}.md").exists():
        err(f"missing playbook references/playbooks/{i}-{i+1}.md")

# 3. Rubric completeness: D1-D8 with levels 0-5
rubric = (SKILL / "references/rubric.md").read_text("utf-8")
sections = re.split(r"^### (D\d) ", rubric, flags=re.M)
found = {sections[i]: sections[i + 1] for i in range(1, len(sections) - 1, 2)}
for d in [f"D{i}" for i in range(1, 9)]:
    if d not in found:
        err(f"rubric: section {d} missing")
        continue
    levels = re.findall(r"^\| ([0-5]) \|", found[d], re.M)
    if levels != [str(i) for i in range(6)]:
        err(f"rubric: {d} levels are {levels}, expected 0-5")

# 4. Playbooks have the required parts
for p in sorted((SKILL / "references/playbooks").glob("*.md")) if (SKILL / "references/playbooks").exists() else []:
    t = p.read_text("utf-8").lower()
    for part in ["prerequisites", "steps", "quick wins", "mistakes", "exit criteria"]:
        if part not in t:
            err(f"{p.relative_to(ROOT)}: missing section '{part}'")

# 5. Personas have expected scores
for p in sorted((ROOT / "tests/personas").glob("*.md")) if (ROOT / "tests/personas").exists() else []:
    if not re.search(r"^expected_scores:", p.read_text("utf-8"), re.M):
        err(f"{p.relative_to(ROOT)}: missing expected_scores")

# 6. Build outputs fresh
if subprocess.run([sys.executable, str(ROOT / "scripts/build.py"), "--check"]).returncode:
    err("build outputs are stale")

# 7. Unit tests
if subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", str(ROOT / "tests"), "-q"],
                  cwd=ROOT).returncode:
    err("unit tests failed")

if errors:
    print("\nFAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("\nAll checks passed.")

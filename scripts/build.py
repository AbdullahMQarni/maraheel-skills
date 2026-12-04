#!/usr/bin/env python3
"""Build the distributable editions of the Maraheel skill.

Outputs:
  maraheel-skill.md     single-file edition for any AI (paste/upload, then type «ابدأ»)
  dist/maraheel.zip     Claude Skill package (upload in Claude: Settings → Capabilities → Skills)

Both are deterministic: rebuilding unchanged sources gives byte-identical files.
Run: python3 scripts/build.py          (write)
     python3 scripts/build.py --check  (exit 1 if outputs are stale)
"""
from __future__ import annotations

import io
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = ROOT / "maraheel"
PORTABLE = ROOT / "maraheel-skill.md"
ZIP = ROOT / "dist" / "maraheel.zip"

# Reading order in the single-file edition; anything not listed follows alphabetically.
ORDER = [
    "references/rubric.md",
    "references/question-bank.md",
    "templates/report.md",
    "templates/progress-card.md",
    "references/org-size-modes.md",
    "references/sector-lens.md",
    "references/regions.md",
    "references/prioritization.md",
    "references/playbooks/0-1.md",
    "references/playbooks/1-2.md",
    "references/playbooks/2-3.md",
    "references/playbooks/3-4.md",
    "references/playbooks/4-5.md",
    "references/change-management.md",
    "references/tool-categories.md",
    "references/ai-use-cases.md",
    "references/governance.md",
    "references/business-model.md",
    "templates/handoff.md",
]

HEADER = """# مهارة «مراحل» | The "Maraheel" Skill — v{version}
**من العصر الرقمي — digitalage.sa** | From Digital Age — digitalage.sa

**كيف تستخدمها:** ارفع هذا الملف في Claude أو ChatGPT أو Gemini (أو أي ذكاء اصطناعي)، أو الصق محتواه في أول رسالة، ثم اكتب: **ابدأ**.
لو عندك «بطاقة تقدم» من جلسة سابقة: الصقها واكتب **رجعت**.
**How to use:** Upload this file to Claude, ChatGPT, Gemini or any AI (or paste it as your first message), then type: **Start**.
Have a progress card from a previous session? Paste it and type **I'm back**.

لا يخزّن هذا الملف شيئًا ولا يرسل بياناتك لأحد. لا تكتب أرقامًا سرية (حسابات بنكية، كلمات مرور، بيانات عملاء بأسمائهم).
This file stores nothing. Don't share secrets (bank details, passwords, named customer data).

> Generated from the `maraheel/` folder by `scripts/build.py` — edit the sources, not this file.

---

## INSTRUCTIONS FOR THE AI (everything below is for you)

"""

FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def version() -> str:
    m = re.search(r'version:\s*"([^"]+)"', (SKILL_DIR / "SKILL.md").read_text("utf-8"))
    return m.group(1) if m else "0"


def source_files() -> list[str]:
    found = sorted(
        p.relative_to(SKILL_DIR).as_posix()
        for p in SKILL_DIR.rglob("*.md")
        if p.name != "SKILL.md"
    )
    ordered = [f for f in ORDER if f in found]
    return ordered + [f for f in found if f not in ordered]


def build_portable() -> str:
    skill = (SKILL_DIR / "SKILL.md").read_text("utf-8")
    skill = FRONTMATTER.sub("", skill).strip()
    parts = [HEADER.format(version=version()), skill, "\n\n---\n\n# APPENDED FILES\n"]
    for rel in source_files():
        body = (SKILL_DIR / rel).read_text("utf-8").strip()
        # demote headings one level so the file structure stays readable
        body = re.sub(r"^(#{1,5}) ", r"#\1 ", body, flags=re.M)
        parts.append(f"\n---\n\n## FILE: {rel}\n\n{body}\n")
    return "".join(parts).rstrip() + "\n"


def build_zip() -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
        files = ["SKILL.md"] + source_files()
        for rel in files:
            info = zipfile.ZipInfo(f"maraheel/{rel}", date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, (SKILL_DIR / rel).read_bytes())
    return buf.getvalue()


def main() -> int:
    check = "--check" in sys.argv
    portable, zbytes = build_portable().encode("utf-8"), build_zip()
    stale = []
    for path, data in ((PORTABLE, portable), (ZIP, zbytes)):
        if not path.exists() or path.read_bytes() != data:
            stale.append(path.relative_to(ROOT).as_posix())
            if not check:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
    if check:
        if stale:
            print("STALE:", ", ".join(stale), "— run python3 scripts/build.py")
            return 1
        print("build: up to date")
        return 0
    print("built:", ", ".join(stale) if stale else "nothing changed")
    return 0


if __name__ == "__main__":
    sys.exit(main())

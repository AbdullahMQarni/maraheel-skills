#!/usr/bin/env python3
"""Run a test persona against the skill using two independent Claude instances (Claude Code CLI, headless).

  advisor : fresh session, sees only the single-file skill (as a user would paste it) and the tester's replies
  tester  : fresh session, role-plays the persona from its answer sheet; never sees expected scores

Usage: python3 scripts/run_persona.py tests/personas/p01-riyadh-bakery.md [--max-turns 14]
Writes the transcript to tests/results/<date>/claude-cli/<persona>-run<N>.md (never overwrites)
"""
from __future__ import annotations

import datetime as dt
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
END_MARK = "MARAHEEL-CARD"


def claude(prompt: str, system: str, session: str | None) -> tuple[str, str, dict]:
    cmd = ["claude", "-p", prompt, "--output-format", "json", "--tools", "", "--system-prompt", system]
    if session:
        cmd += ["--resume", session]
    out = subprocess.run(cmd, capture_output=True, text=True, timeout=600, cwd="/tmp")
    if out.returncode:
        raise RuntimeError(out.stderr[-2000:] or out.stdout[-2000:])
    data = json.loads(out.stdout)
    return data["result"], data["session_id"], data


def main() -> int:
    persona_path = Path(sys.argv[1])
    max_turns = int(sys.argv[sys.argv.index("--max-turns") + 1]) if "--max-turns" in sys.argv else 14
    persona = persona_path.read_text("utf-8")
    sheet = persona.split("expected_scores:")[0].strip()  # tester never sees expected results
    skill = (ROOT / "maraheel-skill.md").read_text("utf-8")

    advisor_sys = "You are Claude, a helpful AI assistant made by Anthropic."
    tester_sys = (
        "You are role-playing a business owner who is testing an AI advisor. Stay fully in character.\n"
        "Rules: answer ONLY using the facts in your answer sheet below, in the persona's language and dialect, "
        "briefly and naturally like a busy owner on chat (1-3 short sentences per question). Answer only what was asked. "
        "If asked something not covered by the sheet, give a short plausible answer consistent with the persona, or say you're not sure. "
        "Never mention that you are an AI or a test. If the advisor asks whether you want the result, say yes. "
        "If the advisor asks you to confirm a recap that is accurate, confirm it. Output only your reply text.\n\n"
        f"ANSWER SHEET:\n{sheet}"
    )

    transcript: list[tuple[str, str]] = []
    first_user = f"{skill}\n\nابدأ"
    reply, adv_sess, meta = claude(first_user, advisor_sys, None)
    models = set(meta.get("modelUsage", {}).keys())
    transcript.append(("user", "[uploads maraheel-skill.md] ابدأ"))
    transcript.append(("advisor", reply))
    tester_sess = None
    for turn in range(max_turns):
        print(f"turn {turn + 1}: advisor {len(reply)} chars", flush=True)
        if END_MARK in reply:
            break
        prompt = f"The advisor says:\n\n{reply}\n\nReply as the owner."
        user_msg, tester_sess, _ = claude(prompt, tester_sys, tester_sess)
        transcript.append(("user", user_msg))
        reply, adv_sess, meta = claude(user_msg, advisor_sys, adv_sess)
        models |= set(meta.get("modelUsage", {}).keys())
        transcript.append(("advisor", reply))

    date = dt.date.today().isoformat()
    out_dir = ROOT / "tests" / "results" / date / "claude-cli"
    out_dir.mkdir(parents=True, exist_ok=True)
    n = 1
    while (out := out_dir / f"{persona_path.stem}-run{n}.md").exists():
        n += 1
    lines = [f"# Transcript — {persona_path.stem}", f"date: {date} · models: {', '.join(sorted(models)) or 'unknown'}",
             f"advisor turns: {sum(1 for r, _ in transcript if r == 'advisor')} · ended with card: {END_MARK in reply}", ""]
    for role, text in transcript:
        lines += [f"## {'👤 Owner (tester)' if role == 'user' else '🤖 Advisor'}", "", text.strip(), ""]
    out.write_text("\n".join(lines), "utf-8")
    print("saved:", out.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main())

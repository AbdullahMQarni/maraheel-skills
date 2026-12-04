#!/usr/bin/env python3
"""Reference implementation of the Maraheel stage rule (maraheel/references/rubric.md).

Usage:
  python3 scripts/score.py D1=1 D2=1 D3=2 D4=1 D5=2 D6=2 D7=1 D8=1
Use '?' for unknown dimensions. Import `assess()` from tests.
"""
from __future__ import annotations

import math
import sys

DIMS = ["D1", "D2", "D3", "D4", "D5", "D6", "D7", "D8"]
CORE = ["D2", "D4", "D5", "D6"]


def _base(s: dict) -> int:
    core = sorted(min(3, s[d]) for d in CORE)
    median = (core[1] + core[2]) / 2
    base = math.floor(median)
    cap = min(min(3, s["D2"]), min(3, s["D4"])) + 1
    return min(base, cap)


def _stage(s: dict) -> int:
    base = _base(s)
    stage4 = base == 3 and s["D8"] >= 4 and s["D4"] >= 4 and s["D7"] >= 3
    if stage4 and s["D8"] == 5 and s["D7"] >= 4 and s["D5"] >= 4:
        return 5
    if stage4:
        return 4
    return base


def _flags(s: dict, stage: int) -> list[str]:
    f = []
    if s["D8"] is not None and s["D8"] >= 2 and s["D8"] > stage:
        f.append("ai-ahead-of-foundations")
    if s["D8"] == 1:
        f.append("shadow-ai")
    if (s["D1"] is not None and s["D1"] <= 1) or (s["D3"] is not None and s["D3"] <= 1):
        f.append("readiness-risk")
    if s["D7"] is not None and s["D7"] <= 1:
        f.append("security-gap")
    if s["D5"] is not None and s["D2"] is not None and s["D5"] - s["D2"] >= 2:
        f.append("tools-ahead-of-process")
    return f


def assess(scores: dict) -> dict:
    """scores: {'D1': int|None, ...}; None means unknown ('?')."""
    for d in DIMS:
        v = scores.get(d)
        if v is not None and not (isinstance(v, int) and 0 <= v <= 5):
            raise ValueError(f"{d} must be 0-5 or None, got {v!r}")
    unknown = [d for d in DIMS if scores.get(d) is None]
    s = {d: scores.get(d) for d in DIMS}

    # Unknown handling: for the stage, try unknowns at 0 and at 3 (rubric), clamp extras.
    def filled(v):
        return {d: (v if s[d] is None else s[d]) for d in DIMS}

    lo_s, hi_s = filled(0), filled(3)
    stage_lo, stage_hi = _stage(lo_s), _stage(hi_s)
    known_core = [s[d] for d in CORE if s[d] is not None]
    spread = (min(known_core), max(known_core)) if known_core else (None, None)
    base_known = _base(lo_s)
    flags = _flags(s, stage_lo)
    if spread[0] is not None and spread[1] - spread[0] >= 2:
        flags.append("uneven")
    return {
        "stage": stage_lo if stage_lo == stage_hi else (stage_lo, stage_hi),
        "base": base_known,
        "spread": spread,
        "flags": flags,
        "unknown": unknown,
    }


def main(argv: list[str]) -> int:
    scores = {}
    for arg in argv:
        k, _, v = arg.partition("=")
        scores[k.upper()] = None if v == "?" else int(v)
    r = assess(scores)
    print(r)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

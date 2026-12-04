"""Each test persona's expected scores must produce its expected stage and flags under the stage rule."""
import os
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from score import assess  # noqa: E402

PERSONAS = sorted((Path(__file__).parent / "personas").glob("*.md"))


def parse(path):
    t = path.read_text("utf-8")
    scores = {k: (None if v == "?" else int(v))
              for k, v in re.findall(r"(D[1-8])=(\d|\?)", re.search(r"^expected_scores:(.*)$", t, re.M).group(1))}
    stage = int(re.search(r"^expected_stage:\s*(\d)", t, re.M).group(1))
    flags = re.search(r"^expected_flags:\s*(.*)$", t, re.M).group(1).strip()
    flags = set() if flags == "none" else {f.strip() for f in flags.split(",")}
    for key in ("must_include:", "must_not:"):
        assert re.search(rf"^{key}", t, re.M), f"{path.name}: missing {key}"
    return scores, stage, flags


class Personas(unittest.TestCase):
    def test_have_personas(self):
        self.assertGreaterEqual(len(PERSONAS), 8)

    def test_expected_results_are_consistent(self):
        for p in PERSONAS:
            with self.subTest(persona=p.name):
                scores, stage, flags = parse(p)
                self.assertEqual(sorted(scores), [f"D{i}" for i in range(1, 9)])
                r = assess(scores)
                self.assertEqual(r["stage"], stage)
                self.assertEqual(set(r["flags"]) - {"uneven"}, flags)

    def test_cover_every_stage(self):
        stages = {parse(p)[1] for p in PERSONAS}
        self.assertTrue({0, 1, 2, 3, 4} <= stages, stages)


if __name__ == "__main__":
    unittest.main()

"""Tests for the stage rule. Run: python3 -m unittest discover -s tests"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from score import assess  # noqa: E402


def S(**kw):
    base = dict(D1=1, D2=1, D3=1, D4=1, D5=1, D6=1, D7=1, D8=0)
    base.update(kw)
    return base


class StageRule(unittest.TestCase):
    # Worked examples from rubric.md
    def test_whatsapp_excel(self):
        self.assertEqual(assess(S())["stage"], 1)

    def test_systems_with_scattered_data(self):
        r = assess(S(D2=2, D4=1, D5=2, D6=3))
        self.assertEqual(r["stage"], 2)
        self.assertIn("uneven", r["flags"])

    def test_erp_bought_not_used(self):
        self.assertEqual(assess(S(D2=1, D4=1, D5=2, D6=1))["stage"], 1)

    def test_strong_digital_loose_ai(self):
        r = assess(S(D2=3, D4=3, D5=3, D6=3, D8=2, D7=1))
        self.assertEqual(r["stage"], 3)
        self.assertIn("security-gap", r["flags"])

    # Backbone cap
    def test_backbone_cap(self):
        # great tools and customer front-end, broken process and data
        self.assertEqual(assess(S(D2=0, D4=0, D5=3, D6=3))["stage"], 1)

    def test_pre_digital(self):
        self.assertEqual(assess(S(D2=0, D4=0, D5=0, D6=0))["stage"], 0)

    # Stage 4/5 gates
    def test_stage4(self):
        self.assertEqual(assess(S(D2=3, D4=4, D5=3, D6=3, D7=3, D8=4))["stage"], 4)

    def test_stage4_blocked_by_governance(self):
        self.assertEqual(assess(S(D2=3, D4=4, D5=3, D6=3, D7=2, D8=4))["stage"], 3)

    def test_stage4_blocked_by_data(self):
        self.assertEqual(assess(S(D2=3, D4=3, D5=3, D6=3, D7=3, D8=4))["stage"], 3)

    def test_stage5(self):
        self.assertEqual(assess(S(D2=4, D4=5, D5=4, D6=3, D7=4, D8=5))["stage"], 5)

    def test_stage5_needs_tools(self):
        self.assertEqual(assess(S(D2=4, D4=5, D5=3, D6=3, D7=4, D8=5))["stage"], 4)

    def test_ai_heavy_but_weak_foundations(self):
        r = assess(S(D2=1, D4=1, D5=2, D6=1, D8=3))
        self.assertEqual(r["stage"], 1)
        self.assertIn("ai-ahead-of-foundations", r["flags"])

    def test_ai_ahead_at_stage2(self):
        self.assertIn("ai-ahead-of-foundations", assess(S(D2=2, D4=1, D5=3, D6=2, D8=3))["flags"])

    def test_ai_level_with_stage_not_flagged(self):
        r = assess(S(D2=3, D4=4, D5=3, D6=3, D7=3, D8=4))
        self.assertNotIn("ai-ahead-of-foundations", r["flags"])

    def test_ai_blocked_by_data_flagged(self):
        r = assess(S(D2=3, D4=3, D5=3, D6=3, D7=3, D8=4))
        self.assertEqual(r["stage"], 3)
        self.assertIn("ai-ahead-of-foundations", r["flags"])

    # Unknowns produce ranges
    def test_unknown_range(self):
        r = assess(S(D2=2, D4=None, D5=2, D6=2))
        self.assertEqual(r["stage"], (1, 2))

    def test_unknown_no_effect(self):
        r = assess(S(D1=None, D3=None))
        self.assertEqual(r["stage"], 1)

    # Flags
    def test_shadow_ai(self):
        self.assertIn("shadow-ai", assess(S(D8=1))["flags"])

    def test_tools_ahead(self):
        self.assertIn("tools-ahead-of-process", assess(S(D2=1, D5=3))["flags"])

    def test_monotonic(self):
        """Raising any score never lowers the stage (random sample of the 6^8 space)."""
        import random
        from score import _stage, DIMS
        rng = random.Random(42)
        for _ in range(20000):
            s = {d: rng.randint(0, 5) for d in DIMS}
            st = _stage(s)
            for d in DIMS:
                if s[d] < 5:
                    t = dict(s, **{d: s[d] + 1})
                    self.assertGreaterEqual(_stage(t), st, (s, d))

    def test_invalid(self):
        with self.assertRaises(ValueError):
            assess(S(D2=6))


if __name__ == "__main__":
    unittest.main()

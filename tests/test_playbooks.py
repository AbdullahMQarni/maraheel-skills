"""Each playbook's exit criteria must yield its target stage under the stage rule."""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from score import assess  # noqa: E402

# Minimal scores satisfying each playbook's "Exit criteria" section (other dims at their floor).
EXIT = {
    "0-1": (dict(D1=1, D2=1, D3=1, D4=1, D5=1, D6=1, D7=1, D8=0), 1),
    "1-2": (dict(D1=1, D2=2, D3=1, D4=2, D5=2, D6=2, D7=1, D8=0), 2),
    "2-3": (dict(D1=2, D2=3, D3=2, D4=3, D5=3, D6=3, D7=2, D8=0), 3),
    "3-4": (dict(D1=3, D2=3, D3=3, D4=4, D5=3, D6=3, D7=3, D8=4), 4),
    "4-5": (dict(D1=4, D2=3, D3=4, D4=4, D5=4, D6=3, D7=4, D8=5), 5),
}


class PlaybookExit(unittest.TestCase):
    def test_exit_criteria_reach_target(self):
        for name, (scores, target) in EXIT.items():
            with self.subTest(playbook=name):
                self.assertEqual(assess(scores)["stage"], target)

    def test_backbone_below_exit_falls_short(self):
        # both backbone dimensions (D2, D4) one level lower must fall short of the target
        for name, (scores, target) in EXIT.items():
            with self.subTest(playbook=name):
                s = dict(scores, D2=scores["D2"] - 1, D4=scores["D4"] - 1)
                self.assertLess(assess(s)["stage"], target)

    def test_reached_but_not_complete(self):
        # rubric: one backbone dimension one level behind still *reaches* stages 1-3, flagged uneven when spread >= 2
        for name in ("1-2", "2-3"):
            scores, target = EXIT[name]
            with self.subTest(playbook=name):
                self.assertEqual(assess(dict(scores, D4=scores["D4"] - 1))["stage"], target)


if __name__ == "__main__":
    unittest.main()

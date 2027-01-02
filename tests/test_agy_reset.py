"""Antigravity announces its quota reset as a duration: "Resets in 55h53m12s".
python3 -I tests/test_agy_reset.py"""
import json
import sys
import time
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from routines_core import usage_limit  # noqa: E402

MESSAGE = ("Individual quota reached. Please upgrade your subscription to increase your limits. "
           "Resets in 55h53m12s.")


class AgyReset(unittest.TestCase):
    def check(self, message, seconds):
        now = time.time()
        lim = usage_limit.detect(json.dumps({"status": "ERROR", "error": message}), 1, now)
        self.assertTrue(lim["known"])
        self.assertAlmostEqual(lim["resume_at"], now + seconds + usage_limit.MARGIN, delta=1)

    def test_exact_antigravity_message(self):
        self.check(MESSAGE, 55 * 3600 + 53 * 60 + 12)

    def test_durations(self):
        for when, seconds in (("45h27m36s", 45 * 3600 + 27 * 60 + 36), ("27m36s", 27 * 60 + 36), ("36s", 36),
                              ("3 hours", 3 * 3600), ("45 min", 45 * 60)):
            for word in ("Resets", "resets"):
                with self.subTest(f"{word} in {when}"):
                    self.check(f"Individual quota reached. {word} in {when}.", seconds)


if __name__ == "__main__":
    unittest.main()

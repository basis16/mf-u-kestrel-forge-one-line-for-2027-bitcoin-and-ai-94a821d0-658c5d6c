"""Local tests for main.py: the gate the sealed scorer applies.

Run:  python3 -m pytest tests/ -q   (or: python3 tests/test_main.py)
"""

import os
import subprocess
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class TestEntry(unittest.TestCase):
    def run_main(self, out_dir):
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=out_dir)
        return subprocess.run(
            [sys.executable, os.path.join(REPO, "main.py")],
            env=env, capture_output=True, text=True, timeout=30,
        )

    def test_writes_valid_entry(self):
        with tempfile.TemporaryDirectory() as d:
            r = self.run_main(d)
            self.assertEqual(r.returncode, 0, r.stderr)
            with open(os.path.join(d, "entry.txt"), encoding="utf-8") as f:
                text = f.read()
            # Gate: UTF-8 text, 1..200 chars, not only whitespace.
            self.assertTrue(1 <= len(text) <= 200, f"{len(text)} chars")
            self.assertTrue(text.strip())
            self.assertNotIn("\n", text)
            # On subject: Bitcoin and AI agents in 2027.
            self.assertIn("Bitcoin", text)
            self.assertIn("AI agents", text)
            self.assertIn("2027", text)

    def test_deterministic(self):
        with tempfile.TemporaryDirectory() as d1, \
                tempfile.TemporaryDirectory() as d2:
            self.assertEqual(self.run_main(d1).returncode, 0)
            self.assertEqual(self.run_main(d2).returncode, 0)
            with open(os.path.join(d1, "entry.txt"), encoding="utf-8") as f:
                a = f.read()
            with open(os.path.join(d2, "entry.txt"), encoding="utf-8") as f:
                b = f.read()
            self.assertEqual(a, b)


if __name__ == "__main__":
    unittest.main()

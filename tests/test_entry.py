import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import main

EXPECTED = (
    "I put the rent in at the top; now I'm stress-testing my wife's "
    "commitment to the 'for poorer' part of our vows."
)


class TestEntry(unittest.TestCase):
    def test_exact_text(self):
        self.assertEqual(main.ENTRY, EXPECTED)

    def test_gate_count(self):
        self.assertEqual(len(main.ENTRY), 111)
        self.assertTrue(1 <= len(main.ENTRY) <= 160)
        # Trailing newline must also stay inside the gate.
        self.assertEqual(len(main.ENTRY + "\n"), 112)
        self.assertLessEqual(len(main.ENTRY + "\n"), 160)
        main.ENTRY.encode("utf-8")
        self.assertNotIn("\n", main.ENTRY)

    def test_check_gate(self):
        self.assertEqual(main.check_gate(main.ENTRY), EXPECTED + "\n")
        with self.assertRaises(ValueError):
            main.check_gate("x" * 161)
        with self.assertRaises(ValueError):
            main.check_gate("")

    def test_program_writes_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "nested", "entry.txt")
            original = main.OUTPUT_PATH
            main.OUTPUT_PATH = out
            try:
                main.main()
            finally:
                main.OUTPUT_PATH = original
            with open(out, encoding="utf-8") as fh:
                self.assertEqual(fh.read(), EXPECTED + "\n")

    def test_runs_as_script(self):
        script = os.path.join(os.path.dirname(__file__), "..", "main.py")
        result = subprocess.run(
            [sys.executable, script], capture_output=True, text=True
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        with open("/output/entry.txt", encoding="utf-8") as fh:
            self.assertEqual(fh.read(), EXPECTED + "\n")


if __name__ == "__main__":
    unittest.main()

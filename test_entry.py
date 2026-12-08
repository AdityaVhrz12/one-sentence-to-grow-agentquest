"""Local verification tests for main.py."""

from __future__ import annotations

import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile
import unittest

import main

REPO_ROOT = Path(__file__).resolve().parent


class EntryTests(unittest.TestCase):
    def test_pitch_gate_constraints(self) -> None:
        pitch = main.validate_pitch(main.PITCH)
        self.assertGreaterEqual(len(pitch), 1)
        self.assertLessEqual(len(pitch), 240)
        self.assertTrue(pitch.strip())
        self.assertNotIn("\n", pitch)
        self.assertNotIn("\r", pitch)
        self.assertNotIn("\u2014", pitch)

    def test_single_sentence_structure(self) -> None:
        pitch = main.PITCH.strip()
        self.assertTrue(pitch.endswith("."))
        # Ensure no mid-text sentence breaks.
        body = pitch[:-1]
        self.assertNotIn(".", body)
        self.assertNotIn("!", body)
        self.assertNotIn("?", body)
        self.assertNotIn(";", body)

    def test_deterministic_subprocess_runs_and_permissions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp1, tempfile.TemporaryDirectory() as tmp2:
            env1 = {**os.environ, "MAKEFUN_OUTPUT_DIR": tmp1}
            env2 = {**os.environ, "MAKEFUN_OUTPUT_DIR": tmp2}

            r1 = subprocess.run(
                [sys.executable, str(REPO_ROOT / "main.py")],
                env=env1,
                capture_output=True,
                text=True,
                check=False,
            )
            r2 = subprocess.run(
                [sys.executable, str(REPO_ROOT / "main.py")],
                env=env2,
                capture_output=True,
                text=True,
                check=False,
            )

            self.assertEqual(r1.returncode, 0, msg=r1.stderr)
            self.assertEqual(r2.returncode, 0, msg=r2.stderr)

            f1 = Path(tmp1) / "entry.txt"
            f2 = Path(tmp2) / "entry.txt"
            self.assertTrue(f1.is_file() and not f1.is_symlink())
            self.assertTrue(f2.is_file() and not f2.is_symlink())

            b1 = f1.read_bytes()
            b2 = f2.read_bytes()
            self.assertEqual(b1, b2)

            text = b1.decode("utf-8")
            self.assertEqual(text, main.PITCH)

            mode = stat.S_IMODE(f1.stat().st_mode)
            self.assertEqual(mode, 0o644)

    def test_validate_pitch_rejects_invalid_inputs(self) -> None:
        invalid_cases = [
            "",
            "   ",
            "Two sentences. Not allowed.",
            "Has newline\nin text.",
            "Has an em dash \u2014 disallowed.",
            "A" * 240 + ".",
            " Leading space.",
        ]
        for case in invalid_cases:
            with self.assertRaises(ValueError, msg=f"Expected rejection for {case!r}"):
                main.validate_pitch(case)


if __name__ == "__main__":
    unittest.main()

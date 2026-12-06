from __future__ import annotations

import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CliTests(unittest.TestCase):
    def test_default_mode_is_offline_and_needs_no_api_key(self) -> None:
        env = dict(os.environ)
        env.pop("XAI_API_KEY", None)
        env["PYTHONPATH"] = str(ROOT / "src")
        result = subprocess.run(
            [sys.executable, "-m", "no3214_grok_eval"],
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["mode"], "offline-fixtures")
        self.assertEqual(report["total"], 7)
        self.assertEqual(report["failed"], 0)

    def test_live_mode_without_key_makes_no_request(self) -> None:
        env = dict(os.environ)
        env.pop("XAI_API_KEY", None)
        env["PYTHONPATH"] = str(ROOT / "src")
        result = subprocess.run(
            [sys.executable, "-m", "no3214_grok_eval", "--live", "--model", "grok-test"],
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("XAI_API_KEY is not set; no network request was made", result.stderr)


if __name__ == "__main__":
    unittest.main()
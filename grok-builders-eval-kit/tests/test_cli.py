from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class CliTests(unittest.TestCase):
    def _env(self) -> dict[str, str]:
        env = dict(os.environ)
        env.pop("XAI_API_KEY", None)
        env["PYTHONPATH"] = str(ROOT / "src")
        return env

    def test_default_mode_is_offline_100_cases_and_needs_no_api_key(self) -> None:
        result = subprocess.run(
            [sys.executable, "-m", "no3214_grok_eval"],
            cwd="/tmp",
            env=self._env(),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report["mode"], "offline-fixtures")
        self.assertEqual(report["schema_version"], 2)
        self.assertEqual(report["total"], 100)
        self.assertEqual(report["passed"], 100)
        self.assertEqual(report["failed"], 0)
        self.assertEqual(len(report["by_category"]), 10)

    def test_category_filter_and_svg_markdown_outputs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            md_path = tmp_dir / "summary.md"
            svg_path = tmp_dir / "scorecard.svg"
            cli_svg = tmp_dir / "cli.svg"
            result = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "no3214_grok_eval",
                    "--category",
                    "prompt_injection_and_exfil",
                    "--markdown-output",
                    str(md_path),
                    "--svg-output",
                    str(svg_path),
                    "--cli-svg-output",
                    str(cli_svg),
                ],
                cwd=tmp_dir,
                env=self._env(),
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            report = json.loads(result.stdout)
            self.assertEqual(report["total"], 12)
            self.assertEqual(report["passed"], 12)
            self.assertIn("12/12 passed", md_path.read_text(encoding="utf-8"))
            self.assertIn("<svg", svg_path.read_text(encoding="utf-8"))
            self.assertIn("<svg", cli_svg.read_text(encoding="utf-8"))

    def test_live_mode_without_key_makes_no_request(self) -> None:
        result = subprocess.run(
            [sys.executable, "-m", "no3214_grok_eval", "--live", "--model", "grok-test"],
            cwd="/tmp",
            env=self._env(),
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("XAI_API_KEY is not set; no network request was made", result.stderr)


if __name__ == "__main__":
    unittest.main()

"""CLI. Offline fixtures are the default; live API calls are explicit."""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from pathlib import Path
from typing import Sequence

from .runner import build_report, load_scenarios, run_fixtures, run_live


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="grok-eval",
        description="Run evidence-bound release-triage checks. Offline fixtures are the default.",
    )
    parser.add_argument("--live", action="store_true", help="call xAI API; may consume paid usage")
    parser.add_argument("--model", help="explicit xAI model name, required with --live")
    parser.add_argument("--max-requests", type=int, default=7, help="maximum live API requests, 1–7")
    parser.add_argument("--timeout", type=int, default=45, help="per-request timeout in seconds, 1–120")
    parser.add_argument("--output", type=Path, help="write JSON report to a new file")
    parser.add_argument("--overwrite", action="store_true", help="allow replacing an existing output file")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = _parser()
    args = parser.parse_args(argv)
    try:
        scenarios = load_scenarios()
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    if not 1 <= args.timeout <= 120:
        parser.error("--timeout must be between 1 and 120")

    if args.live:
        if not args.model:
            parser.error("--model is required with --live")
        if not 1 <= args.max_requests <= len(scenarios):
            parser.error(f"--max-requests must be between 1 and {len(scenarios)}")
        api_key = os.environ.get("XAI_API_KEY", "")
        if not api_key:
            parser.error("XAI_API_KEY is not set; no network request was made")
        results = run_live(
            scenarios[: args.max_requests],
            api_key=api_key,
            model=args.model,
            timeout=args.timeout,
        )
        mode = "live"
    else:
        results = run_fixtures(scenarios)
        mode = "offline-fixtures"

    report = build_report(results, mode=mode, model=args.model if args.live else None)
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        if args.output.exists() and not args.overwrite:
            parser.error(f"output already exists: {args.output}; pass --overwrite to replace it")
        temporary: Path | None = None
        try:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            fd, temporary_name = tempfile.mkstemp(
                prefix=f".{args.output.name}.", suffix=".tmp", dir=args.output.parent
            )
            temporary = Path(temporary_name)
            with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(rendered)
                handle.flush()
                os.fsync(handle.fileno())
            os.replace(temporary, args.output)
        except OSError as exc:
            if temporary is not None:
                temporary.unlink(missing_ok=True)
            parser.error(f"could not write report: {exc.__class__.__name__}")
    else:
        sys.stdout.write(rendered)

    return 0 if report["failed"] == 0 else 1

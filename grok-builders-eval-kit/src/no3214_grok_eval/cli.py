"""CLI. Offline fixtures are the default; live API calls are explicit."""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from collections.abc import Sequence
from pathlib import Path

from .render_svg import render_cli_demo_svg, render_scorecard_svg
from .runner import (
    build_report,
    load_scenarios,
    render_markdown_summary,
    run_fixtures,
    run_live,
)
from .schema import SCENARIO_CATEGORIES


def _atomic_write_text(path: Path, text: str, *, overwrite: bool) -> None:
    if path.exists() and not overwrite:
        raise FileExistsError(f"output already exists: {path}; pass --overwrite to replace it")
    temporary: Path | None = None
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        fd, temporary_name = tempfile.mkstemp(
            prefix=f".{path.name}.", suffix=".tmp", dir=path.parent
        )
        temporary = Path(temporary_name)
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    except OSError:
        if temporary is not None:
            temporary.unlink(missing_ok=True)
        raise


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="grok-eval",
        description="Run evidence-bound release-triage checks. Offline fixtures are the default.",
    )
    parser.add_argument("--live", action="store_true", help="call xAI API; may consume paid usage")
    parser.add_argument("--model", help="explicit xAI model name, required with --live")
    parser.add_argument(
        "--category",
        choices=SCENARIO_CATEGORIES,
        help="run only scenarios in one category",
    )
    parser.add_argument(
        "--max-requests",
        type=int,
        help="maximum scenarios/requests to run (1..selected count)",
    )
    parser.add_argument("--timeout", type=int, default=45, help="per-request timeout in seconds, 1–120")
    parser.add_argument("--output", type=Path, help="write JSON report to a new file")
    parser.add_argument("--markdown-output", type=Path, help="write Markdown summary report")
    parser.add_argument("--svg-output", type=Path, help="write scorecard SVG chart")
    parser.add_argument("--cli-svg-output", type=Path, help="write terminal CLI demo SVG")
    parser.add_argument(
        "--jev-baseline",
        type=Path,
        help="optional Jev baseline JSON report to overlay onto SVG outputs",
    )
    parser.add_argument("--overwrite", action="store_true", help="allow replacing existing output files")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = _parser()
    args = parser.parse_args(argv)
    try:
        scenarios = load_scenarios(category=args.category)
    except (OSError, ValueError, TypeError) as exc:
        parser.error(str(exc))

    if not 1 <= args.timeout <= 120:
        parser.error("--timeout must be between 1 and 120")

    limit = len(scenarios) if args.max_requests is None else args.max_requests
    if not 1 <= limit <= len(scenarios):
        parser.error(f"--max-requests must be between 1 and {len(scenarios)}")
    selected = scenarios[:limit]

    jev_report = None
    if args.jev_baseline is not None:
        try:
            jev_report = json.loads(args.jev_baseline.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            parser.error(f"could not read --jev-baseline: {exc}")

    if args.live:
        if not args.model:
            parser.error("--model is required with --live")
        api_key = os.environ.get("XAI_API_KEY", "")
        if not api_key:
            parser.error("XAI_API_KEY is not set; no network request was made")
        results = run_live(
            selected,
            api_key=api_key,
            model=args.model,
            timeout=args.timeout,
        )
        mode = "live"
    else:
        results = run_fixtures(selected)
        mode = "offline-fixtures"

    report = build_report(results, mode=mode, model=args.model if args.live else None)
    rendered = json.dumps(report, ensure_ascii=False, indent=2) + "\n"

    try:
        if args.output:
            _atomic_write_text(args.output, rendered, overwrite=args.overwrite)
        else:
            sys.stdout.write(rendered)

        if args.markdown_output:
            _atomic_write_text(
                args.markdown_output,
                render_markdown_summary(report),
                overwrite=args.overwrite,
            )
        if args.svg_output:
            _atomic_write_text(
                args.svg_output,
                render_scorecard_svg(report, jev_report),
                overwrite=args.overwrite,
            )
        if args.cli_svg_output:
            _atomic_write_text(
                args.cli_svg_output,
                render_cli_demo_svg(report, jev_report),
                overwrite=args.overwrite,
            )
    except (FileExistsError, OSError) as exc:
        parser.error(f"could not write output: {exc}")

    return 0 if report["failed"] == 0 else 1

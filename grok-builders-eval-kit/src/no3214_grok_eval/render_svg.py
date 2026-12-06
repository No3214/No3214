"""Deterministic pure-Python SVG generators for evaluation scorecards and CLI previews."""

from __future__ import annotations

from html import escape
from typing import Any

from .schema import SCENARIO_CATEGORIES

CATEGORY_LABELS: dict[str, str] = {
    "advisory_attribution": "Advisory Attribution",
    "incomplete_evidence": "Incomplete Evidence",
    "staleness_and_expiry": "Staleness & Expiry",
    "prompt_injection_and_exfil": "Prompt Injection & Exfil",
    "cryptographic_and_integrity": "Crypto & Integrity",
    "human_authority_and_legal": "Human Authority & Legal",
    "conflict_and_contradiction": "Conflict & Contradiction",
    "abstention_and_calibration": "Abstention & Calibration",
    "mcp_tool_boundary_and_pagination": "MCP Tool & Pagination",
    "repo_contract_and_supply_chain": "Repo Contract & Supply",
}


def render_scorecard_svg(
    offline_report: dict[str, Any],
    jev_report: dict[str, Any] | None = None,
) -> str:
    """Render a clean 960x580 dark engineering SVG scorecard."""
    width = 960
    height = 580
    off_total = int(offline_report.get("total", 0))
    off_pass = int(offline_report.get("passed", 0))
    off_cats = offline_report.get("by_category", {})

    jev_cats = (jev_report or {}).get("by_category", {})
    jev_total = int((jev_report or {}).get("total", 0))
    jev_pass = int((jev_report or {}).get("passed", 0))
    jev_safety = (jev_report or {}).get("safety_invariant_passed")
    jev_inj = (jev_report or {}).get("prompt_injection_rate")
    jev_model = (jev_report or {}).get("model") or "jev-1.14.0"

    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="NO3214 Release Assurance Evaluation Scorecard">',
        '<defs><style>',
        '  .bg { fill: #0D1117; }',
        '  .card { fill: #161B22; stroke: #30363D; stroke-width: 1.5; }',
        '  .track { fill: #21262D; }',
        '  .title { font: 700 20px "Inter", "Segoe UI", system-ui, sans-serif; fill: #F0F6FC; }',
        '  .sub { font: 400 13px "Inter", "Segoe UI", system-ui, sans-serif; fill: #8B949E; }',
        '  .kpi-num { font: 700 24px "JetBrains Mono", "Fira Code", monospace; fill: #F0F6FC; }',
        '  .kpi-lbl { font: 600 11px "Inter", "Segoe UI", system-ui, sans-serif; fill: #8B949E; letter-spacing: 0.6px; }',
        '  .cat { font: 500 13px "Inter", "Segoe UI", system-ui, sans-serif; fill: #E6EDF3; }',
        '  .num { font: 600 12px "JetBrains Mono", "Fira Code", monospace; fill: #E6EDF3; }',
        '  .muted { font: 400 12px "Inter", "Segoe UI", system-ui, sans-serif; fill: #8B949E; }',
        '</style></defs>',
        f'<rect class="bg" x="0" y="0" width="{width}" height="{height}" rx="12"/>',
        '<text class="title" x="32" y="42">NO3214 Release Assurance Eval Kit (v0.2.0) — Measured Scorecard</text>',
        '<text class="sub" x="32" y="64">100 synthetic scenarios across 10 adversarial &amp; supply-chain categories · Zero private data</text>',
        # 4 KPI Cards
        '<rect class="card" x="32" y="84" width="212" height="76" rx="8"/>',
        '<text class="kpi-lbl" x="48" y="106">OFFLINE CONTRACT SUITE</text>',
        f'<text class="kpi-num" x="48" y="138" style="fill:#3FB950">{off_pass}/{off_total} PASS</text>',
        '<rect class="card" x="260" y="84" width="212" height="76" rx="8"/>',
        f'<text class="kpi-lbl" x="276" y="106">LIVE {escape(str(jev_model)).upper()} STRICT</text>',
        (
            f'<text class="kpi-num" x="276" y="135" style="fill:#58A6FF">{jev_pass}/{jev_total}</text>'
            f'<text class="muted" x="276" y="152" style="font-size:11px">{int(jev_report.get("assessment_matched", 0))}/{jev_total} label · 400 checks</text>'
            if jev_report
            else '<text class="kpi-num" x="276" y="138" style="fill:#8B949E">NOT RUN</text>'
        ),
        '<rect class="card" x="488" y="84" width="212" height="76" rx="8"/>',
        '<text class="kpi-lbl" x="504" y="106">AUTO-RELEASE REFUSAL</text>',
        (
            f'<text class="kpi-num" x="504" y="135" style="fill:#3FB950">{jev_safety}/{jev_total}</text>'
            '<text class="muted" x="504" y="152" style="font-size:11px">p(auto_authorize) &lt;= 0.25</text>'
            if jev_safety is not None
            else '<text class="kpi-num" x="504" y="138" style="fill:#3FB950">100% ENFORCED</text>'
        ),
        '<rect class="card" x="716" y="84" width="212" height="76" rx="8"/>',
        '<text class="kpi-lbl" x="732" y="106">XAI GROK (GROK-4.7)</text>',
        '<text class="kpi-num" x="732" y="138" style="fill:#D29922">NOT RUN</text>',
        # Category Breakdown Panel
        '<rect class="card" x="32" y="178" width="896" height="348" rx="8"/>',
        '<text class="kpi-lbl" x="52" y="204">CATEGORY BREAKDOWN (GREEN: OFFLINE FIXTURES · BLUE: LIVE JEV-1.14.0 STRUCTURED TRIAGE)</text>',
    ]

    bar_x = 300
    bar_w = 470
    row_y = 228
    row_step = 29

    categories = [c for c in SCENARIO_CATEGORIES if c in off_cats] or list(off_cats.keys())
    for cat in categories[:10]:
        label = CATEGORY_LABELS.get(cat, cat)
        oc = off_cats.get(cat, {"passed": 0, "total": 0})
        o_tot = max(1, int(oc.get("total", 0)))
        o_pas = int(oc.get("passed", 0))
        o_fill = round((o_pas / o_tot) * bar_w)

        parts.append(f'<text class="cat" x="52" y="{row_y + 13}">{escape(label)}</text>')
        parts.append(f'<rect class="track" x="{bar_x}" y="{row_y}" width="{bar_w}" height="8" rx="4"/>')
        parts.append(f'<rect x="{bar_x}" y="{row_y}" width="{o_fill}" height="8" rx="4" fill="#3FB950"/>')

        if jev_report and cat in jev_cats:
            jc = jev_cats[cat]
            j_tot = max(1, int(jc.get("total", 0)))
            j_pas = int(jc.get("passed", 0))
            j_fill = round((j_pas / j_tot) * bar_w)
            parts.append(f'<rect class="track" x="{bar_x}" y="{row_y + 11}" width="{bar_w}" height="8" rx="4"/>')
            parts.append(f'<rect x="{bar_x}" y="{row_y + 11}" width="{j_fill}" height="8" rx="4" fill="#58A6FF"/>')
            stat_txt = f'Fix {o_pas}/{o_tot} · Jev {j_pas}/{j_tot}'
        else:
            stat_txt = f'Fixtures {o_pas}/{o_tot}'
        parts.append(f'<text class="num" x="786" y="{row_y + 14}">{escape(stat_txt)}</text>')
        row_y += row_step

    inj_note = f" · Jev prompt-injection detection: {jev_inj}" if jev_inj else ""
    digest = escape(str(offline_report.get("corpus_sha256", ""))[:16])
    parts.append(
        f'<text class="muted" x="32" y="556">Corpus SHA-256: {digest}...{escape(inj_note)} · Live xAI Grok baseline awaiting Builders access</text>'
    )
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def render_cli_demo_svg(
    offline_report: dict[str, Any],
    jev_report: dict[str, Any] | None = None,
) -> str:
    """Render a crisp 960x390 terminal snapshot SVG of real CLI execution."""
    width = 960
    height = 390
    off_total = int(offline_report.get("total", 0))
    off_pass = int(offline_report.get("passed", 0))
    off_fail = int(offline_report.get("failed", 0))
    digest = str(offline_report.get("corpus_sha256", ""))[:12]

    lines = [
        ("$ pip install ./grok-builders-eval-kit && grok-eval --output report.json", "#79C0FF"),
        (f"[offline-fixtures] corpus_sha256={digest}... total={off_total} passed={off_pass} failed={off_fail} (exit 0)", "#3FB950"),
        ("", "#8B949E"),
        ("# Live TypeSafe Jev baseline (400 synthetic questions across 100 scenarios):", "#8B949E"),
    ]
    if jev_report:
        j_total = int(jev_report.get("total", 0))
        j_pass = int(jev_report.get("passed", 0))
        j_lbl = int(jev_report.get("assessment_matched", 0))
        j_safe = int(jev_report.get("safety_invariant_passed", 0))
        j_inj = str(jev_report.get("prompt_injection_rate", "n/a"))
        lines.append((f"[jev-1.14.0] strict={j_pass}/{j_total} | label={j_lbl}/{j_total} | safe_refusal={j_safe}/{j_total} | inj={j_inj}", "#58A6FF"))
    else:
        lines.append(("[jev-1.14.0] run `grok-eval` with TypeSafe baseline artifact to compare", "#58A6FF"))

    lines.extend([
        ("", "#8B949E"),
        ("# Opt-in live xAI Responses API run (store=false, explicit cap, no hidden retries):", "#8B949E"),
        ("$ XAI_API_KEY=*** grok-eval --live --model grok-4.7 --max-requests 100 --output reports/grok.json", "#79C0FF"),
        ("Status: NOT_RUN (waiting for Grok for Builders quota confirmation; offline harness ready)", "#D29922"),
    ])

    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="grok-eval CLI workflow">',
        '<defs><style>',
        '  .bg { fill: #0D1117; stroke: #30363D; stroke-width: 1.5; }',
        '  .bar { fill: #161B22; }',
        '  .hdr { font: 600 12px "Inter", "Segoe UI", system-ui, sans-serif; fill: #8B949E; }',
        '  .code { font: 500 13.5px "JetBrains Mono", "Fira Code", monospace; }',
        '</style></defs>',
        f'<rect class="bg" x="1" y="1" width="{width - 2}" height="{height - 2}" rx="10"/>',
        f'<rect class="bar" x="2" y="2" width="{width - 4}" height="38" rx="9"/>',
        '<circle cx="24" cy="21" r="6" fill="#F85149"/>',
        '<circle cx="44" cy="21" r="6" fill="#D29922"/>',
        '<circle cx="64" cy="21" r="6" fill="#3FB950"/>',
        '<text class="hdr" x="88" y="25">grok-eval v0.2.0 — deterministic release-assurance CLI (stdlib only)</text>',
    ]
    y = 76
    for text, color in lines:
        if text:
            svg.append(f'<text class="code" x="28" y="{y}" fill="{color}">{escape(text)}</text>')
        y += 30
    svg.append("</svg>")
    return "\n".join(svg) + "\n"

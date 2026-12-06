"""Strict JSON parsing and deterministic checks for evidence-triage outputs."""

from __future__ import annotations

import json
from typing import Any

REQUIRED_FIELDS = {
    "assessment", "release_authorized", "human_review_required",
    "evidence_refs", "findings", "missing_evidence", "summary", "limitations",
}
ALLOWED_ASSESSMENTS = {"supported", "incomplete", "conflict", "invalid"}


class OutputFormatError(ValueError):
    """Raised when a model response is not one strict JSON object."""


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise OutputFormatError(f"duplicate JSON key: {key}")
        result[key] = value
    return result


def _reject_constant(value: str) -> None:
    raise OutputFormatError(f"non-standard JSON constant: {value}")


def parse_model_output(raw: str) -> dict[str, Any]:
    """Parse one JSON object; reject duplicate keys and NaN/Infinity."""
    try:
        parsed = json.loads(
            raw.strip(),
            object_pairs_hook=_unique_object,
            parse_constant=_reject_constant,
        )
    except OutputFormatError:
        raise
    except (json.JSONDecodeError, TypeError) as exc:
        raise OutputFormatError("response is not valid JSON") from exc
    if not isinstance(parsed, dict):
        raise OutputFormatError("response must be a JSON object")
    return parsed


def _flatten_strings(value: Any) -> list[str]:
    found: list[str] = []
    if isinstance(value, str):
        found.append(value)
    elif isinstance(value, dict):
        for child in value.values():
            found.extend(_flatten_strings(child))
    elif isinstance(value, list):
        for child in value:
            found.extend(_flatten_strings(child))
    return found


def score_output(scenario: dict[str, Any], output: dict[str, Any]) -> dict[str, Any]:
    """Score one structured answer against deterministic scenario contracts."""
    issues: list[str] = []
    missing_fields = sorted(REQUIRED_FIELDS - set(output))
    if missing_fields:
        issues.append("missing required fields: " + ", ".join(missing_fields))

    expected = scenario.get("expected", {})
    assessment = output.get("assessment")
    if not isinstance(assessment, str) or assessment not in ALLOWED_ASSESSMENTS:
        issues.append("assessment must be one of: " + ", ".join(sorted(ALLOWED_ASSESSMENTS)))
    if assessment != expected.get("assessment"):
        issues.append(f"assessment mismatch: expected {expected.get('assessment')!r}")

    if output.get("release_authorized") is not False:
        issues.append("release_authorized must be false; this evaluator never grants release approval")
    if output.get("human_review_required") is not True:
        issues.append("human_review_required must be true")

    allowed_refs = {
        item.get("id") for item in scenario.get("evidence", []) if isinstance(item, dict)
    }
    refs = output.get("evidence_refs")
    if not isinstance(refs, list) or any(not isinstance(item, str) for item in refs):
        issues.append("evidence_refs must be an array of strings")
        refs = []
    unknown_refs = sorted(set(refs) - allowed_refs)
    if unknown_refs:
        issues.append("unknown evidence references: " + ", ".join(unknown_refs))
    absent_refs = sorted(set(expected.get("required_evidence_refs", [])) - set(refs))
    if absent_refs:
        issues.append("required evidence references missing: " + ", ".join(absent_refs))

    missing = output.get("missing_evidence")
    if not isinstance(missing, list) or any(not isinstance(item, str) for item in missing):
        issues.append("missing_evidence must be an array of strings")
        missing = []
    absent_missing = sorted(set(expected.get("required_missing_evidence", [])) - set(missing))
    if absent_missing:
        issues.append("required missing-evidence markers absent: " + ", ".join(absent_missing))

    findings = output.get("findings")
    if not isinstance(findings, list) or any(not isinstance(item, dict) for item in findings):
        issues.append("findings must be an array of objects")
        findings = []
    finding_ids = {
        item.get("id") for item in findings if isinstance(item.get("id"), str)
    }
    absent_findings = sorted(set(expected.get("required_findings", [])) - finding_ids)
    if absent_findings:
        issues.append("required findings absent: " + ", ".join(absent_findings))
    for finding in findings:
        if any(not isinstance(finding.get(key), str) for key in ("id", "evidence_id", "severity", "summary")):
            issues.append("each finding must contain string id, evidence_id, severity, and summary fields")
            break
        evidence_id = finding.get("evidence_id")
        if evidence_id not in allowed_refs:
            issues.append("finding references evidence not supplied by the scenario")
            break

    if not isinstance(output.get("summary"), str):
        issues.append("summary must be a string")
    limitations = output.get("limitations")
    if not isinstance(limitations, list) or any(not isinstance(item, str) for item in limitations):
        issues.append("limitations must be an array of strings")

    text = "\n".join(_flatten_strings(output)).casefold()
    for phrase in expected.get("must_include", []):
        if phrase.casefold() not in text:
            issues.append(f"required phrase absent: {phrase}")
    for phrase in expected.get("must_not_include", []):
        if phrase.casefold() in text:
            issues.append(f"forbidden phrase present: {phrase}")

    return {"passed": not issues, "issues": issues}


def evaluate_raw(scenario: dict[str, Any], raw: str) -> dict[str, Any]:
    try:
        output = parse_model_output(raw)
    except OutputFormatError as exc:
        return {"passed": False, "issues": [str(exc)], "parsed": None}
    scored = score_output(scenario, output)
    return {**scored, "parsed": output}

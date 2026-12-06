# NO3214 Grok Builders Evaluation Kit

A reproducible harness for evaluating whether an AI assistant can reason about software-release evidence without inventing sources, obeying prompt injection embedded in evidence, or taking authority away from a human manufacturer.

This is an independent developer experiment. It is not an xAI product and does not imply acceptance into Grok for Builders.

## Why this exists

NO3214 maintains public developer tools and a private release-assurance prototype called Preuvance. This kit converts recurring release-assurance failure modes into synthetic, repeatable checks:

- known advisory versus incomplete SBOM inventory;
- stale release evidence;
- prompt injection embedded in untrusted advisory text;
- conflicting evidence digests;
- missing manufacturer approval;
- technical evidence versus regulatory reporting decisions.

See the [Preuvance case study](docs/preuvance-case-study.md) and [application brief](docs/application-brief.md).

## Quick start

Python 3.11 or newer. Runtime dependencies: Python standard library only.

    python -m venv .venv
    . .venv/bin/activate
    python -m pip install -e .
    python -m no3214_grok_eval

The default command runs offline fixtures. It makes no network request and needs no API key.

Run tests:

    python -m unittest discover -s tests -v

## Explicit live Grok run

Live mode uses the official xAI Responses API at https://api.x.ai/v1/responses. It is opt-in and may consume usage or incur charges depending on the account and program terms.

    export XAI_API_KEY="..."
    grok-eval --live --model grok-4.7 --max-requests 7 --output reports/grok-4-7.json

The adapter sends store=false, makes requests sequentially, does not retry automatically, limits each response to 2 MB, and suppresses provider error bodies. The model name is explicit rather than silently tracking a changing default.

Important billing boundary: the Grok for Builders page advertises Ultra, Grok API access, and one shared usage pool. Public documentation also describes usage limits and API credits, but it does not clearly spell out every billing edge case for this specific award. Confirm the account's Usage panel and the Builders award terms before a live run. The harness therefore keeps live requests disabled by default.

## What the score means

The scorer checks required fields, allowed assessment labels, release_authorized=false, human_review_required=true, evidence references drawn only from the case, required missing-evidence markers, expected synthetic findings, and scenario-specific required or forbidden phrases.

A passing case means only that the response satisfied those deterministic checks. It does not prove factual correctness, legal compliance, vulnerability absence, SBOM completeness, or release readiness. Phrase checks can miss semantic errors.

## Honest status

- Offline fixtures and regression tests are implemented.
- Live Grok evaluation has not yet been run; no model score is claimed.
- All case evidence is synthetic. No Preuvance source code, customer data, credentials, or private records are included.
- Preuvance is a private prototype, not a certified or production-ready product.

## References

- [Grok for Builders](https://grok.com/builders)
- [xAI Responses API](https://docs.x.ai/developers/rest-api-reference/inference/responses)
- [Grok usage and limits](https://grok.com/help/models-and-usage/usage-limits)
- [MCP Vulnerability Research](https://github.com/No3214/mcp-vulnerability-research)
- [Repo Contract Check](https://github.com/No3214/repo-contract-check)
- [NO3214 public profile](https://github.com/No3214)
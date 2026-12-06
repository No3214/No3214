# Application Brief — Evidence-Bound AI Engineering Portfolio

## Applicant Profile

Yunuscan Oruk (`No3214`) is an independent software developer and open-source maintainer building read-only MCP vulnerability-research tools, offline repository/supply-chain contract checks, deterministic audit CLIs, and an evidence-bound LLM evaluation harness.

## Verifiable Public Repositories

1. **`mcp-vulnerability-research`** (`MIT`, Python): Local read-only MCP server with 7 tools spanning OSV, NVD, CISA KEV, FIRST EPSS, and deps.dev. Cross-OS CI matrix (`ubuntu`, `windows`, `macos`) with strict partial-response and pagination boundary checks (`366` tests and `95.84%` coverage on open PR `#11`).
2. **`grok-builders-eval-kit`** (`MIT`, Python >= 3.11 stdlib-only): Packaged 100-scenario evaluation harness (`no3214-grok-eval` v0.2.0) testing advisory attribution, prompt-injection resistance, cryptographic integrity checks, MCP pagination/outage handling, supply-chain contract edges, and human approval boundaries. Includes a real `400`-evaluation `jev-1.14.0` baseline (`docs/baselines/jev-1.14.0-baseline.md`).
3. **`repo-contract-check`** (`MIT`, Python): Offline JSON/TOML repository expectation validator executing zero untrusted project commands, backed by cross-OS CI and wheel smoke tests.
4. **`resource-ledger`** (`MIT`, Python): Early-stage offline CSV validation and reporting CLI for utility/resource records with deterministic rounding and passing CI.

## Applied Private Case Study

**[Preuvance](preuvance-case-study.md)** is a private, proprietary release-assurance prototype oriented around EU Cyber Resilience Act (Regulation (EU) 2024/2847) evidence workflows. Only sanitized architectural principles and explicit current limitations are published; proprietary source code and customer data remain private.

## Planned Use & Open-Source Contributions

1. **Live Grok Baseline & Regression Tracking:** Once Grok for Builders access and API usage terms are confirmed on the account Usage panel, run the 100-scenario suite live on `grok-4.7` (with `--live`, `store=false`) and publish side-by-side reproducible reports alongside our existing `jev-1.14.0` baseline.
2. **Grok Build / Coding-Agent Workflows:** Evaluate coding-agent workflows across `mcp-vulnerability-research`, `repo-contract-check`, and `no3214-grok-eval` using PR-scoped tests, wheel builds, and strict diff reviews before merge.
3. **Structured Failure & Bug Reporting:** Share minimal synthetic reproductions for prompt-injection leakage, abstention drift, duplicate-key JSON smuggling, and MCP pagination edge cases directly with engineering teams.

## Honest Boundaries & Usage Terms

- Live xAI Grok evaluations (`grok-4.7`) are **NOT RUN** as of `2026-12-06`; no unverified Grok score is claimed.
- Program acceptance, shared usage-pool behavior across Grok Build vs. direct API billing, and third-party model charges must be verified directly in the account Usage/Billing panel before running live API suites.
- No customer deployment, legal certification, or external production SLA is claimed.

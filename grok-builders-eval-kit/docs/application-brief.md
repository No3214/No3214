# Grok for Builders — application brief

## Applicant profile

Yunuscan Oruk is an independent developer and open-source maintainer building NO3214: practical developer tools, read-only MCP research utilities, repository-quality checks, and a private release-assurance prototype.

## Public work

- MCP Vulnerability Research: a local, read-only MCP server for package and vulnerability research across OSV, NVD, CISA KEV, FIRST EPSS, and deps.dev. Its usage guide documents seven tools, provider boundaries, pagination, and the limits of an advisory lookup.
- Repo Contract Check: an offline Python CLI that checks explicitly declared JSON/TOML repository expectations without executing project commands. It separates declaration checks from claims about tests, CI, runtime compatibility, or readiness.
- Resource Ledger: an early-stage offline CSV validation/reporting tool for electricity, water, and waste records. Its README states that it has not yet been validated against real business bills.
- Grok Builders Evaluation Kit: a public, dependency-free harness for evaluating evidence-bound model behavior on synthetic release-assurance cases. Offline fixture mode is the default; live xAI API calls are explicit and capped.

## Flagship applied project

Preuvance is a private, proprietary release-assurance prototype for EU CRA-oriented evidence workflows. The public case study describes its architecture and limitations without publishing proprietary source. It is not presented as a launched or certified product.

## Planned use of Grok

1. Use Grok Build to work on reviewable changes in public developer-tool repositories, with tests and diffs reviewed before merge.
2. Use the xAI Responses API to run the seven-case evidence-triage baseline, then expand the suite with adversarial prompt-injection, stale-evidence, source-conflict, and tool-use scenarios.
3. Compare model versions using the same prompts, synthetic evidence, deterministic scorer, and per-run reports. Separate model quality from infrastructure and network failures.
4. Publish reproducible, sanitized findings and actionable bug reports; never send customer records, secrets, private source code, or personal data as evaluation inputs.

## Contribution commitment

- Maintain the public evaluation harness and regression cases.
- Report reproducible model or API failures with minimal synthetic reproductions.
- Share feedback on evidence attribution, structured outputs, long-context handling, and agent workflows.
- Keep claims bounded to what was actually executed; do not present fixture passes as live model results.

## Cost and evidence boundary

The Grok for Builders page advertises Ultra, Grok API access, and a shared usage pool, but public materials do not fully specify every billing edge case for direct API calls under the award. Confirm the account's Usage panel and award terms before running live tests. The first phase therefore uses offline fixtures; live evaluation begins only after access and usage treatment are confirmed.

Public repositories and their CI runs are inspectable. Private projects are identified as private and are not offered as public source-code proof. No program acceptance, free Ultra access, live Grok benchmark score, customer deployment, or commercial traction is claimed.
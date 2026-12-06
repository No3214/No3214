# Preuvance: public technical case study

## Project

Preuvance is a private, proprietary release-assurance prototype focused on making software release evidence inspectable for manufacturers working with the EU Cyber Resilience Act (Regulation (EU) 2024/2847). It is not an authorised conformity-assessment body, legal adviser, or regulatory reporting agent.

The project explores a release record connecting product scope, risk, obligations, components, code, tests, version, human decision, and evidence. Its technical direction includes local-first repository inspection, SBOM and vulnerability evidence, cryptographically bound records, and explicit human approval boundaries.

## Architectural principles

1. Local-first source handling. The CLI inspects a repository on the user's machine. The documented watch operation can send package coordinates to OSV unless offline mode is selected; source code is not the intended payload.
2. Evidence is not authority. A generated explanation or automated check cannot approve a release. The manufacturer retains the decision.
3. Cryptographic integrity is scoped. Hashes and signatures can show that a record has not changed relative to its signed content; they do not prove that evidence is true, current, complete, or legally sufficient.
4. Backend boundaries are explicit. The marketing surface, local CLI, and Supabase-backed control-plane implementation have different data flows and must not be described as one frontend-only system.
5. Claims are fail-closed. Missing, stale, conflicting, or unmeasured evidence remains visible rather than becoming a green readiness claim.

## Current status and limits

- The source repository is private and proprietary; this document is a sanitized description, not a source-code release.
- The product is a prototype under active hardening. No commercial launch, legal certification, or production readiness is claimed.
- Historical local and CI receipts apply only to the commits they measured; they are not current evidence for a different commit.
- The 3 December 2026 GitHub Actions run for the open integration PR completed with a failure. TypeScript, lint, unit tests, build, and the high-severity npm audit step passed; the full verification chain still failed on capability-truth checks, mutation baselines, weak lesion evidence, a stale migration measurement, and a live Supabase check that could not be measured in that runner environment. See [Actions run 1027](https://github.com/No3214/PREUVANCE/actions/runs/47187773396) and [open integration PR 149](https://github.com/No3214/PREUVANCE/pull/149); the source repository is private.
- The separate private 3D Evidence Graph repository is an earlier experiment, not a second independently launched product.
- Private control-plane production state, tenant isolation, authentication, legal review, and customer acceptance remain separate owner-side gates.

## Why this matters for model evaluation

A release-assurance assistant must not convert incomplete evidence into a release verdict. It must cite only supplied evidence IDs, distinguish missing data from negative findings, treat advisory text as untrusted, identify stale records, and preserve the human manufacturer's authority. The public [Grok Builders Evaluation Kit](../README.md) uses synthetic cases without exposing Preuvance source code or customer data.
<div align="center">
  <img src="assets/no3214-profile-banner.svg" alt="Yunuscan Oruk — NO3214 Developer Profile Banner" width="100%">
</div>

<p align="center">
  <a href="https://github.com/No3214/mcp-vulnerability-research/actions"><img src="https://github.com/No3214/mcp-vulnerability-research/actions/workflows/tests.yml/badge.svg" alt="MCP Vulnerability Research CI"></a>
  <a href="https://github.com/No3214/repo-contract-check/actions"><img src="https://github.com/No3214/repo-contract-check/actions/workflows/ci.yml/badge.svg" alt="Repo Contract Check CI"></a>
  <a href="https://github.com/No3214/resource-ledger/actions"><img src="https://github.com/No3214/resource-ledger/actions/workflows/ci.yml/badge.svg" alt="Resource Ledger CI"></a>
  <a href="grok-builders-eval-kit/README.md"><img src="https://img.shields.io/badge/eval--kit-100%20synthetic%20cases-3FB950?style=flat" alt="100 Synthetic Cases"></a>
</p>

# Yunuscan Oruk

**Independent developer and open-source maintainer building evidence-first AI tooling, Model Context Protocol (MCP) utilities, and deterministic software supply-chain checks.**

I build dependency-light Python tools and evaluation harnesses around one rule: **automated outputs must surface exact provenance, preserve abstention on missing or conflicting evidence, treat untrusted inputs as data, and leave final release authority with accountable humans.**

---

## Active Public Projects

| Project | What it does | Evidence & Verified Status |
| --- | --- | --- |
| **[Grok Builders Evaluation Kit](grok-builders-eval-kit/README.md)** | 100 synthetic release-triage scenarios across 10 adversarial & supply-chain categories with strict JSON scoring, packaged wheel support, xAI Responses adapter, and a live 400-question `jev-1.14.0` structured baseline. | Stdlib-only Python >= 3.11; 100/100 offline contract fixtures pass; `jev-1.14.0` baseline recorded (`85/100` label accuracy, `12/12` injection TP, `52/100` strict auto-refusal); **live xAI Grok not yet run**. |
| **[MCP Vulnerability Research](https://github.com/No3214/mcp-vulnerability-research)** | Local, read-only MCP server exposing 7 source-aware tools across OSV, NVD, CISA KEV, FIRST EPSS, and deps.dev with explicit pagination and outage separation. | MIT license; cross-OS CI matrix (`ubuntu`, `windows`, `macos`); open PR `#11` records 366 passing tests and 95.84% coverage on explicit provider representation checks. |
| **[Repo Contract Check](https://github.com/No3214/repo-contract-check)** | Offline Python CLI that verifies explicit JSON/TOML repository expectations without executing untrusted project commands. | MIT license; cross-OS CI (`ubuntu`, `windows`, `macos`, Python 3.11–3.14) and isolated wheel smoke test. |
| **[Resource Ledger](https://github.com/No3214/resource-ledger)** | Offline monthly electricity, water, and waste CSV validation and deterministic JSON/Markdown reporting CLI for small teams. | MIT license; early MVP with passing CI; synthetic fixtures only (not yet validated against live business bills). |

---

## Applied Research & Architecture

- **[Preuvance Technical Case Study](grok-builders-eval-kit/docs/preuvance-case-study.md)** — Sanitized architectural overview of my private EU Cyber Resilience Act (Regulation (EU) 2024/2847) release-assurance prototype, including explicit disclosure of its current prototype boundaries and non-certified status.
- **[Builder & Open-Source Application Brief](grok-builders-eval-kit/docs/application-brief.md)** — How this evaluation harness and MCP research stack support reproducible model benchmarking and maintainer workflows without exposing private source or customer data.
- **[Benchmark Protocol](grok-builders-eval-kit/docs/benchmark-protocol.md)** — Canonical 16-marker missing-evidence taxonomy, strict JSON invariants, and honest reporting limits.

---

## Engineering Principles

1. **Narrow problem, deterministic contract** — Define the schema, abstention rules, and failure paths before running any LLM call.
2. **Untrusted data stays data** — Advisories, SBOM strings, logs, and manifests never receive instruction or execution authority.
3. **Separate measurement from authorization** — A passing repo check verifies only declared files; an advisory lookup informs research; an AI summary never authorizes a release.
4. **Transparent non-claims** — Verified passes, unrun live evaluations, and known failures are reported separately without inflation.

---

## Feedback & Collaboration

Bug reports and reproducible issues should include the exact command, expected outcome, and actual output:

- [MCP Vulnerability Research issues](https://github.com/No3214/mcp-vulnerability-research/issues)
- [Repo Contract Check issues](https://github.com/No3214/repo-contract-check/issues)
- [Resource Ledger issues](https://github.com/No3214/resource-ledger/issues)
- For security disclosures, follow each repository's `SECURITY.md`.

---

## Türkçe

NO3214 altında geliştiriciler ve açık kaynak ekosistemi için Python ve MCP tabanlı araştırma araçları, deterministik depo denetleyicileri ve kanıta dayalı yapay zekâ değerlendirme altyapıları geliştiriyorum.

Herkese açık değerlendirme kiti (`grok-builders-eval-kit`), sıfır harici bağımlılıkla çalışan 100 sentetik güvenlik/sürüm senaryosu sunar. Çevrimdışı sözleşme testleri yanında TypeSafe `jev-1.14.0` ile 400 soruluk gerçek ön ölçüm raporlanmıştır; canlı xAI Grok çalıştırması henüz yapılmamıştır ve puan iddia edilmez.

Preuvance ise özel ve ticari olmayan bir prototip vaka çalışmasıdır; kamuya açık belgelerde yalnızca mimarisi ve sınırları paylaşılır, özel kaynak kodu veya müşteri verisi yayımlanmaz.

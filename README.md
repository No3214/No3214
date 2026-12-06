<div align="center">
<img src="assets/yo-avatar.png" alt="Yunuscan Oruk — YO monogram" width="72">

# Yunuscan Oruk

**Independent developer and open-source maintainer building evidence-first tools for AI-assisted software workflows.**

I build practical developer tools, read-only MCP research utilities, repository-quality checks, and a private release-assurance prototype. My focus is reproducible evidence, explicit safety boundaries, and honest statements about what has and has not been verified.

[Grok Builders Evaluation Kit](grok-builders-eval-kit/README.md) · [MCP Vulnerability Research](https://github.com/No3214/mcp-vulnerability-research) · [Grok for Builders](https://grok.com/builders)
</div>

---

## Selected projects

| Project | What it does | Evidence and status |
| --- | --- | --- |
| **[Grok Builders Evaluation Kit](grok-builders-eval-kit/README.md)** | Seven synthetic cases for evidence-bound model evaluation, prompt-injection resistance, source attribution, stale evidence, and human approval boundaries. | Offline regression tests; live Grok baseline not yet run. [Benchmark protocol](grok-builders-eval-kit/docs/benchmark-protocol.md) |
| **[MCP Vulnerability Research](https://github.com/No3214/mcp-vulnerability-research)** | Seven read-only MCP tools for OSV, NVD, CISA KEV, FIRST EPSS, and deps.dev research. | Public source, usage guide, provider boundaries, and passing CI. It supplies research inputs, not a security or release verdict. |
| **[Repo Contract Check](https://github.com/No3214/repo-contract-check)** | Offline Python CLI for checking explicit JSON/TOML repository expectations without executing project commands. | Public source, synthetic examples, and passing CI. A declaration check is not proof that tests or CI ran. |
| **[Preuvance](grok-builders-eval-kit/docs/preuvance-case-study.md)** | Private, proprietary release-assurance prototype for evidence-led software release workflows and EU CRA-oriented records. | Public technical case study only. Not certified, not claimed production-ready, and private source is not published. |
| **[Resource Ledger](https://github.com/No3214/resource-ledger)** | Offline CSV validation and reporting for electricity, water, and waste records. | Early MVP; synthetic examples and passing CI. Not yet validated against real business bills. |

## How I work

**Define a narrow problem → build a usable example → test failure paths → document what was verified.**

A passing repository check verifies only its configured expectations. An advisory lookup provides source information, not a security verdict. An AI-generated explanation is not an approval decision. Useful tools make those boundaries easy to inspect.

## Applied research

The [Preuvance case study](grok-builders-eval-kit/docs/preuvance-case-study.md) describes the architecture and current limits of the private release-assurance prototype without exposing proprietary source or customer data.

The [application brief](grok-builders-eval-kit/docs/application-brief.md) explains how Grok Build and the xAI Responses API could be evaluated in a reproducible, evidence-bound workflow. No program acceptance or live model score is claimed.

## Feedback and collaboration

A useful report includes the goal, exact command or tool call, expected result, and actual result.

- [MCP research issues](https://github.com/No3214/mcp-vulnerability-research/issues)
- [Repository-checking issues](https://github.com/No3214/repo-contract-check/issues)
- [Resource Ledger issues](https://github.com/No3214/resource-ledger/issues)
- For security reports, follow the relevant project's security policy.

---

## Türkçe

NO3214 altında yazılım geliştiriciler ve küçük ekipler için açık kaynak araçlar üretiyorum. Odağım; kaynakları görünür tutan MCP araştırma araçları, depo kalite kontrolleri ve kanıta dayalı yapay zekâ değerlendirmeleri.

Preuvance, yazılım sürüm kanıtlarını düzenlemeye yönelik özel bir prototiptir. Kamuya açık vaka çalışması mimariyi ve sınırları anlatır; özel kaynak kodunu veya müşteri verilerini yayımlamaz.

Projelerde test edilen davranışları, henüz ölçülmeyen varsayımları ve bilinen sınırlamaları birbirinden ayrı tutuyorum.
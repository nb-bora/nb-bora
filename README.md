<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="Nanyang Brice — Full-stack engineer, des systèmes sûrs, pensés pour durer" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="#selected-work"><b>Work</b></a> &nbsp;·&nbsp;
  <a href="#how-i-engineer"><b>Approach</b></a> &nbsp;·&nbsp;
  <a href="#toolbox"><b>Toolbox</b></a> &nbsp;·&nbsp;
  <a href="#work-with-me"><b>Contact</b></a>
</p>

## About

I build systems where **correctness is a feature**: data that stays isolated between customers, writes that can be retried without duplicating, audit trails that can't be quietly rewritten. I care about the unglamorous parts — validation at the boundary, migrations, idempotency, observability — because that is where production systems actually fail.

Most of my products target **Cameroon and French-speaking Africa**, where Mobile Money, unreliable networks and tight budgets are design constraints, not edge cases. *Je construis pour ce terrain-là, et je documente ce qui marche comme ce qui ne marche pas encore.*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stats-dark.svg">
  <img alt="Activité publique GitHub : dépôts, commits, pull requests fusionnées, répartition des langages" src="assets/stats-light.svg" width="100%">
</picture>

## Selected work

<table>
<tr>
<td width="50%" valign="top">

**[Marinade](https://github.com/nb-bora/Marinade-shop)** &nbsp;·&nbsp; [web](https://github.com/nb-bora/marinade-web)<br>
Multi-tenant **restaurant operating system** for Cameroon: orders, kitchen and bar tickets, till, stock and recipes, Mobile Money. Its README states its limits openly.<br>
<sub>`FastAPI` `Vue 3` `Vuetify`</sub>

</td>
<td width="50%" valign="top">

**[Travora](https://github.com/nb-bora/Travora)**<br>
Operations and finance for **travel agencies**: files, quotes, payments, balances and margins without double entry. Tenant isolation **enforced by PostgreSQL row-level security**.<br>
<sub>`Django` `PostgreSQL`</sub>

</td>
</tr>
<tr>
<td valign="top">

**[SipTrack](https://github.com/nb-bora/SipTrack)**<br>
Stock, cash and receivables **audit for bars**: every movement traceable and attributable, even offline. Decisions recorded as ADRs.<br>
<sub>`Python` `TypeScript`</sub>

</td>
<td valign="top">

**[SIGIS](https://github.com/nb-bora/sigis-backend)** &nbsp;·&nbsp; [admin](https://github.com/nb-bora/sigis-admin) &nbsp;·&nbsp; [mobile](https://github.com/nb-bora/sigis-mobile)<br>
Mission tracking for **school inspection** in Cameroon: multi-mode on-site validation, idempotent writes.<br>
<sub>`FastAPI` `TypeScript`</sub>

</td>
</tr>
<tr>
<td valign="top">

**[Nexora](https://github.com/nb-bora/Nexora)**<br>
Secure, cost-aware **LLM gateway**: one OpenAI-compatible endpoint over many providers, hashed API keys, per-tenant rate limits and budgets, ordered fallback with circuit breaker.<br>
<sub>`Rust`</sub>

</td>
<td valign="top">

**[OpenFlow](https://github.com/nb-bora/OpenFlow)**<br>
**Immutable audit journal**: SHA-256 hash chain, Ed25519 signatures, offline verification by external auditors.<br>
<sub>`Go`</sub>

</td>
</tr>
<tr>
<td valign="top">

**[Keystone](https://github.com/nb-bora/Keystone)**<br>
Pluggable, domain-driven **IAM engine** (RBAC, ABAC, ReBAC) with a framework-agnostic core.<br>
<sub>`Python` `Django`</sub>

</td>
<td valign="top">

**[Boilerplate](https://github.com/nb-bora/Boilerplate)**<br>
Production-ready **FastAPI starter**: JWT, RBAC, PostgreSQL, Docker, CI.<br>
<sub>`FastAPI` `Docker`</sub>

</td>
</tr>
</table>

<sub>Earlier professional work on corporate travel — Amadeus flight and hotel integrations, email ingestion with LLM parsing, a ranking engine, observability — lives in the private repositories of the organisations I work with.</sub>

## How I engineer

<table>
<tr>
<td width="33%" valign="top">

**Isolation by construction**<br>
Tenant boundaries live in the database — row-level security, composite foreign keys, least-privilege roles — not only in application code.

</td>
<td width="33%" valign="top">

**Safe retries**<br>
Idempotent writes and ordered sequences, so a flaky network never means a duplicated payment or message.

</td>
<td width="33%" valign="top">

**Evidence over assertion**<br>
Decisions written down as ADRs, limits kept visible, and nothing called verified until a test has actually run.

</td>
</tr>
</table>

Security is a baseline, not a phase: hashed credentials and tokens, rate limiting, audit logs. Changes stay small and reviewable — conventional commits, CI, linting (Ruff, mypy), tests on the critical paths.

## Toolbox

| | |
|---|---|
| **Languages** | Python · TypeScript / JavaScript · Rust · Go · Java · PHP |
| **Backend** | FastAPI · Django & DRF · Node.js · Spring Boot |
| **Frontend** | Vue 3 · Vuetify · Pinia · Nuxt |
| **Data** | PostgreSQL (RLS, migrations, Alembic) · MySQL · SQLite · Redis · Firebase |
| **Architecture** | Domain-Driven Design · Clean Architecture · multi-tenancy · outbox & event patterns |
| **Ops & quality** | Docker · GitHub Actions · pytest · Ruff · mypy · structured logging · Prometheus |

## Work with me

I take on **backend and full-stack roles**, **freelance API and product builds**, and **architecture or code-review engagements** — especially where security, multi-tenancy or the African market matter.

<p>
  <a href="mailto:nanyangbrice@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-nanyangbrice%40gmail.com-0B6E4F?style=for-the-badge&logo=gmail&logoColor=white"></a>
  <a href="https://wa.me/237657807309"><img alt="WhatsApp" src="https://img.shields.io/badge/WhatsApp-%2B237%20657%20807%20309-25D366?style=for-the-badge&logo=whatsapp&logoColor=white"></a>
</p>

<p align="center"><sub><i>« Le code de production n'arrive pas par hasard : il vient d'une architecture voulue, de tests sérieux et d'une communication claire. »</i></sub></p>

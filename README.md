<div align="center">

# Nanyang Brice

**Full-stack engineer · secure, multi-tenant backends & the products built on them**

*Je conçois des API sûres, des systèmes multi-organisations et les produits qui vont avec — depuis Yaoundé, pour le Cameroun et au-delà.*

<br>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?style=for-the-badge&logo=typescript&logoColor=white)
![Vue](https://img.shields.io/badge/Vue.js-4FC08D?style=for-the-badge&logo=vuedotjs&logoColor=white)
![Rust](https://img.shields.io/badge/Rust-000000?style=for-the-badge&logo=rust&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?style=for-the-badge&logo=go&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

📍 Yaoundé, Cameroon (UTC+1) &nbsp;·&nbsp; 🏢 MITS &nbsp;·&nbsp; 🤝 Grassfields Technologies · FairFare

</div>

---

## About

I build systems where **correctness is a feature**: data that stays isolated between customers, writes that can be retried without duplicating, audit trails that can't be quietly rewritten. I care about the unglamorous parts — validation at the boundary, migrations, idempotency, observability — because that's where production systems actually fail.

Much of my work targets **Cameroon and French-speaking Africa**: Mobile Money payments, unreliable networks, offline-tolerant tools, and products that have to work on a budget.

## Selected work

| Project | What it is | Stack |
|---|---|---|
| [**Marinade**](https://github.com/nb-bora/Marinade-shop) · [web](https://github.com/nb-bora/marinade-web) | Multi-tenant **restaurant operating system** for Cameroon: ordering, kitchen/bar tickets, till, stock & recipes, Mobile Money payments. Its README lists known limits openly. | FastAPI · Vue 3 · Vuetify |
| [**Travora**](https://github.com/nb-bora/Travora) | Operations and finance for **travel agencies**: files, quotes, payments, balances and margins without double entry. Tenant isolation **enforced by PostgreSQL row-level security**. | Django · PostgreSQL |
| [**SipTrack**](https://github.com/nb-bora/SipTrack) | Stock, cash and receivables **audit for bars**: every movement is traceable and attributable, even offline. Decisions documented as ADRs. | Python · ADRs |
| [**SIGIS**](https://github.com/nb-bora/sigis-backend) ([admin](https://github.com/nb-bora/sigis-admin) · [mobile](https://github.com/nb-bora/sigis-mobile)) | Mission-tracking system for **school inspection** in Cameroon: multi-mode on-site validation, idempotent writes. | FastAPI · TypeScript |
| [**Nexora**](https://github.com/nb-bora/Nexora) | Secure, cost-aware **LLM gateway**: one OpenAI-compatible endpoint, many providers, hashed API keys, per-tenant rate limits and budgets, ordered fallback with circuit breaker. | Rust |
| [**OpenFlow**](https://github.com/nb-bora/OpenFlow) | **Immutable audit journal**: SHA-256 hash chain, Ed25519 signatures, offline verification by external auditors. | Go |
| [**Keystone**](https://github.com/nb-bora/Keystone) | Pluggable, domain-driven **IAM engine** (RBAC / ABAC / ReBAC), framework-agnostic core. | Python · Django |
| [**Boilerplate**](https://github.com/nb-bora/Boilerplate) | Production-ready **FastAPI starter**: JWT, RBAC, PostgreSQL, Docker, CI. | FastAPI |

Earlier professional work on corporate travel (Amadeus flight/hotel integrations, email ingestion with LLM parsing, ranking engine, observability) lives in private repositories of the organisations above.

## How I work

- **Isolation by construction** — tenant boundaries enforced in the database (RLS, composite foreign keys), not only in application code.
- **Safe retries** — idempotent writes and ordered sequences, so a flaky network never means a duplicated payment or message.
- **Evidence over assertion** — I write down decisions (ADRs), keep limits visible in READMEs, and don't call something verified until a test has actually run.
- **Security as a baseline** — hashed credentials and tokens, rate limiting, least-privilege database roles, audit logs.
- **Small, reviewable changes** — conventional commits, CI, linting (Ruff, mypy), tests on the critical paths.

## Toolbox

| | |
|---|---|
| **Languages** | Python · TypeScript / JavaScript · Rust · Go · Java · PHP |
| **Backend** | FastAPI · Django & DRF · Node.js · Spring Boot |
| **Frontend** | Vue 3 · Vuetify · Pinia · Nuxt |
| **Data** | PostgreSQL (RLS, migrations, Alembic) · MySQL · SQLite · Redis · Firebase |
| **Architecture** | Domain-Driven Design · Clean Architecture · multi-tenancy · event/outbox patterns |
| **Ops & quality** | Docker · GitHub Actions · pytest · Ruff · mypy · structured logging · Prometheus |

## Work with me

Open to **backend / full-stack roles**, **freelance API & product builds**, and **architecture or code-review engagements** — particularly where security, multi-tenancy or the African market matter.

📧 [nanyangbrice@gmail.com](mailto:nanyangbrice@gmail.com) &nbsp;·&nbsp; 💬 [WhatsApp +237 657 807 309](https://wa.me/237657807309)

<div align="center">

<sub>*« Le code de production n'arrive pas par hasard : il vient d'une architecture voulue, de tests sérieux et d'une communication claire. »*</sub>

</div>

# CLAUDE.md — Seyofi Media OS

Guidance for AI coding agents (Claude Code, Codex, Gemini, etc.) working in this repository.
The owner communicates in Arabic: reply in Arabic, keep code, identifiers and commit messages in English.

## What this product is

**Seyofi Studio (v1)**: an Arabic-first AI production studio. Flow:
brief → project → characters with consistent looks grounded in verified KUSH ATLAS knowledge →
scenes and shots → image/video generation → human review and approval → campaign export per platform.

Decided in `docs/decisions/ADR-0001-v1-focus.md`. The launch plan is `docs/roadmap/003_LAUNCH_PLAN.md`.

Out of scope for v1 (do not build unless asked): shooting schedules, call sheets, detailed budgets,
rights/contracts, carbon footprint, the full "virtual organization" of AI employees.

## What actually exists today (keep this honest)

- `packages/domain` — domain types and seed entities.
- `packages/database` — Prisma client, transactional repository, Prisma adapter.
- `packages/intelligence` — Prompt Pack builder/validator (provenance, negative constraints, QA checklist).
- `services/intelligence` — intent router. Keyword router (advertising only, Arabic + English) plus an optional Ollama planner (`OLLAMA_MODEL`), which falls back to keywords. The model never decides what needs approval.
- `services/workflow` — workflow state machine with a human approval gate, audit log and memory records.
- `prisma/` — schema (Workspace, Project, Character, Scene, Shot, Workflow, WorkflowStep, Campaign, MemoryRecord, AuditLog) + one migration.
- `apps/api` — Hono + Zod HTTP API: sign-up/sign-in sessions, workspace roles (OWNER/EDITOR/VIEWER), ad flow (propose, review, approve), asset upload. No rate limiting yet: local use only.
- `packages/storage` — object storage interface with a local-disk adapter (no S3/R2 adapter yet).
- `apps/atlas` — static English site, by the owner's choice (no build, no AI calls): landing page (`index.html`) and Kerma page (`kerma.html`) with the Kerma reference, prompt composer (archer, city, pottery), gallery of AI reconstructions with their prompts, Met CC0 photos. Live at https://seyofi.github.io/SeyofiMedia/, served from the orphan `gh-pages` branch, which holds a copy of the site files only: pushing source does not update the site. Video prompts untested.
- `apps/web` — **no UI yet** (planned for Phase 2).
- No real AI image/video generation and no deployment yet.

Never present mock data, fake metrics or simulated responses as real (an earlier UI did this; it was removed).

## Repository layout

```
apps/web/              Creative workspace UI (Phase 2, not started)
packages/              domain, database, intelligence
services/              intelligence (router), workflow (engine), mcp (catalog only)
prisma/                schema + migrations
tests/                 cross-package tests (+ DB integration test, skipped without Postgres)
content/kush-atlas/    KUSH ATLAS knowledge library (markdown) — the product's core asset
docs/                  architecture, implementation, roadmap, decisions (ADRs), research, status
```

Removed docs (governance, virtual organization, investor material) live in the git tag
`archive/pre-phase0`. Restore a path with `git checkout archive/pre-phase0 -- <path>`.
Do not treat archived material as current facts.

## Commands

```
pnpm install            # also generates the Prisma client (postinstall)
pnpm --filter @seyofi/api dev   # API on http://127.0.0.1:3001 (needs DATABASE_URL in .env and `pnpm db:migrate`)
pnpm typecheck
pnpm test               # unit + repository tests; DB integration test is skipped
pnpm lint               # Biome lint + format check
pnpm format             # apply Biome formatting
pnpm prisma:validate    # needs DATABASE_URL (copy .env.example to .env)
pnpm db:migrate         # apply migrations to the database in DATABASE_URL
pnpm test:integration   # needs a running Postgres at DATABASE_URL (native, or docker compose up -d postgres)
```

CI (`.github/workflows/ci.yml`) runs all of the above, including integration tests against Postgres.

## Rules

1. **Build gates** (`docs/roadmap/002_BUILD_GATES.md`): a phase is done only with runnable code, a testable
   workflow, persisted state, error handling, audit trail, human approval where required, and a measurable
   outcome. Documentation alone is not implementation.
2. **Knowledge before generation**: generated assets must trace back to KUSH ATLAS knowledge with sources and
   a confidence level (`content/kush-atlas/standards/`).
3. **Human approval** for anything that spends money, publishes, or changes production state. Never bypass
   the workflow state machine (`WAITING_APPROVAL → READY → RUNNING → COMPLETED`).
4. **Provider independence**: AI models and services sit behind adapters; the core must work without paid
   generative AI (`docs/architecture/006_LOCAL_FIRST.md`, `docs/decisions/ADR-0002-generation-policy.md`).
5. **Arabic-first**: UI copy, RTL layout and Arabic test cases are first-class, not translations added later.
6. **Licenses**: do not copy code from AGPL projects (Kitsu, ArcReel, Arches) into this repository. Ideas and
   data models are fine; MIT/Apache code may be reused with attribution. See `docs/research/similar-projects.md`.
7. Keep TypeScript strict, keep `pnpm typecheck`, `pnpm lint` and `pnpm test` green before committing.
8. Record significant decisions as a new ADR in `docs/decisions/`.

# Seyofi Media OS

<div dir="rtl">

## بالعربية

**Seyofi Studio** استوديو إنتاج بالذكاء الاصطناعي يعمل بالعربية أولاً، مبني على مكتبة معرفة ثقافية موثّقة
(**KUSH ATLAS**) عن السودان وحضارة كوش.

المسار: بريف ← مشروع ← شخصيات بملامح ثابتة مبنية على معرفة موثّقة ← مشاهد ولقطات ← توليد صور وفيديو ←
مراجعة وموافقة بشرية ← تصدير حملة بمقاسات كل منصة.

### الحالة الحالية

المرحلة 0 (التنظيف والتأسيس). الموجود فعلياً: قاعدة البيانات، ومحرك سير العمل مع بوابة موافقة بشرية وسجل
تدقيق وذاكرة، ومحرك Prompt Pack. لا توجد بعد واجهة مستخدم أو API أو توليد صور وفيديو.
الخطة الكاملة: [`docs/roadmap/003_LAUNCH_PLAN.md`](docs/roadmap/003_LAUNCH_PLAN.md).

</div>

## English

**Seyofi Studio** is an Arabic-first AI production studio grounded in **KUSH ATLAS**, a verified cultural
knowledge library about Sudan and the Kingdom of Kush.

Flow: brief → project → consistent characters grounded in verified knowledge → scenes and shots →
image/video generation → human review and approval → campaign export per platform.

### Status

Phase 0 (cleanup and foundation). Working today: database schema, workflow engine with a human approval gate,
audit trail and memory, and the Prompt Pack engine. Not built yet: UI, HTTP API, auth, image/video generation.
See the [launch plan](docs/roadmap/003_LAUNCH_PLAN.md).

## Getting started

Requirements: Node 24+, pnpm 10 (via Corepack), and PostgreSQL 16 for the database
(a native install, or Docker with the included `docker-compose.yml`).

```bash
corepack enable
pnpm install                      # also generates the Prisma client
cp .env.example .env              # then set DATABASE_URL for your Postgres
pnpm typecheck && pnpm lint && pnpm test

# Database (optional for unit tests, required for integration tests)
docker compose up -d postgres     # skip if you run Postgres natively
pnpm db:migrate
pnpm test:integration

# HTTP API (set API_TOKEN in .env, at least 16 characters)
pnpm --filter @seyofi/api dev
```

| Method and path | Purpose |
|---|---|
| `GET /health` | Liveness check (no token) |
| `POST /workspaces` | Create a workspace |
| `POST /workspaces/:id/requests` | Turn a request into a proposal waiting for approval |
| `GET /workspaces/:id/workflows/:workflowId` | Review the proposal |
| `POST /workspaces/:id/workflows/:workflowId/approve` | Approve and execute |

All `/workspaces` routes need `Authorization: Bearer $API_TOKEN`.

## Repository

| Path | Contents |
|---|---|
| `packages/` | `domain`, `database`, `intelligence` (Prompt Pack) |
| `services/` | `intelligence` (intent router), `workflow` (engine), `mcp` (tool catalog) |
| `prisma/` | Database schema and migrations |
| `apps/web/` | Creative workspace UI (Phase 2) |
| `content/kush-atlas/` | KUSH ATLAS knowledge library |
| `docs/` | Architecture, roadmap, decisions (ADRs), research, status |

Documents removed in Phase 0 are preserved in the `archive/pre-phase0` git tag.

## License

Proprietary until decided otherwise; see [ADR-0004](docs/decisions/ADR-0004-license.md).

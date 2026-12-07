# Seyofi Media OS

<div dir="rtl">

## بالعربية

**Seyofi Studio** استوديو إنتاج بالذكاء الاصطناعي يعمل بالعربية أولاً، مبني على مكتبة معرفة ثقافية موثّقة
(**KUSH ATLAS**) عن السودان وحضارة كوش.

المسار: بريف ← مشروع ← شخصيات بملامح ثابتة مبنية على معرفة موثّقة ← مشاهد ولقطات ← توليد صور وفيديو ←
مراجعة وموافقة بشرية ← تصدير حملة بمقاسات كل منصة.

### الحالة الحالية

المرحلة 1 (العمود الفقري). الموجود فعلياً: قاعدة البيانات، وواجهة API بحسابات وصلاحيات، ومحرك سير العمل مع
بوابة موافقة بشرية وسجل تدقيق، وتخزين الملفات محلياً، ومحرك Prompt Pack. لا توجد بعد واجهة مستخدم أو توليد
صور وفيديو أو نشر على الإنترنت.
الخطة الكاملة: [`docs/roadmap/003_LAUNCH_PLAN.md`](docs/roadmap/003_LAUNCH_PLAN.md).

</div>

## English

**Seyofi Studio** is an Arabic-first AI production studio grounded in **KUSH ATLAS**, a verified cultural
knowledge library about Sudan and the Kingdom of Kush.

Flow: brief → project → consistent characters grounded in verified knowledge → scenes and shots →
image/video generation → human review and approval → campaign export per platform.

### Status

Phase 1 (backbone). Working today: database, HTTP API with accounts and roles, workflow engine with a human
approval gate and audit trail, asset storage on local disk, and the Prompt Pack engine. Not built yet: UI,
image/video generation, deployment.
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

# HTTP API (set OLLAMA_MODEL in .env to use a local language model)
pnpm --filter @seyofi/api dev
```

| Method and path | Role | Purpose |
|---|---|---|
| `GET /health` | — | Liveness check |
| `POST /auth/register`, `POST /auth/login` | — | Get a session token (password: 10+ characters) |
| `POST /auth/logout`, `GET /me` | signed in | End the session; list your workspaces |
| `POST /workspaces` | signed in | Create a workspace (you become OWNER) |
| `POST /workspaces/:id/members` | OWNER | Add a member or change a role |
| `POST /workspaces/:id/requests` | EDITOR | Turn a request into a proposal waiting for approval |
| `GET /workspaces/:id/workflows/:workflowId` | VIEWER | Review the proposal |
| `POST /workspaces/:id/workflows/:workflowId/approve` | OWNER | Approve and execute |
| `POST /workspaces/:id/assets` | EDITOR | Upload a file (multipart field `file`, up to 25 MB) |
| `GET /workspaces/:id/assets[/:assetId]` | VIEWER | List or download files |

Send `Authorization: Bearer <token>`. There is no rate limiting yet, so do not expose the API publicly.

## Repository

| Path | Contents |
|---|---|
| `packages/` | `domain`, `database`, `intelligence` (Prompt Pack), `storage` |
| `apps/api/` | HTTP API |
| `services/` | `intelligence` (intent router), `workflow` (engine), `mcp` (tool catalog) |
| `prisma/` | Database schema and migrations |
| `apps/atlas/` | Static English KUSH ATLAS site, [live](https://seyofi.github.io/SeyofiMedia/), with copyable image/video prompts (`pnpm --filter @seyofi/atlas dev`) |
| `apps/web/` | Creative workspace UI (Phase 2) |
| `content/kush-atlas/` | KUSH ATLAS knowledge library |
| `docs/` | Architecture, roadmap, decisions (ADRs), research, status |

Documents removed in Phase 0 are preserved in the `archive/pre-phase0` git tag.

## License

Proprietary until decided otherwise; see [ADR-0004](docs/decisions/ADR-0004-license.md).

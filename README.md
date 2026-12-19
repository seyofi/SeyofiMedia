# SEYOFI MEDIA OS: execution foundation

**Status: early-stage foundation, not a finished product.**

A TypeScript monorepo for a local-first platform that plans and runs AI media production workflows (characters, materials, projects and approvals).

## What exists today

- `packages/` and `services/workflow`: domain model and a workflow approval and execution engine (waiting approval, ready, running, completed)
- `prisma/`: PostgreSQL schema
- `tests/`: unit tests for the workflow lifecycle, intent routing and request execution (run with `pnpm test`)
- Numbered folders (`00_CORE`, `19_MASTER_MATERIAL_LIBRARY`, `20_MASTER_CHARACTER_LIBRARY` and others): the project's standards and planning documents

## Not built yet

- A working web interface (`apps/web` is a specification)
- Production deployment
- n8n integration (planned). A `services/mcp` folder exists but has not been reviewed for this README

## Run the tests

```bash
pnpm install
pnpm test
```
<!-- Re-run before publishing and write the real result here. -->

Licence: none yet (all rights reserved by default).

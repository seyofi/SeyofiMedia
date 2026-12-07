# CURRENT PHASE: Launch Plan Phase 0 — Cleanup & Foundation (In review)

Tracked in [003_LAUNCH_PLAN.md](../roadmap/003_LAUNCH_PLAN.md). Started 2026-12-07 on branch `phase-0/cleanup`.

- Removed deferred governance, virtual-organization and investor docs (preserved in tag `archive/pre-phase0`).
- Moved the KUSH ATLAS library to `content/kush-atlas/` and repaired its markdown.
- Fixed fresh installs (Prisma client generated on install, lockfile, BOMs, LF line endings).
- Added `CLAUDE.md`, README, ADRs (`docs/decisions/`), launch plan, research notes, Biome and CI.

Gate: CI green, including the Postgres integration test.

---

# PREVIOUS PHASE: Phase 1 — First Vertical Slice (Completed, now the baseline)

**Document ID**: CTL-PHASE-0001  
**Phase**: Phase 1 — First Vertical Slice  
**Status**: COMPLETED  
**Approval Gate**: 002_BUILD_GATES verified  

---

## Verified Capabilities

1. **Runnable Implementation**:
   - `services/intelligence`: Intent routing for advertising requests (Arabic and English).
   - `packages/intelligence`: Prompt Pack Engine with provenance and negative constraints.
   - `packages/database`: Transactional repository and Prisma client adapters.
   - `services/workflow`: Semantic workflow proposal creation and approval/execution engine.
2. **Testable Workflow**:
   - Automated unit and repository tests in `tests/advertising-request-execution.test.ts`, `tests/vertical-slice-repository.test.ts`, `tests/workflow-lifecycle.test.ts`.
3. **Persisted State**:
   - Persists `Workspace`, `Project`, `Character`, `Scene`, `Campaign`, `Workflow`, `WorkflowStep`, `MemoryRecord`, `AuditLog`.
4. **Error Handling**:
   - Validates input schemas, enforces non-circular JSON safety, rejects unsupported requests without mutations, rolls back transactions on failure.
5. **Audit Trail**:
   - Records `PROPOSAL_CREATED`, `WORKFLOW_APPROVED`, `WORKFLOW_STARTED`, `STEP_COMPLETED`, and `WORKFLOW_COMPLETED`.
6. **Human Approval Gate**:
   - Workflow proposal starts in `WAITING_APPROVAL` with `requiresApproval: true` on production steps; runs only after explicit approval transition to `READY`.
7. **Measurable Outcome**:
   - Completed workflow produces activated Campaign, validated Prompt Pack, execution audit trail, and persistent Memory record.

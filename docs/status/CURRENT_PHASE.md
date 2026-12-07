# CURRENT PHASE: Launch Plan Phase 1 — Backbone (code complete, awaiting review)

Tracked in [003_LAUNCH_PLAN.md](../roadmap/003_LAUNCH_PLAN.md). Branch `phase-1/api` (includes Phase 0 from `phase-0/cleanup`).

Done: HTTP API, accounts and workspace roles, asset storage on local disk, optional Ollama planner.
Verified locally on PostgreSQL 18: migrations and integration tests, including concurrent approval.

Not done: CI has not run yet (no pull request); the Ollama planner is tested only with simulated responses;
no rate limiting; no S3-compatible storage adapter.

Phase 0 (cleanup, content structure, setup fixes, CI) is complete on the same branch.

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

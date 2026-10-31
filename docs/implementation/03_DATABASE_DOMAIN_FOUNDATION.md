
# 03_DATABASE_DOMAIN_FOUNDATION

## Purpose

This document defines the first persisted vertical slice. It is deliberately small: an advertising request creates a project, character, scene, campaign, workflow, memory record, and audit events. Workflow execution remains gated by human approval.

## Database contract

Prisma is pinned to `6.19.3`. The PostgreSQL datasource is supplied only through `DATABASE_URL`; `.env` is local-only and must never be committed. The schema owns the relational graph and JSON fields hold flexible creative specifications.

The foundation adds two required models:

- `Campaign` makes the documented project-to-campaign relationship queryable.
- `AuditLog` records proposed, approved, started, and completed workflow actions.

## Lifecycle

`WAITING_APPROVAL → READY → RUNNING → COMPLETED`

Invalid state transitions are rejected by the workflow service. The persistence adapter must write an audit record for every accepted lifecycle event.

## Current boundary

This foundation does not call paid generative AI, n8n, or MCP. Those adapters may only receive an approved workflow in a later phase.

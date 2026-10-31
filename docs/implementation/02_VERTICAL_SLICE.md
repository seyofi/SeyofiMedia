# 02_VERTICAL_SLICE

## Goal
Prove that Seyofi can perform a complete semantic production loop without paid generative AI.

## Scenario
User: "Create a short advertising project."

## Required flow
Chat
→ Intent
→ Project
→ Character
→ Scene
→ Workflow
→ Campaign
→ Memory

## Acceptance
- Every object is persisted.
- Relationships are queryable.
- User can review proposed actions.
- Approved actions execute.
- Result is written to Memory.
- Workflow has an audit trail.

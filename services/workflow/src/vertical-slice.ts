import type { WorkflowStatus } from "../../../packages/domain/src/types.js";

const allowedTransitions: Readonly<Record<WorkflowStatus, readonly WorkflowStatus[]>> = {
  DRAFT: ["READY", "WAITING_APPROVAL", "FAILED"],
  READY: ["RUNNING", "FAILED"],
  RUNNING: ["COMPLETED", "FAILED"],
  WAITING_APPROVAL: ["READY", "FAILED"],
  COMPLETED: [],
  FAILED: []
};

export function canTransitionWorkflow(from: WorkflowStatus, to: WorkflowStatus): boolean {
  return allowedTransitions[from].includes(to);
}

export function transitionWorkflow(from: WorkflowStatus, to: WorkflowStatus): WorkflowStatus {
  if (!canTransitionWorkflow(from, to)) {
    throw new Error(`Invalid workflow transition: ${from} -> ${to}`);
  }

  return to;
}

export type WorkflowStatus =
  | "DRAFT"
  | "READY"
  | "RUNNING"
  | "WAITING_APPROVAL"
  | "COMPLETED"
  | "FAILED";

export interface WorkflowContext {
  workspaceId: string;
  projectId?: string;
  initiatedBy: string;
}

export interface WorkflowStep {
  id: string;
  type: string;
  input: Record<string, unknown>;
  requiresApproval?: boolean;
}

export interface SemanticWorkflow {
  id: string;
  name: string;
  intent: string;
  steps: WorkflowStep[];
  status: WorkflowStatus;
}

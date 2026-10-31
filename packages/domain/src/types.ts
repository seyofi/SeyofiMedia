export const projectTypes = ["FILM", "AD", "SOCIAL", "CAMPAIGN", "OTHER"] as const;
export type ProjectType = (typeof projectTypes)[number];

export const workflowStatuses = [
  "DRAFT",
  "READY",
  "RUNNING",
  "WAITING_APPROVAL",
  "COMPLETED",
  "FAILED"
] as const;
export type WorkflowStatus = (typeof workflowStatuses)[number];

export const memoryScopes = ["WORKSPACE", "PROJECT", "CHARACTER", "CAMPAIGN", "SYSTEM"] as const;
export type MemoryScope = (typeof memoryScopes)[number];

export type JsonObject = Record<string, unknown>;

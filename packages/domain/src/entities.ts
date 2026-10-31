import type { JsonObject, MemoryScope, ProjectType, WorkflowStatus } from "./types.js";

export interface Workspace {
  id: string;
  name: string;
}

export interface Project {
  id: string;
  workspaceId: string;
  name: string;
  type: ProjectType;
  status: string;
}

export interface Character {
  id: string;
  projectId: string;
  name: string;
  canonVersion: number;
  identity: JsonObject;
  visualDNA: JsonObject;
}

export interface Scene {
  id: string;
  projectId: string;
  name: string;
  order: number;
}

export interface Shot {
  id: string;
  sceneId: string;
  order: number;
  specification: JsonObject;
}

export interface MemoryRecord {
  id: string;
  workspaceId: string;
  scope: MemoryScope;
  content: string;
  source?: string;
}

export interface Campaign {
  id: string;
  projectId: string;
  name: string;
  objective: string;
  status: string;
}

export interface Workflow {
  id: string;
  workspaceId: string;
  projectId?: string;
  name: string;
  intent: string;
  status: WorkflowStatus;
}

export interface AuditLog {
  id: string;
  workspaceId: string;
  workflowId?: string;
  actor: string;
  action: string;
  entityType: string;
  entityId: string;
  payload?: JsonObject;
}

import type {
  VerticalSliceDatabase,
  WorkflowStepRecord
} from "../../packages/database/src/vertical-slice-repository.js";

export function createDatabase(workspaceExists = true) {
  const calls: Array<{ model: string; data: Record<string, unknown> }> = [];
  const state: Record<string, Map<string, Record<string, unknown>>> = {
    workspace: new Map(),
    project: new Map(),
    character: new Map(),
    scene: new Map(),
    campaign: new Map(),
    workflow: new Map(),
    workflowStep: new Map(),
    memoryRecord: new Map(),
    auditLog: new Map()
  };

  let idCounter = 0;

  const delegate = (model: string) => ({
    create: async ({ data }: { data: Record<string, unknown> }) => {
      calls.push({ model, data });
      idCounter += 1;
      const id = `${model}-${idCounter}`;
      const record = { id, ...data };
      state[model]?.set(id, record);
      return { id };
    }
  });

  const database: VerticalSliceDatabase = {
    workspace: {
      findFirst: async ({ where }: { where: { id: string } }) =>
        workspaceExists ? { id: where.id } : null
    },
    project: delegate("project"),
    character: delegate("character"),
    scene: delegate("scene"),
    campaign: {
      ...delegate("campaign"),
      update: async ({ where, data }: { where: { id: string }; data: Record<string, unknown> }) => {
        calls.push({ model: "campaign.update", data: { where, ...data } });
        const existing = state.campaign.get(where.id);
        if (existing) {
          Object.assign(existing, data);
        }
        return { id: where.id };
      }
    },
    workflow: {
      ...delegate("workflow"),
      findUnique: async ({ where }: { where: { id: string } }) => {
        const wf = state.workflow.get(where.id);
        if (!wf) return null;
        const steps = Array.from(state.workflowStep.values()).filter(
          (s) => s.workflowId === where.id
        );
        return {
          id: wf.id as string,
          workspaceId: wf.workspaceId as string,
          projectId: (wf.projectId as string) ?? null,
          name: wf.name as string,
          intent: wf.intent as string,
          status: wf.status as string,
          steps: steps as unknown as WorkflowStepRecord[]
        };
      },
      update: async ({ where, data }: { where: { id: string }; data: Record<string, unknown> }) => {
        calls.push({ model: "workflow.update", data: { where, ...data } });
        const existing = state.workflow.get(where.id);
        if (existing) {
          Object.assign(existing, data);
        }
        return { id: where.id };
      }
    },
    workflowStep: delegate("workflowStep"),
    memoryRecord: delegate("memoryRecord"),
    auditLog: delegate("auditLog"),
    $transaction: async <T>(operation: (transaction: VerticalSliceDatabase) => Promise<T>) =>
      operation(database)
  };

  return { database, calls, state };
}

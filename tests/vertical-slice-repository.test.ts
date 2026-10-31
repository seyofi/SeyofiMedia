import { describe, expect, it } from "vitest";
import {
  createAdvertisingProposal,
  type VerticalSliceDatabase
} from "../packages/database/src/vertical-slice-repository.js";

function createRecordingDatabase(workspaceExists = true) {
  const calls: Array<{ model: string; data: Record<string, unknown> }> = [];
  let nextId = 0;

  const delegate = (model: string) => ({
    create: async ({ data }: { data: Record<string, unknown> }) => {
      calls.push({ model, data });
      nextId += 1;
      return { id: `${model}-${nextId}` };
    }
  });

  const database = {
    workspace: {
      findFirst: async ({ where }: { where: { id: string } }) => {
        calls.push({ model: "workspace.findFirst", data: where });
        return workspaceExists ? { id: where.id } : null;
      }
    },
    project: delegate("project"),
    character: delegate("character"),
    scene: delegate("scene"),
    campaign: delegate("campaign"),
    workflow: delegate("workflow"),
    workflowStep: delegate("workflowStep"),
    memoryRecord: delegate("memoryRecord"),
    auditLog: delegate("auditLog"),
    $transaction: async <T>(
      operation: (transaction: VerticalSliceDatabase) => Promise<T>
    ) => operation(database as VerticalSliceDatabase)
  };

  return { database: database as VerticalSliceDatabase, calls };
}

describe("createAdvertisingProposal", () => {
  it("persists the proposal and waits for approval", async () => {
    const { database, calls } = createRecordingDatabase();

    const proposal = await createAdvertisingProposal(database, {
      workspaceId: "workspace-1",
      projectName: "Launch film",
      characterName: "Lead",
      sceneName: "Opening",
      campaignName: "Launch",
      actor: "user-1"
    });

    expect(proposal.workspaceId).toBe("workspace-1");
    expect(proposal.workflowId).toMatch(/^workflow-/);
    expect(calls.map((call) => call.model)).toEqual([
      "workspace.findFirst",
      "project",
      "character",
      "scene",
      "campaign",
      "workflow",
      "workflowStep",
      "workflowStep",
      "memoryRecord",
      "auditLog"
    ]);
    expect(calls.find((call) => call.model === "workflow")?.data.status)
      .toBe("WAITING_APPROVAL");
    expect(calls.find((call) => call.model === "auditLog")?.data.action)
      .toBe("PROPOSAL_CREATED");
  });

  it("does not create records if the workspace does not exist", async () => {
    const { database, calls } = createRecordingDatabase(false);

    await expect(
      createAdvertisingProposal(database, {
        workspaceId: "missing-workspace",
        projectName: "Launch film",
        characterName: "Lead",
        sceneName: "Opening",
        campaignName: "Launch",
        actor: "user-1"
      })
    ).rejects.toThrow("Workspace not found");

    expect(calls.map((call) => call.model)).toEqual(["workspace.findFirst"]);
  });
});

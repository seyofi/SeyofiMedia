import { describe, expect, it } from "vitest";
import {
  approveAndExecuteAdvertisingWorkflow,
  executeAdvertisingRequest
} from "../services/workflow/src/execute-advertising-request.js";
import type {
  VerticalSliceDatabase
} from "../packages/database/src/vertical-slice-repository.js";

function createDatabase(workspaceExists = true) {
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
      update: async ({
        where,
        data
      }: {
        where: { id: string };
        data: Record<string, unknown>;
      }) => {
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
          steps: steps as any
        };
      },
      update: async ({
        where,
        data
      }: {
        where: { id: string };
        data: Record<string, unknown>;
      }) => {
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
    $transaction: async <T>(
      operation: (transaction: VerticalSliceDatabase) => Promise<T>
    ) => operation(database)
  };

  return { database, calls, state };
}

describe("executeAdvertisingRequest", () => {
  it("recognizes an Arabic request and persists a proposal awaiting approval", async () => {
    const { database, calls } = createDatabase();

    const result = await executeAdvertisingRequest(
      database,
      {
        message: "أنشئ إعلانًا لمنتج جديد",
        context: { workspaceId: "workspace-1" }
      },
      "test-user"
    );

    expect(result.status).toBe("CREATED_PENDING_APPROVAL");

    if (result.status !== "CREATED_PENDING_APPROVAL") {
      throw new Error("Expected a saved advertising proposal.");
    }

    expect(result.workspaceId).toBe("workspace-1");
    expect(result.projectId).toBeTruthy();
    expect(result.workflowId).toBeTruthy();
    expect(result.campaignId).toBeTruthy();
    expect(calls.find((call) => call.model === "workflow")?.data.status)
      .toBe("WAITING_APPROVAL");
    expect(calls.filter((call) => call.model === "workflowStep")).toHaveLength(2);
  });

  it("does not write records for an unsupported request", async () => {
    const { database, calls } = createDatabase();

    const result = await executeAdvertisingRequest(database, {
      message: "Explain how artificial intelligence works",
      context: { workspaceId: "workspace-1" }
    });

    expect(result.status).toBe("NOT_SUPPORTED");
    expect(calls).toHaveLength(0);
  });

  it("passes the advertising prompt pack to production and keeps approval required", async () => {
    const { database, calls } = createDatabase();

    const advertising = {
      projectName: "Laini Campaign",
      productDescription: "Heated hair straightening brush with adjustable temperatures.",
      characterName: "Campaign Model",
      characterIdentity: { role: "Product demonstrator" },
      characterVisualDNA: { referenceStatus: "User supplied" },
      sceneDescription: "A clean studio product demonstration.",
      shotDescription: "Medium shot showing the model and product.",
      artStyle: "Photorealistic commercial photography",
      camera: "Eye-level camera",
      lighting: "Soft studio lighting",
      negativeConstraints: ["Do not add unsupported product features."]
    };

    const result = await executeAdvertisingRequest(
      database,
      {
        message: "أنشئ إعلانًا لمنتج جديد",
        context: { workspaceId: "workspace-1" },
        advertising
      },
      "test-user"
    );

    expect(result.status).toBe("CREATED_PENDING_APPROVAL");

    const productionStep = calls.find(
      (call) =>
        call.model === "workflowStep" &&
        call.data.type === "RUN_PRODUCTION"
    );

    expect(productionStep).toBeDefined();
    expect(productionStep?.data.requiresApproval).toBe(true);

    const stepInput = productionStep?.data.input as
      | Record<string, unknown>
      | undefined;
    const promptPack = stepInput?.promptPack as
      | Record<string, unknown>
      | undefined;

    expect(promptPack).toBeDefined();
    expect(promptPack?.schemaVersion).toBe("1.0.0");
    expect(promptPack?.artStyle).toBe(advertising.artStyle);
    expect(promptPack?.generationPrompt).toContain(
      advertising.productDescription
    );
    expect(promptPack?.provenance).toEqual({
      generatedBy: "seyofi-prompt-pack-engine",
      identityInvented: false
    });

    expect(
      calls.find((call) => call.model === "workflow")?.data.status
    ).toBe("WAITING_APPROVAL");
  });

  it("rejects invalid structured advertising data before writing records", async () => {
    const { database, calls } = createDatabase();

    await expect(
      executeAdvertisingRequest(database, {
        message: "أنشئ إعلانًا لمنتج جديد",
        context: { workspaceId: "workspace-1" },
        advertising: {
          projectName: "Laini Campaign",
          productDescription: " ",
          characterName: "Campaign Model",
          characterIdentity: { role: "Product demonstrator" },
          characterVisualDNA: { referenceStatus: "User supplied" },
          sceneDescription: "A studio",
          shotDescription: "Medium shot",
          artStyle: "Photorealistic"
        }
      })
    ).rejects.toThrow("A product description is required.");

    expect(calls).toHaveLength(0);
  });
});

describe("approveAndExecuteAdvertisingWorkflow", () => {
  it("approves and executes the proposed workflow with complete audit trail and memory update", async () => {
    const { database, state } = createDatabase();

    const proposal = await executeAdvertisingRequest(
      database,
      {
        message: "أنشئ إعلانًا لمنتج جديد",
        context: { workspaceId: "workspace-1" },
        advertising: {
          projectName: "Kush Perfume",
          productDescription: "Luxurious aromatic perfume.",
          characterName: "Amina",
          characterIdentity: { role: "Protagonist" },
          characterVisualDNA: { style: "Regal" },
          sceneDescription: "Palace courtyard",
          shotDescription: "Close-up of bottle",
          artStyle: "Photorealistic"
        }
      },
      "creative-director"
    );

    if (proposal.status !== "CREATED_PENDING_APPROVAL") {
      throw new Error("Expected proposal to be created");
    }

    const executionResult = await approveAndExecuteAdvertisingWorkflow(database, {
      workspaceId: proposal.workspaceId,
      workflowId: proposal.workflowId,
      actor: "creative-director"
    });

    expect(executionResult.status).toBe("COMPLETED");
    expect(executionResult.workflowId).toBe(proposal.workflowId);
    expect(executionResult.stepsExecuted).toBe(2);
    expect(executionResult.auditLogsRecorded).toBe(5);

    // Verify workflow status was updated to COMPLETED
    const workflow = state.workflow.get(proposal.workflowId);
    expect(workflow?.status).toBe("COMPLETED");

    // Verify campaign status was activated
    const campaign = state.campaign.get(proposal.campaignId);
    expect(campaign?.status).toBe("ACTIVE");

    // Verify audit trail
    const auditLogs = Array.from(state.auditLog.values());
    const auditActions = auditLogs.map((log) => log.action);
    expect(auditActions).toContain("PROPOSAL_CREATED");
    expect(auditActions).toContain("WORKFLOW_APPROVED");
    expect(auditActions).toContain("WORKFLOW_STARTED");
    expect(auditActions).toContain("STEP_COMPLETED");
    expect(auditActions).toContain("WORKFLOW_COMPLETED");

    // Verify completion memory record was recorded
    const memories = Array.from(state.memoryRecord.values());
    expect(memories).toHaveLength(2); // 1 from creation, 1 from completion
    const completionMemory = memories.find((m) =>
      (m.content as string).includes("completed: Kush Perfume production")
    );
    expect(completionMemory).toBeDefined();
    expect(completionMemory?.source).toBe("workflow-engine");
  });

  it("rejects approval for non-existent workflow", async () => {
    const { database } = createDatabase();

    await expect(
      approveAndExecuteAdvertisingWorkflow(database, {
        workspaceId: "workspace-1",
        workflowId: "non-existent-wf",
        actor: "user"
      })
    ).rejects.toThrow("Workflow not found: non-existent-wf");
  });

  it("rejects approval if workspace does not match", async () => {
    const { database } = createDatabase();

    const proposal = await executeAdvertisingRequest(
      database,
      {
        message: "أنشئ إعلانًا لمنتج جديد",
        context: { workspaceId: "workspace-1" }
      },
      "user"
    );

    if (proposal.status !== "CREATED_PENDING_APPROVAL") {
      throw new Error("Expected proposal");
    }

    await expect(
      approveAndExecuteAdvertisingWorkflow(database, {
        workspaceId: "wrong-workspace",
        workflowId: proposal.workflowId,
        actor: "user"
      })
    ).rejects.toThrow("Workflow does not belong to workspace: wrong-workspace");
  });

  it("rejects approving an already completed workflow", async () => {
    const { database, state } = createDatabase();

    const proposal = await executeAdvertisingRequest(
      database,
      {
        message: "أنشئ إعلانًا لمنتج جديد",
        context: { workspaceId: "workspace-1" }
      },
      "user"
    );

    if (proposal.status !== "CREATED_PENDING_APPROVAL") {
      throw new Error("Expected proposal");
    }

    // Mark workflow COMPLETED manually in state
    const wf = state.workflow.get(proposal.workflowId);
    if (wf) {
      wf.status = "COMPLETED";
    }

    await expect(
      approveAndExecuteAdvertisingWorkflow(database, {
        workspaceId: "workspace-1",
        workflowId: proposal.workflowId,
        actor: "user"
      })
    ).rejects.toThrow("Invalid workflow transition: COMPLETED -> READY");
  });
});

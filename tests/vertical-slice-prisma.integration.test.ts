import { randomUUID } from "node:crypto";
import { afterAll, describe, expect, it } from "vitest";
import { prisma } from "../packages/database/src/client.js";
import { createVerticalSlicePrismaDatabase } from "../packages/database/src/vertical-slice-prisma-adapter.js";
import { createAdvertisingProposal } from "../packages/database/src/vertical-slice-repository.js";

const enabled = process.env.RUN_DB_INTEGRATION_TESTS === "1";
const describeIntegration = enabled ? describe : describe.skip;

describeIntegration("Prisma vertical-slice integration", () => {
  const workspaceName = `SMOS integration ${randomUUID()}`;
  let workspaceId: string | undefined;

  afterAll(async () => {
    if (workspaceId) {
      const workspace = await prisma.workspace.findUnique({
        where: { id: workspaceId },
        select: { id: true, name: true }
      });

      // Delete only the exact test workspace created by this test.
      if (workspace?.name === workspaceName) {
        await prisma.workspace.delete({ where: { id: workspaceId } });
      }
    }

    await prisma.$disconnect();
  });

  it("persists a complete advertising proposal and related records", async () => {
    const workspace = await prisma.workspace.create({
      data: { name: workspaceName },
      select: { id: true }
    });
    workspaceId = workspace.id;

    const result = await createAdvertisingProposal(
      createVerticalSlicePrismaDatabase(),
      {
        workspaceId,
        projectName: "SMOS integration proposal",
        characterName: "Integration character",
        sceneName: "Integration scene",
        campaignName: "Integration campaign",
        actor: "integration-test",
        characterIdentity: { role: "test", version: 1 },
        characterVisualDNA: { palette: "test-only" },
        promptPack: {
          schemaVersion: "1.0.0",
          artStyle: "Photorealistic integration-test style",
          generationPrompt: "Integration test prompt for a product demonstration.",
          provenance: {
            generatedBy: "seyofi-prompt-pack-engine",
            identityInvented: false
          }
        }
      }
    );

    const project = await prisma.project.findUnique({
      where: { id: result.projectId },
      include: {
        characters: true,
        scenes: true,
        campaigns: true
      }
    });

    const workflow = await prisma.workflow.findUnique({
      where: { id: result.workflowId },
      include: {
        steps: { orderBy: { order: "asc" } }
      }
    });

    const auditLogs = await prisma.auditLog.findMany({
      where: { workspaceId, workflowId: result.workflowId }
    });

    const memories = await prisma.memoryRecord.findMany({
      where: { workspaceId, source: "vertical-slice" }
    });

    expect(result.workspaceId).toBe(workspaceId);
    expect(project).not.toBeNull();
    expect(project?.characters).toHaveLength(1);
    expect(project?.scenes).toHaveLength(1);
    expect(project?.campaigns).toHaveLength(1);
    expect(workflow?.status).toBe("WAITING_APPROVAL");
    expect(workflow?.steps).toHaveLength(2);
    expect(workflow?.steps.map((step) => step.order)).toEqual([1, 2]);

    const productionStep = workflow?.steps.find(
      (step) => step.type === "RUN_PRODUCTION"
    );

    expect(productionStep).toBeDefined();
    expect(productionStep?.requiresApproval).toBe(true);

    const stepInput = productionStep?.input as
      | Record<string, unknown>
      | undefined;
    const promptPack = stepInput?.promptPack as
      | Record<string, unknown>
      | undefined;

    expect(promptPack).toBeDefined();
    expect(promptPack?.schemaVersion).toBe("1.0.0");
    expect(promptPack?.artStyle).toBe(
      "Photorealistic integration-test style"
    );
    expect(promptPack?.generationPrompt).toBe(
      "Integration test prompt for a product demonstration."
    );
    expect(promptPack?.provenance).toEqual({
      generatedBy: "seyofi-prompt-pack-engine",
      identityInvented: false
    });
    expect(auditLogs).toHaveLength(1);
    expect(auditLogs[0]?.action).toBe("PROPOSAL_CREATED");
    expect(memories).toHaveLength(1);
  });

  it("rolls back proposal records when a later operation fails", async () => {
    if (!workspaceId) {
      throw new Error("The first integration test must create the test workspace.");
    }

    const before = await prisma.project.count({ where: { workspaceId } });

    const failingDatabase = createVerticalSlicePrismaDatabase(prisma, {
      beforeAuditLogCreate: () => {
        throw new Error("Intentional integration rollback test");
      }
    });

    await expect(
      createAdvertisingProposal(failingDatabase, {
        workspaceId,
        projectName: "Must roll back",
        characterName: "Rollback character",
        sceneName: "Rollback scene",
        campaignName: "Rollback campaign",
        actor: "integration-test"
      })
    ).rejects.toThrow("Intentional integration rollback test");


    const after = await prisma.project.count({ where: { workspaceId } });
    expect(after).toBe(before);

    const rollbackProject = await prisma.project.findFirst({
      where: { workspaceId, name: "Must roll back" }
    });
    expect(rollbackProject).toBeNull();
  });
});

if (!enabled) {
  console.info(
    "Prisma integration tests skipped. Set RUN_DB_INTEGRATION_TESTS=1 to enable them."
  );
}




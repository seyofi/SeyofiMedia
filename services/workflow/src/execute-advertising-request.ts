import {
  createAdvertisingProposal,
  getWorkflowWithSteps,
  updateCampaignStatus,
  updateWorkflowStatus,
  type VerticalSliceDatabase
} from "../../../packages/database/src/vertical-slice-repository.js";
import type { WorkflowStatus } from "../../../packages/domain/src/types.js";
import type { IntentRequest, Planner } from "../../intelligence/src/contracts.js";
import { createIntentPlan } from "../../intelligence/src/intent-router.js";
import { buildAdvertisingPromptPack } from "./advertising-prompt-pack.js";
import { transitionWorkflow } from "./vertical-slice.js";

export type AdvertisingRequestExecutionResult =
  | {
      status: "NOT_SUPPORTED";
      intent: "GENERAL_QUERY";
      rationale: string;
    }
  | {
      status: "CREATED_PENDING_APPROVAL";
      intent: "CREATE_PROJECT";
      rationale: string;
      workspaceId: string;
      projectId: string;
      workflowId: string;
      campaignId: string;
    };

export interface ApproveAndExecuteWorkflowInput {
  workspaceId: string;
  workflowId: string;
  actor?: string;
}

export interface ApproveAndExecuteWorkflowResult {
  status: "COMPLETED";
  workflowId: string;
  workspaceId: string;
  projectId?: string;
  campaignId?: string;
  stepsExecuted: number;
  auditLogsRecorded: number;
}

export async function executeAdvertisingRequest(
  database: VerticalSliceDatabase,
  request: IntentRequest,
  actor = "user",
  planner: Planner = createIntentPlan
): Promise<AdvertisingRequestExecutionResult> {
  const plan = await planner(request);

  if (plan.intent !== "CREATE_PROJECT") {
    return {
      status: "NOT_SUPPORTED",
      intent: "GENERAL_QUERY",
      rationale: plan.rationale
    };
  }

  const plannedName = plan.actions.find((a) => a.type === "CREATE_PROJECT")?.payload.name;
  const message = typeof plannedName === "string" ? plannedName : request.message.trim();
  const advertising = request.advertising;

  // Validate structured advertising data before creating any database records.
  const promptPack = advertising ? buildAdvertisingPromptPack(advertising) : undefined;

  const proposal = await createAdvertisingProposal(database, {
    workspaceId: request.context.workspaceId,
    projectName: advertising?.projectName ?? message,
    characterName: advertising?.characterName ?? "Campaign subject",
    sceneName: "Scene 1",
    campaignName: advertising?.projectName ?? message,
    actor,
    ...(advertising
      ? {
          characterIdentity: advertising.characterIdentity,
          characterVisualDNA: advertising.characterVisualDNA
        }
      : {}),
    ...(promptPack
      ? { promptPack: JSON.parse(JSON.stringify(promptPack)) as Record<string, unknown> }
      : {})
  });

  return {
    status: "CREATED_PENDING_APPROVAL",
    intent: "CREATE_PROJECT",
    rationale: plan.rationale,
    ...proposal
  };
}

export async function approveAndExecuteAdvertisingWorkflow(
  database: VerticalSliceDatabase,
  input: ApproveAndExecuteWorkflowInput
): Promise<ApproveAndExecuteWorkflowResult> {
  const actor = input.actor ?? "user";

  return database.$transaction(async (tx) => {
    const workflow = await getWorkflowWithSteps(tx, input.workflowId);

    if (!workflow) {
      throw new Error(`Workflow not found: ${input.workflowId}`);
    }

    if (workflow.workspaceId !== input.workspaceId) {
      throw new Error(`Workflow does not belong to workspace: ${input.workspaceId}`);
    }

    // Step 1: Transition to READY upon approval
    const readyStatus = transitionWorkflow(workflow.status as WorkflowStatus, "READY");
    await updateWorkflowStatus(tx, workflow.id, readyStatus);

    await tx.auditLog.create({
      data: {
        workspaceId: input.workspaceId,
        workflowId: workflow.id,
        actor,
        action: "WORKFLOW_APPROVED",
        entityType: "Workflow",
        entityId: workflow.id,
        payload: {
          previousStatus: workflow.status,
          newStatus: readyStatus
        }
      }
    });

    // Step 2: Transition to RUNNING
    const runningStatus = transitionWorkflow(readyStatus, "RUNNING");
    await updateWorkflowStatus(tx, workflow.id, runningStatus);

    await tx.auditLog.create({
      data: {
        workspaceId: input.workspaceId,
        workflowId: workflow.id,
        actor,
        action: "WORKFLOW_STARTED",
        entityType: "Workflow",
        entityId: workflow.id,
        payload: {
          previousStatus: readyStatus,
          newStatus: runningStatus
        }
      }
    });

    // Step 3: Execute steps in order
    const steps = (workflow.steps ?? []).slice().sort((a, b) => a.order - b.order);
    let campaignId: string | undefined;

    for (const step of steps) {
      if (step.type === "CREATE_CAMPAIGN") {
        campaignId = typeof step.input?.campaignId === "string" ? step.input.campaignId : undefined;

        if (campaignId) {
          await updateCampaignStatus(tx, campaignId, "ACTIVE");
        }

        await tx.auditLog.create({
          data: {
            workspaceId: input.workspaceId,
            workflowId: workflow.id,
            actor,
            action: "STEP_COMPLETED",
            entityType: "WorkflowStep",
            entityId: step.id,
            payload: {
              stepType: step.type,
              order: step.order,
              campaignId,
              campaignStatus: "ACTIVE"
            }
          }
        });
      } else if (step.type === "RUN_PRODUCTION") {
        await tx.auditLog.create({
          data: {
            workspaceId: input.workspaceId,
            workflowId: workflow.id,
            actor,
            action: "STEP_COMPLETED",
            entityType: "WorkflowStep",
            entityId: step.id,
            payload: {
              stepType: step.type,
              order: step.order,
              sceneId: step.input?.sceneId,
              characterId: step.input?.characterId,
              promptPackVerified: Boolean(step.input?.promptPack),
              productionStatus: "READY_FOR_GENERATION"
            }
          }
        });
      } else {
        await tx.auditLog.create({
          data: {
            workspaceId: input.workspaceId,
            workflowId: workflow.id,
            actor,
            action: "STEP_COMPLETED",
            entityType: "WorkflowStep",
            entityId: step.id,
            payload: {
              stepType: step.type,
              order: step.order
            }
          }
        });
      }
    }

    // Step 4: Transition to COMPLETED
    const completedStatus = transitionWorkflow(runningStatus, "COMPLETED");
    await updateWorkflowStatus(tx, workflow.id, completedStatus);

    await tx.auditLog.create({
      data: {
        workspaceId: input.workspaceId,
        workflowId: workflow.id,
        actor,
        action: "WORKFLOW_COMPLETED",
        entityType: "Workflow",
        entityId: workflow.id,
        payload: {
          stepsExecuted: steps.length
        }
      }
    });

    // Step 5: Write execution completion result to Memory
    await tx.memoryRecord.create({
      data: {
        workspaceId: input.workspaceId,
        scope: "PROJECT",
        content: `Advertising workflow completed: ${workflow.name}. All ${steps.length} steps executed successfully.`,
        source: "workflow-engine"
      }
    });

    return {
      status: "COMPLETED",
      workflowId: workflow.id,
      workspaceId: input.workspaceId,
      projectId: workflow.projectId ?? undefined,
      campaignId,
      stepsExecuted: steps.length,
      auditLogsRecorded: steps.length + 3
    };
  });
}

/**
 * Production entry point backed by the real Prisma database adapter.
 */
export async function executeAdvertisingRequestWithPrisma(
  request: IntentRequest,
  actor = "user"
): Promise<AdvertisingRequestExecutionResult> {
  const { createVerticalSlicePrismaDatabase } = await import(
    "../../../packages/database/src/vertical-slice-prisma-adapter.js"
  );

  return executeAdvertisingRequest(createVerticalSlicePrismaDatabase(), request, actor);
}

/**
 * Production approval and execution entry point backed by Prisma.
 */
export async function approveAndExecuteAdvertisingWorkflowWithPrisma(
  input: ApproveAndExecuteWorkflowInput
): Promise<ApproveAndExecuteWorkflowResult> {
  const { createVerticalSlicePrismaDatabase } = await import(
    "../../../packages/database/src/vertical-slice-prisma-adapter.js"
  );

  return approveAndExecuteAdvertisingWorkflow(createVerticalSlicePrismaDatabase(), input);
}

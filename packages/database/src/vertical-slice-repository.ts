import type { JsonObject } from "../../domain/src/types.js";

type CreatedRecord = { id: string };
type CreateDelegate = {
  create(args: { data: Record<string, unknown> }): Promise<CreatedRecord>;
};

export interface WorkflowStepRecord {
  id: string;
  workflowId: string;
  type: string;
  input: JsonObject;
  requiresApproval: boolean;
  order: number;
}

export interface WorkflowRecord {
  id: string;
  workspaceId: string;
  projectId?: string | null;
  name: string;
  intent: string;
  status: string;
  steps?: WorkflowStepRecord[];
}

export interface VerticalSliceDatabase {
  workspace: {
    findFirst(args: { where: { id: string } }): Promise<CreatedRecord | null>;
  };
  project: CreateDelegate;
  character: CreateDelegate;
  scene: CreateDelegate;
  campaign: {
    create(args: { data: Record<string, unknown> }): Promise<CreatedRecord>;
    update?(args: {
      where: { id: string };
      data: Record<string, unknown>;
    }): Promise<CreatedRecord>;
  };
  workflow: {
    create(args: { data: Record<string, unknown> }): Promise<CreatedRecord>;
    findUnique?(args: {
      where: { id: string };
      include?: { steps?: boolean | { orderBy?: { order: "asc" | "desc" } } };
    }): Promise<WorkflowRecord | null>;
    update?(args: {
      where: { id: string };
      data: Record<string, unknown>;
    }): Promise<CreatedRecord>;
  };
  workflowStep: CreateDelegate;
  memoryRecord: CreateDelegate;
  auditLog: CreateDelegate;
  $transaction<T>(operation: (database: VerticalSliceDatabase) => Promise<T>): Promise<T>;
}

export async function getWorkflowWithSteps(
  database: VerticalSliceDatabase,
  workflowId: string
): Promise<WorkflowRecord | null> {
  if (database.workflow.findUnique) {
    return database.workflow.findUnique({
      where: { id: workflowId },
      include: { steps: { orderBy: { order: "asc" } } }
    });
  }

  return null;
}

export async function updateWorkflowStatus(
  database: VerticalSliceDatabase,
  workflowId: string,
  status: string
): Promise<CreatedRecord> {
  if (!database.workflow.update) {
    throw new Error("Database adapter does not support workflow.update");
  }

  return database.workflow.update({
    where: { id: workflowId },
    data: { status }
  });
}

export async function updateCampaignStatus(
  database: VerticalSliceDatabase,
  campaignId: string,
  status: string
): Promise<CreatedRecord> {
  if (!database.campaign.update) {
    throw new Error("Database adapter does not support campaign.update");
  }

  return database.campaign.update({
    where: { id: campaignId },
    data: { status }
  });
}

export interface AdvertisingProposalInput {
  workspaceId: string;
  projectName: string;
  characterName: string;
  sceneName: string;
  campaignName: string;
  actor: string;
  characterIdentity?: JsonObject;
  characterVisualDNA?: JsonObject;
  promptPack?: JsonObject;
}

export interface AdvertisingProposal {
  workspaceId: string;
  projectId: string;
  workflowId: string;
  campaignId: string;
}

export async function createAdvertisingProposal(
  database: VerticalSliceDatabase,
  input: AdvertisingProposalInput
): Promise<AdvertisingProposal> {
  if (!input.workspaceId.trim()) {
    throw new Error("A workspaceId is required.");
  }

  return database.$transaction(async (tx) => {
    const workspace = await tx.workspace.findFirst({
      where: { id: input.workspaceId }
    });

    if (!workspace) {
      throw new Error(`Workspace not found: ${input.workspaceId}`);
    }

    const project = await tx.project.create({
      data: {
        workspaceId: workspace.id,
        name: input.projectName,
        type: "AD",
        status: "ACTIVE"
      }
    });

    const character = await tx.character.create({
      data: {
        projectId: project.id,
        name: input.characterName,
        identity: input.characterIdentity ?? {},
        visualDNA: input.characterVisualDNA ?? {}
      }
    });

    const scene = await tx.scene.create({
      data: {
        projectId: project.id,
        name: input.sceneName,
        order: 1
      }
    });

    const campaign = await tx.campaign.create({
      data: {
        projectId: project.id,
        name: input.campaignName,
        objective: "advertising",
        status: "DRAFT"
      }
    });

    const workflow = await tx.workflow.create({
      data: {
        workspaceId: workspace.id,
        projectId: project.id,
        name: `${input.projectName} production`,
        intent: "advertising-production",
        status: "WAITING_APPROVAL"
      }
    });

    await tx.workflowStep.create({
      data: {
        workflowId: workflow.id,
        type: "CREATE_CAMPAIGN",
        input: { campaignId: campaign.id },
        requiresApproval: true,
        order: 1
      }
    });

    await tx.workflowStep.create({
      data: {
        workflowId: workflow.id,
        type: "RUN_PRODUCTION",
        input: {
          sceneId: scene.id,
          characterId: character.id,
          ...(input.promptPack ? { promptPack: input.promptPack } : {})
        },
        requiresApproval: true,
        order: 2
      }
    });

    await tx.memoryRecord.create({
      data: {
        workspaceId: workspace.id,
        scope: "PROJECT",
        content: `Advertising proposal created: ${input.projectName}`,
        source: "vertical-slice"
      }
    });

    await tx.auditLog.create({
      data: {
        workspaceId: workspace.id,
        workflowId: workflow.id,
        actor: input.actor,
        action: "PROPOSAL_CREATED",
        entityType: "Workflow",
        entityId: workflow.id,
        payload: {
          projectId: project.id,
          campaignId: campaign.id
        }
      }
    });

    return {
      workspaceId: workspace.id,
      projectId: project.id,
      workflowId: workflow.id,
      campaignId: campaign.id
    };
  });
}

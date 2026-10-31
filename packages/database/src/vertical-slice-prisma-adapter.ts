import { Prisma, PrismaClient } from "@prisma/client";
import { prisma } from "./client.js";
import type {
  VerticalSliceDatabase,
  WorkflowRecord
} from "./vertical-slice-repository.js";

type Data = Record<string, unknown>;

function requiredString(data: Data, key: string): string {
  const value = data[key];

  if (typeof value !== "string" || !value.trim()) {
    throw new Error(`Invalid or missing string field: ${key}`);
  }

  return value;
}

function requiredNumber(data: Data, key: string): number {
  const value = data[key];

  if (typeof value !== "number" || !Number.isInteger(value)) {
    throw new Error(`Invalid or missing integer field: ${key}`);
  }

  return value;
}

function requiredBoolean(data: Data, key: string): boolean {
  const value = data[key];

  if (typeof value !== "boolean") {
    throw new Error(`Invalid or missing boolean field: ${key}`);
  }

  return value;
}

function enumValue<const T extends readonly string[]>(
  value: string,
  allowed: T,
  field: string
): T[number] {
  if (!(allowed as readonly string[]).includes(value)) {
    throw new Error(`Invalid value for ${field}: ${value}`);
  }

  return value as T[number];
}

function requiredJsonObject(
  data: Data,
  key: string
): Prisma.InputJsonObject {
  const value = data[key];

  if (
    value === null ||
    typeof value !== "object" ||
    Array.isArray(value)
  ) {
    throw new Error(`Invalid JSON object field: ${key}`);
  }

  const seen = new Set<object>();

  function validate(value: unknown, path: string): void {
    if (
      value === null ||
      typeof value === "string" ||
      typeof value === "boolean"
    ) {
      return;
    }

    if (typeof value === "number") {
      if (!Number.isFinite(value)) {
        throw new Error(`Non-finite JSON number at ${path}`);
      }
      return;
    }

    if (typeof value !== "object") {
      throw new Error(`Unsupported JSON value at ${path}`);
    }

    if (seen.has(value)) {
      throw new Error(`Circular JSON value at ${path}`);
    }

    seen.add(value);

    if (Array.isArray(value)) {
      value.forEach((item, index) => validate(item, `${path}[${index}]`));
    } else {
      const prototype = Object.getPrototypeOf(value);

      if (prototype !== Object.prototype && prototype !== null) {
        throw new Error(`Unsupported JSON object at ${path}`);
      }

      for (const [key, item] of Object.entries(value)) {
        validate(item, `${path}.${key}`);
      }
    }

    seen.delete(value);
  }

  validate(value, key);

  // The recursive validation above ensures that the value is JSON-compatible.
  return value as Prisma.InputJsonObject;
}

const projectTypes = ["FILM", "AD", "SOCIAL", "CAMPAIGN", "OTHER"] as const;

const workflowStatuses = [
  "DRAFT",
  "READY",
  "RUNNING",
  "WAITING_APPROVAL",
  "COMPLETED",
  "FAILED"
] as const;

const memoryScopes = [
  "WORKSPACE",
  "PROJECT",
  "CHARACTER",
  "CAMPAIGN",
  "SYSTEM"
] as const;

function createAdapter(
  client: Prisma.TransactionClient,
  rootClient: PrismaClient,
  options: { beforeAuditLogCreate?: () => void | Promise<void> } = {}
): VerticalSliceDatabase {
  return {
    workspace: {
      async findFirst(args) {
        return client.workspace.findFirst({
          where: { id: args.where.id },
          select: { id: true }
        });
      }
    },

    project: {
      async create(args) {
        const data = args.data;

        return client.project.create({
          data: {
            workspaceId: requiredString(data, "workspaceId"),
            name: requiredString(data, "name"),
            type: enumValue(
              requiredString(data, "type"),
              projectTypes,
              "type"
            ),
            status: requiredString(data, "status")
          },
          select: { id: true }
        });
      }
    },

    character: {
      async create(args) {
        const data = args.data;

        return client.character.create({
          data: {
            projectId: requiredString(data, "projectId"),
            name: requiredString(data, "name"),
            identity: requiredJsonObject(data, "identity"),
            visualDNA: requiredJsonObject(data, "visualDNA")
          },
          select: { id: true }
        });
      }
    },

    scene: {
      async create(args) {
        const data = args.data;

        return client.scene.create({
          data: {
            projectId: requiredString(data, "projectId"),
            name: requiredString(data, "name"),
            order: requiredNumber(data, "order")
          },
          select: { id: true }
        });
      }
    },

    campaign: {
      async create(args) {
        const data = args.data;

        return client.campaign.create({
          data: {
            projectId: requiredString(data, "projectId"),
            name: requiredString(data, "name"),
            objective: requiredString(data, "objective"),
            status: requiredString(data, "status")
          },
          select: { id: true }
        });
      },

      async update(args) {
        const data = args.data;

        return client.campaign.update({
          where: { id: args.where.id },
          data: {
            ...(data.status ? { status: requiredString(data, "status") } : {})
          },
          select: { id: true }
        });
      }
    },

    workflow: {
      async create(args) {
        const data = args.data;
        const projectId = data.projectId;

        if (projectId !== undefined && typeof projectId !== "string") {
          throw new Error("Invalid projectId field.");
        }

        return client.workflow.create({
          data: {
            workspaceId: requiredString(data, "workspaceId"),
            projectId: projectId as string | undefined,
            name: requiredString(data, "name"),
            intent: requiredString(data, "intent"),
            status: enumValue(
              requiredString(data, "status"),
              workflowStatuses,
              "status"
            )
          },
          select: { id: true }
        });
      },

      async findUnique(args) {
        const record = await client.workflow.findUnique({
          where: { id: args.where.id },
          include: args.include as Prisma.WorkflowInclude | undefined
        });

        if (!record) {
          return null;
        }

        return record as unknown as WorkflowRecord;
      },

      async update(args) {
        const data = args.data;

        return client.workflow.update({
          where: { id: args.where.id },
          data: {
            ...(data.status
              ? {
                  status: enumValue(
                    requiredString(data, "status"),
                    workflowStatuses,
                    "status"
                  )
                }
              : {})
          },
          select: { id: true }
        });
      }
    },

    workflowStep: {
      async create(args) {
        const data = args.data;

        return client.workflowStep.create({
          data: {
            workflowId: requiredString(data, "workflowId"),
            type: requiredString(data, "type"),
            input: requiredJsonObject(data, "input"),
            requiresApproval: requiredBoolean(data, "requiresApproval"),
            order: requiredNumber(data, "order")
          },
          select: { id: true }
        });
      }
    },

    memoryRecord: {
      async create(args) {
        const data = args.data;

        return client.memoryRecord.create({
          data: {
            workspaceId: requiredString(data, "workspaceId"),
            scope: enumValue(
              requiredString(data, "scope"),
              memoryScopes,
              "scope"
            ),
            content: requiredString(data, "content"),
            source:
              data.source === undefined
                ? undefined
                : requiredString(data, "source")
          },
          select: { id: true }
        });
      }
    },

    auditLog: {
      async create(args) {
        await options.beforeAuditLogCreate?.();
        const data = args.data;
        const workflowId = data.workflowId;

        if (
          workflowId !== undefined &&
          workflowId !== null &&
          typeof workflowId !== "string"
        ) {
          throw new Error("Invalid workflowId field.");
        }

        return client.auditLog.create({
          data: {
            workspaceId: requiredString(data, "workspaceId"),
            workflowId: workflowId as string | null | undefined,
            actor: requiredString(data, "actor"),
            action: requiredString(data, "action"),
            entityType: requiredString(data, "entityType"),
            entityId: requiredString(data, "entityId"),
            payload:
              data.payload === undefined || data.payload === null
                ? undefined
                : requiredJsonObject(data, "payload")
          },
          select: { id: true }
        });
      }
    },

    async $transaction(operation) {
      return rootClient.$transaction(async (tx) => {
        return operation(createAdapter(tx, rootClient, options));
      });
    }
  };
}

export function createVerticalSlicePrismaDatabase(
  client: PrismaClient = prisma,
  options: { beforeAuditLogCreate?: () => void | Promise<void> } = {}
): VerticalSliceDatabase {
  return createAdapter(client, client, options);
}





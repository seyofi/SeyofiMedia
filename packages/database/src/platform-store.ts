import { Prisma, type PrismaClient } from "@prisma/client";
import { prisma } from "./client.js";

export type WorkspaceRole = "OWNER" | "EDITOR" | "VIEWER";

export interface UserRecord {
  id: string;
  email: string;
}

export interface AssetRecord {
  id: string;
  workspaceId: string;
  name: string;
  contentType: string;
  size: number;
  storageKey: string;
}

/** Accounts, memberships and asset records used by the HTTP API. */
export interface PlatformStore {
  /** Returns null when the email is already registered. */
  createUser(email: string, passwordHash: string): Promise<UserRecord | null>;
  findUserByEmail(email: string): Promise<(UserRecord & { passwordHash: string }) | null>;
  createSession(userId: string, tokenHash: string, expiresAt: Date): Promise<void>;
  findSessionUser(tokenHash: string): Promise<UserRecord | null>;
  deleteSession(tokenHash: string): Promise<void>;
  createWorkspace(name: string, ownerId: string): Promise<{ id: string; name: string }>;
  listWorkspaces(userId: string): Promise<{ id: string; name: string; role: WorkspaceRole }[]>;
  findRole(userId: string, workspaceId: string): Promise<WorkspaceRole | null>;
  setMember(
    workspaceId: string,
    userId: string,
    role: WorkspaceRole,
    actorId: string
  ): Promise<void>;
  createAsset(asset: Omit<AssetRecord, "id">, actorId: string): Promise<AssetRecord>;
  listAssets(workspaceId: string): Promise<AssetRecord[]>;
  findAsset(workspaceId: string, assetId: string): Promise<AssetRecord | null>;
}

const assetFields = {
  id: true,
  workspaceId: true,
  name: true,
  contentType: true,
  size: true,
  storageKey: true
} as const;

export function createPrismaPlatformStore(client: PrismaClient = prisma): PlatformStore {
  return {
    async createUser(email, passwordHash) {
      try {
        return await client.user.create({
          data: { email, passwordHash },
          select: { id: true, email: true }
        });
      } catch (error) {
        // P2002: unique constraint, the email is taken.
        if (error instanceof Prisma.PrismaClientKnownRequestError && error.code === "P2002") {
          return null;
        }
        throw error;
      }
    },
    findUserByEmail: (email) =>
      client.user.findUnique({
        where: { email },
        select: { id: true, email: true, passwordHash: true }
      }),
    async createSession(userId, tokenHash, expiresAt) {
      await client.session.create({ data: { userId, tokenHash, expiresAt } });
    },
    async findSessionUser(tokenHash) {
      const session = await client.session.findFirst({
        where: { tokenHash, expiresAt: { gt: new Date() } },
        select: { user: { select: { id: true, email: true } } }
      });
      return session?.user ?? null;
    },
    async deleteSession(tokenHash) {
      await client.session.deleteMany({ where: { tokenHash } });
    },
    createWorkspace: (name, ownerId) =>
      client.workspace.create({
        data: { name, memberships: { create: { userId: ownerId, role: "OWNER" } } },
        select: { id: true, name: true }
      }),
    async listWorkspaces(userId) {
      const memberships = await client.membership.findMany({
        where: { userId },
        select: { role: true, workspace: { select: { id: true, name: true } } },
        orderBy: { createdAt: "asc" }
      });
      return memberships.map((m) => ({ ...m.workspace, role: m.role }));
    },
    async findRole(userId, workspaceId) {
      const membership = await client.membership.findUnique({
        where: { userId_workspaceId: { userId, workspaceId } },
        select: { role: true }
      });
      return membership?.role ?? null;
    },
    async setMember(workspaceId, userId, role, actorId) {
      await client.$transaction([
        client.membership.upsert({
          where: { userId_workspaceId: { userId, workspaceId } },
          create: { userId, workspaceId, role },
          update: { role }
        }),
        client.auditLog.create({
          data: {
            workspaceId,
            actor: actorId,
            action: "MEMBER_SET",
            entityType: "User",
            entityId: userId,
            payload: { role }
          }
        })
      ]);
    },
    createAsset: (asset, actorId) =>
      client.$transaction(async (tx) => {
        const created = await tx.asset.create({ data: asset, select: assetFields });
        await tx.auditLog.create({
          data: {
            workspaceId: asset.workspaceId,
            actor: actorId,
            action: "ASSET_UPLOADED",
            entityType: "Asset",
            entityId: created.id,
            payload: { name: asset.name, size: asset.size }
          }
        });
        return created;
      }),
    listAssets: (workspaceId) =>
      client.asset.findMany({
        where: { workspaceId },
        select: assetFields,
        orderBy: { createdAt: "desc" }
      }),
    findAsset: (workspaceId, assetId) =>
      client.asset.findFirst({ where: { id: assetId, workspaceId }, select: assetFields })
  };
}

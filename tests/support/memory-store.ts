import type {
  AssetRecord,
  PlatformStore,
  WorkspaceRole
} from "../../packages/database/src/platform-store.js";

export function createMemoryStore(): PlatformStore {
  const users: { id: string; email: string; passwordHash: string }[] = [];
  const sessions = new Map<string, { userId: string; expiresAt: Date }>();
  const workspaces = new Map<string, string>();
  const roles = new Map<string, WorkspaceRole>();
  const assets: AssetRecord[] = [];
  const key = (userId: string, workspaceId: string) => `${userId}:${workspaceId}`;

  return {
    async createUser(email, passwordHash) {
      if (users.some((u) => u.email === email)) return null;
      const user = { id: `user-${users.length + 1}`, email, passwordHash };
      users.push(user);
      return { id: user.id, email };
    },
    findUserByEmail: async (email) => users.find((u) => u.email === email) ?? null,
    async createSession(userId, tokenHash, expiresAt) {
      sessions.set(tokenHash, { userId, expiresAt });
    },
    async findSessionUser(tokenHash) {
      const session = sessions.get(tokenHash);
      if (!session || session.expiresAt <= new Date()) return null;
      const user = users.find((u) => u.id === session.userId);
      return user ? { id: user.id, email: user.email } : null;
    },
    async deleteSession(tokenHash) {
      sessions.delete(tokenHash);
    },
    async createWorkspace(name, ownerId) {
      const id = `ws-${workspaces.size + 1}`;
      workspaces.set(id, name);
      roles.set(key(ownerId, id), "OWNER");
      return { id, name };
    },
    async listWorkspaces(userId) {
      return [...workspaces].flatMap(([id, name]) => {
        const role = roles.get(key(userId, id));
        return role ? [{ id, name, role }] : [];
      });
    },
    findRole: async (userId, workspaceId) => roles.get(key(userId, workspaceId)) ?? null,
    async setMember(workspaceId, userId, role) {
      roles.set(key(userId, workspaceId), role);
    },
    async createAsset(asset) {
      const created = { id: `asset-${assets.length + 1}`, ...asset };
      assets.push(created);
      return created;
    },
    listAssets: async (workspaceId) => assets.filter((a) => a.workspaceId === workspaceId),
    findAsset: async (workspaceId, assetId) =>
      assets.find((a) => a.id === assetId && a.workspaceId === workspaceId) ?? null
  };
}

import { randomUUID } from "node:crypto";
import { type Context, Hono } from "hono";
import { bodyLimit } from "hono/body-limit";
import { createMiddleware } from "hono/factory";
import { HTTPException } from "hono/http-exception";
import { z } from "zod";
import type {
  PlatformStore,
  UserRecord,
  WorkspaceRole
} from "../../../packages/database/src/platform-store.js";
import {
  getWorkflowWithSteps,
  type VerticalSliceDatabase
} from "../../../packages/database/src/vertical-slice-repository.js";
import type { ObjectStorage } from "../../../packages/storage/src/index.js";
import type { Planner } from "../../../services/intelligence/src/contracts.js";
import {
  approveAndExecuteAdvertisingWorkflow,
  executeAdvertisingRequest
} from "../../../services/workflow/src/execute-advertising-request.js";
import {
  hashPassword,
  hashToken,
  newSessionToken,
  SESSION_LIFETIME_MS,
  verifyPassword
} from "./auth.js";

export interface AppDependencies {
  database: VerticalSliceDatabase;
  store: PlatformStore;
  storage: ObjectStorage;
  planner?: Planner;
}

type Env = { Variables: { user: UserRecord; tokenHash: string } };

const MAX_UPLOAD_BYTES = 25 * 1024 * 1024;
const UPLOAD_TYPES = new Set([
  "image/png",
  "image/jpeg",
  "image/webp",
  "video/mp4",
  "audio/mpeg",
  "audio/wav",
  "application/pdf",
  "text/plain"
]);
const ROLE_RANK: Record<WorkspaceRole, number> = { VIEWER: 0, EDITOR: 1, OWNER: 2 };

const text = z.string().trim().min(1).max(4000);
const email = z.string().trim().toLowerCase().max(254).pipe(z.email());
const credentials = z.object({ email, password: z.string().min(10).max(200) });
const workspaceBody = z.object({ name: text.max(200) });
const memberBody = z.object({ email, role: z.enum(["OWNER", "EDITOR", "VIEWER"]) });
const requestBody = z.object({
  message: text,
  advertising: z
    .object({
      projectName: text,
      productDescription: text,
      characterName: text,
      characterIdentity: z.record(z.string(), z.unknown()),
      characterVisualDNA: z.record(z.string(), z.unknown()),
      sceneDescription: text,
      shotDescription: text,
      artStyle: text,
      camera: text.optional(),
      lighting: text.optional(),
      negativeConstraints: z.array(text).max(50).optional()
    })
    .optional()
});

function fail(status: 400 | 401 | 403 | 404 | 409 | 415, error: string): never {
  throw new HTTPException(status, { res: Response.json({ error }, { status }) });
}

async function parseBody<T>(c: Context, schema: z.ZodType<T>): Promise<T> {
  const result = schema.safeParse(await c.req.json().catch(() => null));
  if (!result.success) fail(400, z.prettifyError(result.error));
  return result.data;
}

function errorStatus(error: Error & { code?: string }): 400 | 404 | 409 | 500 {
  // P2034: Prisma reports a serialization conflict between concurrent transactions.
  if (error.code === "P2034" || error.message.startsWith("Invalid workflow transition")) return 409;
  if (/not found|does not belong/.test(error.message)) return 404;
  if (/is required|must be supplied|Invalid Prompt Pack/.test(error.message)) return 400;
  return 500;
}

export function createApp({ database, store, storage, planner }: AppDependencies) {
  const app = new Hono<Env>();
  // Compared against when the email is unknown, so both cases take the same time.
  const decoyHash = hashPassword(randomUUID());

  const authenticate = createMiddleware<Env>(async (c, next) => {
    const token = c.req.header("Authorization")?.match(/^Bearer (.+)$/)?.[1];
    if (!token) fail(401, "Sign in required");
    const tokenHash = hashToken(token);
    const user = await store.findSessionUser(tokenHash);
    if (!user) fail(401, "Session expired or invalid");
    c.set("user", user);
    c.set("tokenHash", tokenHash);
    await next();
  });

  const requireRole = (minimum: WorkspaceRole) =>
    createMiddleware<Env>(async (c, next) => {
      const role = await store.findRole(c.var.user.id, c.req.param("workspaceId") ?? "");
      // Non-members get 404 so workspace ids cannot be probed.
      if (!role) fail(404, "Workspace not found");
      if (ROLE_RANK[role] < ROLE_RANK[minimum]) fail(403, `Requires the ${minimum} role`);
      await next();
    });

  async function startSession(user: UserRecord) {
    const token = newSessionToken();
    await store.createSession(
      user.id,
      hashToken(token),
      new Date(Date.now() + SESSION_LIFETIME_MS)
    );
    return { token, user: { id: user.id, email: user.email } };
  }

  app.onError((error, c) => {
    if (error instanceof HTTPException) return error.getResponse();
    const status = errorStatus(error);
    if (status === 500) console.error(error);
    return c.json({ error: status === 500 ? "Internal error" : error.message }, status);
  });

  app.get("/health", (c) => c.json({ status: "ok" }));

  app.post("/auth/register", async (c) => {
    const body = await parseBody(c, credentials);
    const user = await store.createUser(body.email, await hashPassword(body.password));
    if (!user) fail(409, "Email already registered");
    return c.json(await startSession(user), 201);
  });

  app.post("/auth/login", async (c) => {
    const body = await parseBody(c, credentials);
    const user = await store.findUserByEmail(body.email);
    const valid = await verifyPassword(body.password, user?.passwordHash ?? (await decoyHash));
    if (!user || !valid) fail(401, "Wrong email or password");
    return c.json(await startSession(user));
  });

  app.use("/auth/logout", authenticate);
  app.use("/me", authenticate);
  app.use("/workspaces/*", authenticate);

  app.post("/auth/logout", async (c) => {
    await store.deleteSession(c.var.tokenHash);
    return c.body(null, 204);
  });

  app.get("/me", async (c) =>
    c.json({ user: c.var.user, workspaces: await store.listWorkspaces(c.var.user.id) })
  );

  app.post("/workspaces", async (c) => {
    const body = await parseBody(c, workspaceBody);
    return c.json(await store.createWorkspace(body.name, c.var.user.id), 201);
  });

  app.post("/workspaces/:workspaceId/members", requireRole("OWNER"), async (c) => {
    const body = await parseBody(c, memberBody);
    const member = await store.findUserByEmail(body.email);
    if (!member) fail(404, "User not found");
    // An owner cannot change their own role, so a workspace keeps at least one owner.
    if (member.id === c.var.user.id) fail(409, "You cannot change your own role");
    await store.setMember(c.req.param("workspaceId"), member.id, body.role, c.var.user.id);
    return c.body(null, 204);
  });

  app.post("/workspaces/:workspaceId/requests", requireRole("EDITOR"), async (c) => {
    const { message, advertising } = await parseBody(c, requestBody);
    const result = await executeAdvertisingRequest(
      database,
      { message, context: { workspaceId: c.req.param("workspaceId") }, advertising },
      c.var.user.id,
      planner
    );
    return c.json(result, result.status === "NOT_SUPPORTED" ? 422 : 201);
  });

  app.get("/workspaces/:workspaceId/workflows/:workflowId", requireRole("VIEWER"), async (c) => {
    const workflow = await getWorkflowWithSteps(database, c.req.param("workflowId"));
    if (!workflow || workflow.workspaceId !== c.req.param("workspaceId")) {
      fail(404, "Workflow not found");
    }
    return c.json(workflow);
  });

  app.post(
    "/workspaces/:workspaceId/workflows/:workflowId/approve",
    requireRole("OWNER"),
    async (c) => {
      const result = await approveAndExecuteAdvertisingWorkflow(database, {
        workspaceId: c.req.param("workspaceId"),
        workflowId: c.req.param("workflowId"),
        actor: c.var.user.id
      });
      return c.json(result);
    }
  );

  app.post(
    "/workspaces/:workspaceId/assets",
    requireRole("EDITOR"),
    bodyLimit({ maxSize: MAX_UPLOAD_BYTES }),
    async (c) => {
      const { file } = await c.req.parseBody().catch(() => ({ file: undefined }));
      if (!(file instanceof File) || file.size === 0) fail(400, "A non-empty file is required");
      const contentType = file.type.split(";")[0] ?? "";
      if (!UPLOAD_TYPES.has(contentType)) fail(415, `Unsupported file type: ${contentType}`);

      const workspaceId = c.req.param("workspaceId");
      const storageKey = `${workspaceId}/${randomUUID()}`;
      await storage.put(storageKey, new Uint8Array(await file.arrayBuffer()));
      try {
        const asset = await store.createAsset(
          {
            workspaceId,
            name: file.name.slice(0, 200),
            contentType,
            size: file.size,
            storageKey
          },
          c.var.user.id
        );
        return c.json(asset, 201);
      } catch (error) {
        await storage.delete(storageKey);
        throw error;
      }
    }
  );

  app.get("/workspaces/:workspaceId/assets", requireRole("VIEWER"), async (c) =>
    c.json(await store.listAssets(c.req.param("workspaceId")))
  );

  app.get("/workspaces/:workspaceId/assets/:assetId", requireRole("VIEWER"), async (c) => {
    const asset = await store.findAsset(c.req.param("workspaceId"), c.req.param("assetId"));
    const data = asset ? await storage.get(asset.storageKey) : null;
    if (!asset || !data) fail(404, "Asset not found");
    const filename = encodeURIComponent(asset.name).replaceAll("'", "%27");
    return c.body(data, 200, {
      "Content-Type": asset.contentType,
      // Uploaded files are never rendered inline from the API origin.
      "Content-Disposition": `attachment; filename*=UTF-8''${filename}`,
      "X-Content-Type-Options": "nosniff"
    });
  });

  return app;
}

import { Hono } from "hono";
import { bearerAuth } from "hono/bearer-auth";
import { z } from "zod";
import {
  getWorkflowWithSteps,
  type VerticalSliceDatabase
} from "../../../packages/database/src/vertical-slice-repository.js";
import {
  approveAndExecuteAdvertisingWorkflow,
  executeAdvertisingRequest
} from "../../../services/workflow/src/execute-advertising-request.js";

export interface AppDependencies {
  database: VerticalSliceDatabase;
  createWorkspace(name: string): Promise<{ id: string; name: string }>;
  token: string;
}

const text = z.string().trim().min(1).max(4000);
const workspaceBody = z.object({ name: text.max(200) });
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

function errorStatus(error: Error & { code?: string }): 400 | 404 | 409 | 500 {
  // P2034: Prisma reports a serialization conflict between concurrent transactions.
  if (error.code === "P2034" || error.message.startsWith("Invalid workflow transition")) return 409;
  if (/not found|does not belong/.test(error.message)) return 404;
  if (/is required|must be supplied|Invalid Prompt Pack/.test(error.message)) return 400;
  return 500;
}

export function createApp({ database, createWorkspace, token }: AppDependencies) {
  const app = new Hono();

  app.onError((error, c) => {
    if ("getResponse" in error) return error.getResponse();
    const status = errorStatus(error);
    if (status === 500) console.error(error);
    return c.json({ error: status === 500 ? "Internal error" : error.message }, status);
  });

  app.get("/health", (c) => c.json({ status: "ok" }));
  app.use("/workspaces/*", bearerAuth({ token }));

  app.post("/workspaces", async (c) => {
    const body = workspaceBody.safeParse(await c.req.json().catch(() => null));
    if (!body.success) return c.json({ error: z.prettifyError(body.error) }, 400);
    return c.json(await createWorkspace(body.data.name), 201);
  });

  app.post("/workspaces/:workspaceId/requests", async (c) => {
    const body = requestBody.safeParse(await c.req.json().catch(() => null));
    if (!body.success) return c.json({ error: z.prettifyError(body.error) }, 400);
    const { message, advertising } = body.data;
    const result = await executeAdvertisingRequest(
      database,
      { message, context: { workspaceId: c.req.param("workspaceId") }, advertising },
      "api"
    );
    return c.json(result, result.status === "NOT_SUPPORTED" ? 422 : 201);
  });

  app.get("/workspaces/:workspaceId/workflows/:workflowId", async (c) => {
    const workflow = await getWorkflowWithSteps(database, c.req.param("workflowId"));
    if (!workflow || workflow.workspaceId !== c.req.param("workspaceId")) {
      return c.json({ error: "Workflow not found" }, 404);
    }
    return c.json(workflow);
  });

  app.post("/workspaces/:workspaceId/workflows/:workflowId/approve", async (c) => {
    const result = await approveAndExecuteAdvertisingWorkflow(database, {
      workspaceId: c.req.param("workspaceId"),
      workflowId: c.req.param("workflowId"),
      actor: "api"
    });
    return c.json(result);
  });

  return app;
}

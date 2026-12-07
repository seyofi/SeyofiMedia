import { randomUUID } from "node:crypto";
import { mkdtemp, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { afterAll, describe, expect, it } from "vitest";
import { createApp } from "../apps/api/src/app.js";
import { prisma } from "../packages/database/src/client.js";
import { createPrismaPlatformStore } from "../packages/database/src/platform-store.js";
import { createVerticalSlicePrismaDatabase } from "../packages/database/src/vertical-slice-prisma-adapter.js";
import { createLocalStorage } from "../packages/storage/src/index.js";
import { apiClient } from "./support/api-client.js";

const enabled = process.env.RUN_DB_INTEGRATION_TESTS === "1";
const describeIntegration = enabled ? describe : describe.skip;

describeIntegration("HTTP API on PostgreSQL", () => {
  const email = `api-${randomUUID()}@example.test`;
  let workspaceId: string | undefined;
  let directory: string | undefined;

  afterAll(async () => {
    if (workspaceId) await prisma.workspace.delete({ where: { id: workspaceId } });
    await prisma.user.deleteMany({ where: { email } });
    if (directory) await rm(directory, { recursive: true, force: true });
    await prisma.$disconnect();
  });

  it("runs the whole flow and executes a workflow only once", async () => {
    directory = await mkdtemp(join(tmpdir(), "seyofi-it-"));
    const { call, register, upload } = apiClient(
      createApp({
        database: createVerticalSlicePrismaDatabase(),
        store: createPrismaPlatformStore(),
        storage: createLocalStorage(directory)
      })
    );

    const token = await register(email);
    const workspace = await call("POST", "/workspaces", token, { name: "Integration" });
    workspaceId = ((await workspace.json()) as { id: string }).id;
    const base = `/workspaces/${workspaceId}`;

    const proposal = await call("POST", `${base}/requests`, token, { message: "إعلان قهوة" });
    expect(proposal.status).toBe(201);
    const { workflowId } = (await proposal.json()) as { workflowId: string };

    const approve = () => call("POST", `${base}/workflows/${workflowId}/approve`, token);
    const statuses = (await Promise.all([approve(), approve()])).map((r) => r.status).sort();
    expect(statuses).toEqual([200, 409]);
    expect(
      await prisma.auditLog.count({ where: { workflowId, action: "WORKFLOW_COMPLETED" } })
    ).toBe(1);

    expect((await upload(token, workspaceId, "a.png", "image/png")).status).toBe(201);
    const assets = (await (await call("GET", `${base}/assets`, token)).json()) as unknown[];
    expect(assets).toHaveLength(1);
  });
});

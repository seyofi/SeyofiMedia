import { mkdtemp, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { afterAll, describe, expect, it } from "vitest";
import { createApp } from "../apps/api/src/app.js";
import { createLocalStorage } from "../packages/storage/src/index.js";
import { apiClient } from "./support/api-client.js";
import { createDatabase } from "./support/memory-database.js";
import { createMemoryStore } from "./support/memory-store.js";

const directory = await mkdtemp(join(tmpdir(), "seyofi-api-"));
afterAll(() => rm(directory, { recursive: true, force: true }));

async function setup() {
  const app = createApp({
    database: createDatabase().database,
    store: createMemoryStore(),
    storage: createLocalStorage(directory)
  });
  const client = apiClient(app);
  const owner = await client.register("owner@example.test");
  const created = await client.call("POST", "/workspaces", owner, { name: "Studio" });
  const { id } = (await created.json()) as { id: string };
  return { ...client, owner, workspaceId: id, base: `/workspaces/${id}` };
}

describe("HTTP API", () => {
  it("handles sign-in, sign-out and bad credentials", async () => {
    const { call, owner } = await setup();
    expect((await call("GET", "/me")).status).toBe(401);
    expect((await call("POST", "/workspaces", undefined, { name: "x" })).status).toBe(401);

    const duplicate = { email: "OWNER@example.test", password: "test-password-123" };
    expect((await call("POST", "/auth/register", undefined, duplicate)).status).toBe(409);
    const wrong = { email: "owner@example.test", password: "wrong-password-1" };
    expect((await call("POST", "/auth/login", undefined, wrong)).status).toBe(401);
    expect((await call("POST", "/auth/login", undefined, duplicate)).status).toBe(200);

    expect((await call("POST", "/auth/logout", owner)).status).toBe(204);
    expect((await call("GET", "/me", owner)).status).toBe(401);
  });

  it("runs propose, review, approve for an Arabic ad request, once only", async () => {
    const { call, owner, base } = await setup();
    const created = await call("POST", `${base}/requests`, owner, {
      message: "أريد إعلان لمنتج قهوة"
    });
    expect(created.status).toBe(201);
    const path = `${base}/workflows/${((await created.json()) as { workflowId: string }).workflowId}`;

    const review = await call("GET", path, owner);
    expect(((await review.json()) as { status: string }).status).toBe("WAITING_APPROVAL");
    expect((await call("POST", `${path}/approve`, owner)).status).toBe(200);
    expect((await call("POST", `${path}/approve`, owner)).status).toBe(409);
    expect((await call("POST", `${base}/requests`, owner, { message: "مرحبا" })).status).toBe(422);
    expect((await call("POST", `${base}/requests`, owner, { message: "" })).status).toBe(400);
  });

  it("enforces membership and roles", async () => {
    const { call, register, owner, base } = await setup();
    const viewer = await register("viewer@example.test");
    expect((await call("GET", `${base}/assets`, viewer)).status).toBe(404);

    const member = { email: "viewer@example.test", role: "VIEWER" };
    expect((await call("POST", `${base}/members`, owner, member)).status).toBe(204);
    expect((await call("GET", `${base}/assets`, viewer)).status).toBe(200);
    expect((await call("POST", `${base}/requests`, viewer, { message: "ad" })).status).toBe(403);
    expect((await call("POST", `${base}/workflows/any/approve`, viewer)).status).toBe(403);

    const self = { email: "owner@example.test", role: "VIEWER" };
    expect((await call("POST", `${base}/members`, owner, self)).status).toBe(409);
  });

  it("stores and returns assets, and rejects unsafe types", async () => {
    const { call, upload, owner, workspaceId, base } = await setup();
    const uploaded = await upload(owner, workspaceId, "صورة.png", "image/png");
    expect(uploaded.status).toBe(201);
    const { id } = (await uploaded.json()) as { id: string };

    const download = await call("GET", `${base}/assets/${id}`, owner);
    expect(download.headers.get("Content-Disposition")).toContain("attachment");
    expect(new Uint8Array(await download.arrayBuffer())).toEqual(new Uint8Array([1, 2, 3]));
    expect((await upload(owner, workspaceId, "x.html", "text/html")).status).toBe(415);
  });
});

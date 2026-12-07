import { describe, expect, it } from "vitest";
import { createApp } from "../apps/api/src/app.js";
import { createDatabase } from "./support/memory-database.js";

const token = "test-token-0123456789";
const headers = { Authorization: `Bearer ${token}`, "Content-Type": "application/json" };

function setup() {
  const { database } = createDatabase();
  const app = createApp({
    database,
    createWorkspace: async (name) => ({ id: "ws-1", name }),
    token
  });
  const post = (path: string, body?: unknown) =>
    app.request(path, { method: "POST", headers, body: JSON.stringify(body ?? {}) });
  return { app, post };
}

describe("HTTP API", () => {
  it("rejects requests without the token", async () => {
    const { app } = setup();
    const res = await app.request("/workspaces", { method: "POST" });
    expect(res.status).toBe(401);
  });

  it("runs propose, review, approve for an Arabic ad request, once only", async () => {
    const { app, post } = setup();
    const created = await post("/workspaces/ws-1/requests", { message: "أريد إعلان لمنتج قهوة" });
    expect(created.status).toBe(201);
    const { workflowId } = await created.json();
    const path = `/workspaces/ws-1/workflows/${workflowId}`;

    const review = await app.request(path, { headers });
    expect((await review.json()).status).toBe("WAITING_APPROVAL");

    const approved = await post(`${path}/approve`);
    expect((await approved.json()).status).toBe("COMPLETED");

    expect((await post(`${path}/approve`)).status).toBe(409);
  });

  it("validates input and hides other workspaces' workflows", async () => {
    const { post } = setup();
    expect((await post("/workspaces/ws-1/requests", { message: "" })).status).toBe(400);
    expect((await post("/workspaces/ws-1/requests", { message: "مرحبا" })).status).toBe(422);
    expect((await post("/workspaces/ws-1/workflows/missing/approve")).status).toBe(404);
  });
});

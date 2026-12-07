import { serve } from "@hono/node-server";
import { prisma } from "../../../packages/database/src/client.js";
import { createVerticalSlicePrismaDatabase } from "../../../packages/database/src/vertical-slice-prisma-adapter.js";
import { createApp } from "./app.js";

const token = process.env.API_TOKEN ?? "";
if (token.length < 16) {
  throw new Error("Set API_TOKEN (at least 16 characters) in .env before starting the API.");
}

const app = createApp({
  database: createVerticalSlicePrismaDatabase(),
  createWorkspace: (name) =>
    prisma.workspace.create({ data: { name }, select: { id: true, name: true } }),
  token
});

// Local only by default: there are no user accounts yet.
const hostname = process.env.API_HOST ?? "127.0.0.1";
const port = Number(process.env.API_PORT ?? 3001);
serve({ fetch: app.fetch, hostname, port }, () => {
  console.log(`Seyofi API listening on http://${hostname}:${port}`);
});

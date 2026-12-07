import { resolve } from "node:path";
import { serve } from "@hono/node-server";
import { createPrismaPlatformStore } from "../../../packages/database/src/platform-store.js";
import { createVerticalSlicePrismaDatabase } from "../../../packages/database/src/vertical-slice-prisma-adapter.js";
import { createLocalStorage } from "../../../packages/storage/src/index.js";
import { createOllamaPlanner } from "../../../services/intelligence/src/llm-planner.js";
import { createApp } from "./app.js";

const repositoryRoot = resolve(import.meta.dirname, "../../..");
const model = process.env.OLLAMA_MODEL;

const app = createApp({
  database: createVerticalSlicePrismaDatabase(),
  store: createPrismaPlatformStore(),
  storage: createLocalStorage(resolve(repositoryRoot, process.env.STORAGE_DIR || "data/storage")),
  // Without OLLAMA_MODEL the built-in keyword router is used.
  planner: model
    ? createOllamaPlanner({
        baseUrl: process.env.OLLAMA_BASE_URL || "http://localhost:11434",
        model
      })
    : undefined
});

// Local only by default: there is no rate limiting yet, so do not expose this publicly.
const hostname = process.env.API_HOST || "127.0.0.1";
const port = Number(process.env.API_PORT || 3001);
serve({ fetch: app.fetch, hostname, port }, () => {
  console.log(`Seyofi API listening on http://${hostname}:${port}`);
});

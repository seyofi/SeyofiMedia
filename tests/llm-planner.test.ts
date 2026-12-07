import { describe, expect, it, vi } from "vitest";
import { createOllamaPlanner } from "../services/intelligence/src/llm-planner.js";

const request = { message: "نريد الترويج لبن سوداني جديد", context: { workspaceId: "ws" } };

const answering = (answer: unknown) =>
  createOllamaPlanner({
    baseUrl: "http://localhost:11434",
    model: "test-model",
    fetchImpl: async () => Response.json({ message: { content: JSON.stringify(answer) } })
  });

describe("Ollama planner", () => {
  it("names the project from the model but keeps approval rules in code", async () => {
    const plan = await answering({
      isAdvertising: true,
      projectName: "بن سوداني",
      rationale: "طلب ترويج"
    })(request);

    expect(plan.actions[0]?.payload.name).toBe("بن سوداني");
    expect(plan.actions.filter((a) => a.requiresApproval).map((a) => a.type)).toEqual([
      "CREATE_CAMPAIGN",
      "RUN_WORKFLOW"
    ]);
  });

  it("returns no actions for other requests", async () => {
    const plan = await answering({ isAdvertising: false, projectName: "", rationale: "" })(request);
    expect(plan.actions).toEqual([]);
  });

  it("falls back to the keyword router when the model fails", async () => {
    const warn = vi.spyOn(console, "warn").mockImplementation(() => {});
    const plan = await answering({ unexpected: true })(request);
    expect(plan.rationale).toContain("keyword router");
    expect(plan.intent).toBe("CREATE_PROJECT");
    expect(warn).toHaveBeenCalled();
    warn.mockRestore();
  });
});

import { describe, expect, it } from "vitest";
import { createIntentPlan } from "../services/intelligence/src/intent-router.js";

describe("createIntentPlan", () => {
  it("builds an approval-gated plan for an English advertising request", () => {
    const plan = createIntentPlan({
      message: "Create a short advertising project.",
      context: { workspaceId: "workspace-1" }
    });

    expect(plan.intent).toBe("CREATE_PROJECT");
    expect(plan.actions.map((action) => action.type)).toEqual([
      "CREATE_PROJECT",
      "CREATE_CHARACTER",
      "CREATE_SCENE",
      "CREATE_CAMPAIGN",
      "RUN_WORKFLOW",
      "WRITE_MEMORY"
    ]);
    expect(plan.actions.filter((action) => action.requiresApproval)).toHaveLength(2);
  });

  it.each(["أنشئ إعلانًا لمنتج جديد", "أريد تصميم حملة إعلانية", "صمم بوستر تسويقي لمنتج جديد"])(
    "recognizes Arabic advertising request: %s",
    (message) => {
      const plan = createIntentPlan({
        message,
        context: { workspaceId: "workspace-1" }
      });

      expect(plan.intent).toBe("CREATE_PROJECT");
      expect(plan.actions[0]).toMatchObject({
        type: "CREATE_PROJECT",
        payload: { type: "AD", name: message }
      });
    }
  );

  it("recognizes an English campaign request", () => {
    const plan = createIntentPlan({
      message: "Create an advertising campaign",
      context: { workspaceId: "workspace-1" }
    });

    expect(plan.intent).toBe("CREATE_PROJECT");
  });

  it("routes an unsupported general question without creating actions", () => {
    const plan = createIntentPlan({
      message: "Explain how artificial intelligence works",
      context: { workspaceId: "workspace-1" }
    });

    expect(plan.intent).toBe("GENERAL_QUERY");
    expect(plan.actions).toEqual([]);
  });

  it("rejects an empty message", () => {
    expect(() =>
      createIntentPlan({
        message: " ",
        context: { workspaceId: "workspace-1" }
      })
    ).toThrow("A message is required");
  });
});

import { describe, expect, it } from "vitest";
import {
  canTransitionWorkflow,
  transitionWorkflow
} from "../services/workflow/src/vertical-slice.js";

describe("workflow lifecycle", () => {
  it("requires approval before an approval-gated workflow can run", () => {
    expect(canTransitionWorkflow("WAITING_APPROVAL", "RUNNING")).toBe(false);
    expect(transitionWorkflow("WAITING_APPROVAL", "READY")).toBe("READY");
    expect(transitionWorkflow("READY", "RUNNING")).toBe("RUNNING");
  });

  it("rejects terminal workflow transitions", () => {
    expect(() => transitionWorkflow("COMPLETED", "RUNNING")).toThrow("Invalid workflow transition");
  });
});

import type { IntentRequest, Planner } from "./contracts.js";
import { advertisingPlan, createIntentPlan, unsupportedPlan } from "./intent-router.js";

export interface OllamaPlannerOptions {
  baseUrl: string;
  model: string;
  timeoutMs?: number;
  fetchImpl?: typeof fetch;
}

const answerSchema = {
  type: "object",
  properties: {
    isAdvertising: { type: "boolean" },
    projectName: { type: "string" },
    rationale: { type: "string" }
  },
  required: ["isAdvertising", "projectName", "rationale"]
};

const instructions = `You classify requests sent to an Arabic-first production studio.
Set isAdvertising to true only if the user asks to produce an advertisement or marketing campaign.
projectName: a short name for the project, in the user's language.
rationale: one sentence explaining the decision, in the user's language.`;

/**
 * Uses a local model to understand the request. The model only classifies and names:
 * which actions run and which need approval is always decided by code.
 */
export function createOllamaPlanner({
  baseUrl,
  model,
  timeoutMs = 30_000,
  fetchImpl = fetch
}: OllamaPlannerOptions): Planner {
  return async (request: IntentRequest) => {
    const message = request.message.trim();
    try {
      const response = await fetchImpl(new URL("/api/chat", baseUrl), {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        signal: AbortSignal.timeout(timeoutMs),
        body: JSON.stringify({
          model,
          stream: false,
          format: answerSchema,
          messages: [
            { role: "system", content: instructions },
            { role: "user", content: message }
          ]
        })
      });
      if (!response.ok) throw new Error(`Ollama responded ${response.status}`);

      const body = (await response.json()) as { message?: { content?: string } };
      const answer = JSON.parse(body.message?.content ?? "") as Record<string, unknown>;
      if (typeof answer.isAdvertising !== "boolean") {
        throw new Error("Model answer is missing isAdvertising");
      }

      const rationale = typeof answer.rationale === "string" ? answer.rationale : "";
      if (!answer.isAdvertising) return unsupportedPlan(rationale);

      const name = typeof answer.projectName === "string" ? answer.projectName.trim() : "";
      return advertisingPlan((name || message).slice(0, 200), rationale);
    } catch (error) {
      console.warn("Language model unavailable, using the keyword router:", error);
      const plan = createIntentPlan(request);
      return { ...plan, rationale: `${plan.rationale} (keyword router: model unavailable)` };
    }
  };
}

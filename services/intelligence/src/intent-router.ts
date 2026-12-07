import type { IntelligencePlan, IntentRequest } from "./contracts.js";

const advertisingPattern =
  /\b(ad|ads|advert|advertising|advertisement|campaign|commercial|marketing|promo|promotion)\b|إعلان|اعلان|إعلانات|اعلانات|إعلاني|اعلاني|حملة|حمله|حملات|تسويق|ترويجي|ترويج|بوستر|ملصق|منتج|منتجات/i;

export function createIntentPlan(request: IntentRequest): IntelligencePlan {
  const message = request.message.trim();

  if (!message) {
    throw new Error("A message is required to create an intelligence plan.");
  }

  if (advertisingPattern.test(message)) {
    return {
      intent: "CREATE_PROJECT",
      rationale: "The request describes an advertising production project.",
      actions: [
        {
          type: "CREATE_PROJECT",
          payload: { type: "AD", name: message },
          requiresApproval: false
        },
        {
          type: "CREATE_CHARACTER",
          payload: { role: "campaign-subject" },
          requiresApproval: false
        },
        {
          type: "CREATE_SCENE",
          payload: { order: 1 },
          requiresApproval: false
        },
        {
          type: "CREATE_CAMPAIGN",
          payload: { objective: "advertising" },
          requiresApproval: true
        },
        {
          type: "RUN_WORKFLOW",
          payload: { workflow: "advertising-production" },
          requiresApproval: true
        },
        {
          type: "WRITE_MEMORY",
          payload: { scope: "PROJECT" },
          requiresApproval: false
        }
      ]
    };
  }

  return {
    intent: "GENERAL_QUERY",
    rationale: "The request does not map to a supported production intent yet.",
    actions: []
  };
}

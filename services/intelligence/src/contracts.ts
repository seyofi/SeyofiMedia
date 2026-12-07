export type IntentType =
  | "CREATE_PROJECT"
  | "CREATE_CHARACTER"
  | "CREATE_SCENE"
  | "CREATE_SHOT"
  | "CREATE_CAMPAIGN"
  | "RUN_WORKFLOW"
  | "SEARCH_KNOWLEDGE"
  | "READ_MEMORY"
  | "WRITE_MEMORY"
  | "GENERAL_QUERY";

export interface WorkspaceContext {
  workspaceId: string;
  projectId?: string;
  objectId?: string;
  objectType?: string;
}

export interface AdvertisingRequestData {
  projectName: string;
  productDescription: string;
  characterName: string;
  characterIdentity: Record<string, unknown>;
  characterVisualDNA: Record<string, unknown>;
  sceneDescription: string;
  shotDescription: string;
  artStyle: string;
  camera?: string;
  lighting?: string;
  negativeConstraints?: string[];
}

export interface IntentRequest {
  message: string;
  context: WorkspaceContext;
  advertising?: AdvertisingRequestData;
}

export interface ProposedAction {
  type: string;
  target?: string;
  payload: Record<string, unknown>;
  requiresApproval: boolean;
}

export interface IntelligencePlan {
  intent: IntentType;
  actions: ProposedAction[];
  rationale: string;
}

/** Turns a request into a plan; the keyword router or a language model. */
export type Planner = (request: IntentRequest) => IntelligencePlan | Promise<IntelligencePlan>;

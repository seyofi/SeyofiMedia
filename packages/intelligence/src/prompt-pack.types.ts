export type PromptPackProjectType =
  | "FILM"
  | "AD"
  | "SOCIAL"
  | "CAMPAIGN"
  | "OTHER";

export interface PromptPackInput {
  projectName: string;
  projectType: PromptPackProjectType;
  character: {
    name: string;
    identity: Record<string, unknown>;
    visualDNA: Record<string, unknown>;
  };
  scene: {
    name: string;
    description: string;
  };
  shot: {
    description: string;
    camera?: string;
    lighting?: string;
  };
  artStyle: string;
  negativeConstraints?: string[];
}

export interface PromptPack {
  schemaVersion: "1.0.0";
  project: {
    name: string;
    type: PromptPackProjectType;
  };
  character: {
    name: string;
    identity: Record<string, unknown>;
    visualDNA: Record<string, unknown>;
  };
  scene: {
    name: string;
    description: string;
  };
  shot: {
    description: string;
    camera?: string;
    lighting?: string;
  };
  artStyle: string;
  generationPrompt: string;
  negativeConstraints: string[];
  qaChecklist: string[];
  provenance: {
    generatedBy: "seyofi-prompt-pack-engine";
    identityInvented: false;
  };
}

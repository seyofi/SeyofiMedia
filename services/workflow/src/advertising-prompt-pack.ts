import {
  buildPromptPack
} from "../../../packages/intelligence/src/prompt-pack.builder.js";

import type {
  PromptPack,
  PromptPackInput
} from "../../../packages/intelligence/src/prompt-pack.types.js";

export interface AdvertisingPromptPackRequest {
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

export interface AdvertisingPromptPack extends PromptPack {
  product: {
    description: string;
  };
}

export function buildAdvertisingPromptPack(
  request: AdvertisingPromptPackRequest
): AdvertisingPromptPack {
  if (!request.productDescription?.trim()) {
    throw new Error("A product description is required.");
  }

  if (
    !request.characterIdentity ||
    typeof request.characterIdentity !== "object" ||
    Array.isArray(request.characterIdentity) ||
    Object.keys(request.characterIdentity).length === 0
  ) {
    throw new Error("Character identity must be supplied explicitly.");
  }

  if (
    !request.characterVisualDNA ||
    typeof request.characterVisualDNA !== "object" ||
    Array.isArray(request.characterVisualDNA) ||
    Object.keys(request.characterVisualDNA).length === 0
  ) {
    throw new Error("Character visual DNA must be supplied explicitly.");
  }

  const input: PromptPackInput = {
    projectName: request.projectName,
    projectType: "AD",
    character: {
      name: request.characterName,
      identity: { ...request.characterIdentity },
      visualDNA: { ...request.characterVisualDNA }
    },
    scene: {
      name: "Advertising Scene 1",
      description: request.sceneDescription
    },
    shot: {
      description: request.shotDescription,
      ...(request.camera ? { camera: request.camera } : {}),
      ...(request.lighting ? { lighting: request.lighting } : {})
    },
    artStyle: request.artStyle,
    negativeConstraints: [
      "Do not invent character identity details.",
      "Do not invent unsupported product features.",
      ...(request.negativeConstraints ?? [])
    ]
  };

  const promptPack = buildPromptPack(input);

  return {
    ...promptPack,
    product: {
      description: request.productDescription.trim()
    },
    generationPrompt: [
      `Product description: ${request.productDescription.trim()}`,
      promptPack.generationPrompt
    ].join("\n\n")
  };
}

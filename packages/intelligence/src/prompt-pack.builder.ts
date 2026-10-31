import { validatePromptPackInput } from "./prompt-pack.validator.js";
import type { PromptPack, PromptPackInput } from "./prompt-pack.types.js";

function stableJson(value: Record<string, unknown>): string {
  return JSON.stringify(value, Object.keys(value).sort(), 2);
}

export function buildPromptPack(input: PromptPackInput): PromptPack {
  const errors = validatePromptPackInput(input);

  if (errors.length > 0) {
    throw new Error(`Invalid Prompt Pack input:\n- ${errors.join("\n- ")}`);
  }

  const identity = JSON.stringify(input.character.identity, null, 2);
  const visualDNA = JSON.stringify(input.character.visualDNA, null, 2);

  const promptSections = [
    `Project: ${input.projectName} (${input.projectType})`,
    `Character: ${input.character.name}`,
    `Character identity reference (preserve; do not add unsupported traits): ${identity}`,
    `Visual DNA reference (preserve; do not add unsupported traits): ${visualDNA}`,
    `Scene: ${input.scene.name}`,
    `Scene description: ${input.scene.description}`,
    `Shot description: ${input.shot.description}`,
    input.shot.camera ? `Camera: ${input.shot.camera}` : undefined,
    input.shot.lighting ? `Lighting: ${input.shot.lighting}` : undefined,
    `Art style: ${input.artStyle}`,
    input.negativeConstraints?.length
      ? `Avoid: ${input.negativeConstraints.join("; ")}`
      : undefined
  ].filter((section): section is string => Boolean(section));

  return {
    schemaVersion: "1.0.0",
    project: {
      name: input.projectName.trim(),
      type: input.projectType
    },
    character: {
      name: input.character.name.trim(),
      identity: { ...input.character.identity },
      visualDNA: { ...input.character.visualDNA }
    },
    scene: {
      name: input.scene.name.trim(),
      description: input.scene.description.trim()
    },
    shot: {
      description: input.shot.description.trim(),
      ...(input.shot.camera ? { camera: input.shot.camera.trim() } : {}),
      ...(input.shot.lighting ? { lighting: input.shot.lighting.trim() } : {})
    },
    artStyle: input.artStyle.trim(),
    generationPrompt: promptSections.join("\n\n"),
    negativeConstraints: [...(input.negativeConstraints ?? [])],
    qaChecklist: [
      "Verify character identity against the supplied reference data.",
      "Verify visual DNA consistency.",
      "Verify scene and shot match the supplied descriptions.",
      "Verify the requested art style.",
      "Review all negative constraints before approval."
    ],
    provenance: {
      generatedBy: "seyofi-prompt-pack-engine",
      identityInvented: false
    }
  };
}

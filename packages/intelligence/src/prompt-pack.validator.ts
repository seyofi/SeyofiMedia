import type { PromptPackInput } from "./prompt-pack.types.js";

export function validatePromptPackInput(input: PromptPackInput): string[] {
  const errors: string[] = [];

  if (!input || typeof input !== "object") {
    return ["Input must be an object."];
  }

  if (!input.projectName?.trim()) {
    errors.push("Project name is required.");
  }

  if (!["FILM", "AD", "SOCIAL", "CAMPAIGN", "OTHER"].includes(input.projectType)) {
    errors.push("Project type is invalid.");
  }

  if (!input.character?.name?.trim()) {
    errors.push("Character name is required.");
  }

  if (
    !input.character?.identity ||
    typeof input.character.identity !== "object" ||
    Array.isArray(input.character.identity)
  ) {
    errors.push("Character identity must be an object.");
  }

  if (
    !input.character?.visualDNA ||
    typeof input.character.visualDNA !== "object" ||
    Array.isArray(input.character.visualDNA)
  ) {
    errors.push("Character visualDNA must be an object.");
  }

  if (!input.scene?.name?.trim()) {
    errors.push("Scene name is required.");
  }

  if (!input.scene?.description?.trim()) {
    errors.push("Scene description is required.");
  }

  if (!input.shot?.description?.trim()) {
    errors.push("Shot description is required.");
  }

  if (!input.artStyle?.trim()) {
    errors.push("Art style is required.");
  }

  if (
    input.negativeConstraints !== undefined &&
    (!Array.isArray(input.negativeConstraints) ||
      input.negativeConstraints.some((item) => typeof item !== "string" || !item.trim()))
  ) {
    errors.push("Negative constraints must be non-empty strings.");
  }

  return errors;
}

import { describe, expect, it } from "vitest";
import { buildPromptPack, validatePromptPackInput } from "../src/index.js";
import type { PromptPackInput } from "../src/index.js";

const validInput: PromptPackInput = {
  projectName: "Heroes of Kush",
  projectType: "FILM",
  character: {
    name: "Yaseen",
    identity: { role: "protagonist", version: 1 },
    visualDNA: { palette: "earth tones", silhouette: "athletic" }
  },
  scene: {
    name: "Temple entrance",
    description: "An ancient Kushite temple entrance at dawn."
  },
  shot: {
    description: "Medium shot of the character approaching the entrance.",
    camera: "Eye-level",
    lighting: "Soft dawn light"
  },
  artStyle: "Cinematic 3D animation",
  negativeConstraints: ["Do not change the character identity."]
};

describe("Prompt Pack Engine", () => {
  it("builds a structured prompt pack", () => {
    const pack = buildPromptPack(validInput);

    expect(pack.schemaVersion).toBe("1.0.0");
    expect(pack.project.name).toBe("Heroes of Kush");
    expect(pack.character.name).toBe("Yaseen");
    expect(pack.generationPrompt).toContain("Visual DNA reference");
    expect(pack.generationPrompt).toContain("Cinematic 3D animation");
    expect(pack.negativeConstraints).toContain(
      "Do not change the character identity."
    );
    expect(pack.qaChecklist.length).toBeGreaterThanOrEqual(4);
    expect(pack.provenance.identityInvented).toBe(false);
  });

  it("rejects missing required fields", () => {
    const invalidInput = {
      ...validInput,
      projectName: " ",
      artStyle: ""
    };

    expect(validatePromptPackInput(invalidInput)).toEqual(
      expect.arrayContaining([
        "Project name is required.",
        "Art style is required."
      ])
    );

    expect(() => buildPromptPack(invalidInput)).toThrow(
      "Invalid Prompt Pack input"
    );
  });

  it("does not mutate the input", () => {
    const before = JSON.stringify(validInput);

    buildPromptPack(validInput);

    expect(JSON.stringify(validInput)).toBe(before);
  });
});

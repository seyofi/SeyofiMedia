import { describe, expect, it } from "vitest";
import { buildAdvertisingPromptPack } from "../src/advertising-prompt-pack.js";

function validRequest(): {
  projectName: string;
  productDescription: string;
  characterName: string;
  characterIdentity: Record<string, unknown>;
  characterVisualDNA: Record<string, unknown>;
  sceneDescription: string;
  shotDescription: string;
  artStyle: string;
  camera: string;
  lighting: string;
} {
  return {
    projectName: "Laini Hair Brush Campaign",
    productDescription: "Heated hair straightening brush with adjustable temperatures.",
    characterName: "Campaign Model",
    characterIdentity: {
      role: "Product demonstrator"
    },
    characterVisualDNA: {
      referenceStatus: "User supplied"
    },
    sceneDescription: "A clean studio product demonstration.",
    shotDescription: "Medium shot showing the model and product.",
    artStyle: "Photorealistic commercial photography",
    camera: "Eye-level camera",
    lighting: "Soft studio lighting"
  };
}

describe("buildAdvertisingPromptPack", () => {
  it("includes the product description in the output and generation prompt", () => {
    const request = validRequest();
    const pack = buildAdvertisingPromptPack(request);

    expect(pack.project.type).toBe("AD");
    expect(pack.product.description).toBe(request.productDescription);
    expect(pack.generationPrompt).toContain(request.productDescription);
    expect(pack.provenance.identityInvented).toBe(false);
  });

  it("rejects an empty product description", () => {
    const request = validRequest();
    request.productDescription = " ";

    expect(() => buildAdvertisingPromptPack(request)).toThrow("A product description is required.");
  });

  it("rejects empty character identity data", () => {
    const request = validRequest();
    request.characterIdentity = {};

    expect(() => buildAdvertisingPromptPack(request)).toThrow(
      "Character identity must be supplied explicitly."
    );
  });

  it("rejects empty visual DNA data", () => {
    const request = validRequest();
    request.characterVisualDNA = {};

    expect(() => buildAdvertisingPromptPack(request)).toThrow(
      "Character visual DNA must be supplied explicitly."
    );
  });

  it("does not mutate the request data", () => {
    const request = validRequest();
    const original = structuredClone(request);

    buildAdvertisingPromptPack(request);

    expect(request).toEqual(original);
  });
});

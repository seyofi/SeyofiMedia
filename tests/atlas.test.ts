import { existsSync, readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import "../apps/atlas/composer.js";

type Option = { id: string; subject?: string };
type Atlas = {
  options: Record<"subject" | "style" | "setting" | "light" | "pose" | "shot" | "ratio", Option[]>;
  compose: (choice: Record<string, string>) => {
    prompt: string;
    negative: string;
    full: string;
  };
};

const read = (file: string) =>
  readFileSync(new URL(`../apps/atlas/${file}`, import.meta.url), "utf8");
const atlas = (globalThis as unknown as { KushAtlas: Atlas }).KushAtlas;
const base = {
  mode: "image",
  subject: "archer",
  style: "real",
  setting: "nile",
  light: "golden",
  pose: "portrait",
  shot: "release",
  ratio: "4:5"
};
const views = {
  archer: { pose: "portrait", shot: "release" },
  city: { pose: "wide", shot: "glide" },
  pottery: { pose: "still", shot: "orbit" }
};

function choose(group: string, option: Option) {
  const subject = (
    group === "subject" ? option.id : (option.subject ?? "archer")
  ) as keyof typeof views;
  const mode = group === "shot" ? "video" : "image";

  return { ...base, ...views[subject], subject, mode, [group]: option.id };
}

describe("KUSH ATLAS prompt composer", () => {
  it("composes every option into a prompt with its restrictions", () => {
    for (const [group, options] of Object.entries(atlas.options)) {
      for (const option of options) {
        const result = atlas.compose(choose(group, option));

        expect(result.prompt).toContain("Kerma");
        expect(result.negative).toContain("text");
        expect(result.full).toContain("Avoid:");
        expect(result.full).not.toMatch(/undefined|pixar|disney|last of us/i);
      }
    }
  });

  it("uses the view for images and the camera move for video", () => {
    expect(atlas.compose(base).prompt).not.toContain("Video shot");
    expect(atlas.compose({ ...base, mode: "video" }).prompt).toContain("Video shot");
  });

  it("keeps generators from drawing the Deffufa as a ziggurat", () => {
    for (const choice of [
      { ...base, setting: "deffufa" },
      { ...base, subject: "city", pose: "wide" }
    ]) {
      const result = atlas.compose(choice);

      expect(result.prompt).toContain("rectangular block");
      expect(result.negative).toContain("ziggurat");
    }
  });

  it("rejects an unknown option or one from another subject", () => {
    expect(() => atlas.compose({ ...base, style: "missing" })).toThrow("Unknown style option");
    expect(() => atlas.compose({ ...base, subject: "pottery" })).toThrow("does not apply");
  });

  it("keeps the page honest about its documentation level", () => {
    const page = read("kerma.html");

    expect(page).toContain("not every statement is yet linked to a specific citation");
    expect(page).toContain("AI-generated reconstruction");
  });
});

describe("KUSH ATLAS pages", () => {
  const pages = ["index.html", "kerma.html"];

  it.each(pages)("%s is English, signed, and ships its images", (file) => {
    const page = read(file);
    const images = [...page.matchAll(/src="(images\/[^"]+)"/g)].map((m) => m[1]);

    expect(page).toContain('<html lang="en"');
    expect(page).toContain("© 2026 Seyofi Intelligent Core. All rights reserved.");
    expect(images.length).toBeGreaterThan(0);

    for (const image of images) {
      expect(existsSync(new URL(`../apps/atlas/${image}`, import.meta.url)), image).toBe(true);
    }
  });

  it("has no broken links between sections", () => {
    for (const file of pages) {
      for (const [, target, anchor] of read(file).matchAll(/href="([\w.-]*\.html)?#([\w-]+)"/g)) {
        expect(read(target ?? file), `${file} -> ${target ?? ""}#${anchor}`).toContain(
          `id="${anchor}"`
        );
      }
    }
  });

  it("contains no Arabic text or unfilled placeholders", () => {
    for (const file of [...pages, "composer.js", "app.js"]) {
      expect(read(file), file).not.toMatch(/\p{Script=Arabic}|\{\{/u);
    }
  });
});

describe("KUSH ATLAS visual identity", () => {
  const root = read("styles.css").match(/:root \{([^}]*)\}/)?.[1] ?? "";
  const tokens = Object.fromEntries(
    [...root.matchAll(/--([\w-]+): (#[0-9a-f]{6});/g)].map((m) => [m[1], m[2]])
  );

  function luminance(hex: string) {
    const [red, green, blue] = [1, 3, 5].map((start) => {
      const channel = Number.parseInt(hex.slice(start, start + 2), 16) / 255;
      return channel <= 0.03928 ? channel / 12.92 : ((channel + 0.055) / 1.055) ** 2.4;
    });

    return 0.2126 * (red ?? 0) + 0.7152 * (green ?? 0) + 0.0722 * (blue ?? 0);
  }

  it.each([
    ["ink", "bg"],
    ["ink", "surface"],
    ["muted", "bg"],
    ["muted", "surface"],
    ["primary", "surface"],
    ["on-primary", "primary"]
  ])("keeps %s readable on %s (WCAG AA)", (text, background) => {
    const [light, dark] = [tokens[text], tokens[background]]
      .map((value) => luminance(value ?? ""))
      .sort((a, b) => b - a);

    expect(((light ?? 0) + 0.05) / ((dark ?? 0) + 0.05)).toBeGreaterThanOrEqual(4.5);
  });
});

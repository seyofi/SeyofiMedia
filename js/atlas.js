// Kush Atlas prompt engine. Each kingdom (or the series page) registers its option groups,
// and compose() turns one choice per group into a prompt and its list of exclusions.
// A classic script (no import/export) so the pages also work when opened as files.
(() => {
  const books = {};

  function register(id, groups) {
    books[id] = groups;
  }

  function options(id) {
    const groups = books[id];

    if (!groups) {
      throw new Error(`Unknown atlas: ${id}`);
    }

    return groups;
  }

  function pick(id, group, value) {
    const found = options(id)[group].find((option) => option.id === value);

    if (!found) {
      throw new Error(`Unknown ${group} option in ${id}: ${value}`);
    }

    return found;
  }

  // A view or camera move with a subject applies to that subject only; one without applies to all.
  function fits(option, subject) {
    return !option.subject || option.subject === subject;
  }

  function compose(id, { mode, subject, style, setting, light, pose, shot, ratio }) {
    const chosen = pick(id, "subject", subject);
    const view = mode === "video" ? pick(id, "shot", shot) : pick(id, "pose", pose);

    if (!fits(view, chosen.id)) {
      throw new Error(`Option ${view.id} does not apply to ${chosen.id}`);
    }

    // Places such as a city or a temple are their own setting.
    const place = chosen.ownSetting ? undefined : pick(id, "setting", setting);
    const look = pick(id, "style", style);
    const parts = [
      chosen.prompt,
      mode === "video" ? `${view.prompt}. ${chosen.keep}` : view.prompt,
      place?.prompt,
      pick(id, "light", light).prompt,
      look.prompt,
      `Aspect ratio ${pick(id, "ratio", ratio).id}`
    ];
    const prompt = `${parts.filter(Boolean).join(". ")}.`;
    const negative = [chosen.negative, place?.negative, look.negative].filter(Boolean).join(", ");

    return { prompt, negative, full: `${prompt}\n\nAvoid: ${negative}.` };
  }

  // Shared groups: the same frames, lights and styles serve every kingdom.
  const ratio = [
    { id: "4:5", en: "4:5 post", ar: "4:5 منشور" },
    { id: "1:1", en: "1:1 square", ar: "1:1 مربع" },
    { id: "16:9", en: "16:9 wide", ar: "16:9 عريض" },
    { id: "9:16", en: "9:16 reels", ar: "9:16 ريلز" }
  ];

  const light = [
    { id: "golden", en: "Golden hour", ar: "الساعة الذهبية", prompt: "Warm golden hour sunlight, soft dust" },
    { id: "morning", en: "Morning", ar: "الصباح", prompt: "Soft warm morning light" },
    { id: "midday", en: "Midday", ar: "الظهيرة", prompt: "Hard midday sun, short natural shadows" },
    { id: "fire", en: "Firelight", ar: "ضوء النار", prompt: "Night, lit only by firelight and oil lamps" },
    { id: "moon", en: "Moonlight", ar: "ضوء القمر", prompt: "Night, cool natural moonlight" }
  ];

  const style = [
    {
      id: "real",
      en: "Photoreal",
      ar: "واقعي",
      prompt: "Photorealistic documentary reconstruction, natural surface detail, historically grounded, cinematic 8K, deliberate lighting, soft contrast",
      negative: "cartoon, anime, glossy skin"
    },
    {
      id: "animation",
      en: "3D animation",
      ar: "رسوم ثلاثية الأبعاد",
      prompt: "Stylized 3D animated feature film look, soft global illumination, family friendly",
      negative: "oversized eyes, anime, unrealistic colors"
    },
    {
      id: "game",
      en: "Video game",
      ar: "لعبة فيديو",
      prompt: "High-end video game render, physically based materials, volumetric light",
      negative: "glowing effects, chrome, polished leather"
    },
    {
      id: "illustration",
      en: "2D illustration",
      ar: "رسم ثنائي الأبعاد",
      prompt: "Museum-quality 2D historical illustration, clean line art, earth palette, educational",
      negative: "manga, superhero comic, exaggerated anatomy, neon colors"
    },
    {
      id: "pixel",
      en: "Pixel art",
      ar: "بكسل آرت",
      prompt: "Premium pixel art game asset, readable silhouette, limited earth-tone palette",
      negative: "photorealism, blur, neon palette"
    }
  ];

  globalThis.KushAtlas = { register, options, compose, fits, shared: { ratio, light, style } };
})();

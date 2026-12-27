// رحلة أبطال كوش (Kush Heroes Journey): the series' children and places, in the series'
// own look, the Nubian Shadow style. Character designs and episode places come from the
// series production bible (v2.0); the places link to the matching Kush Atlas kingdoms.
(() => {
  const { register, shared } = globalThis.KushAtlas;

  const yaseen =
    "YASEEN, a 10-year-old Sudanese boy, warm dark brown skin (#7B4F2E), short tight curly black hair, energetic, khaki explorer shirt with a chest pocket, beige cargo pants, brown backpack, small black vlog camera on a green strap around his neck";
  const mira =
    "MIRA, an 8-year-old Sudanese girl, medium warm brown skin (#A0714F), neat twin braids tied with gold bands, round copper-framed glasses, white shirt with a yellow cardigan, brown skirt, small book bag, calm and intelligent";
  const ziad =
    "ZIAD, a 3-year-old Sudanese toddler, very dark brown skin (#5C3317), very short soft black hair, white shirt, orange shorts, red sneakers, holding a small yellow toy car, playful and expressive";
  const kidsNegative =
    "realistic photo of real children, adult proportions, glamour styling, makeup, scary faces, extra fingers, distorted hands";

  register("heroes", {
    subject: [
      { id: "yaseen", en: "Yaseen", ar: "ياسين", prompt: yaseen, negative: kidsNegative, keep: "Keep Yaseen's face, hair, clothes and camera identical throughout, no morphing" },
      { id: "mira", en: "Mira", ar: "ميرا", prompt: mira, negative: kidsNegative, keep: "Keep Mira's face, braids, glasses and clothes identical throughout, no morphing" },
      { id: "ziad", en: "Ziad", ar: "زياد", prompt: ziad, negative: kidsNegative, keep: "Keep Ziad's face, clothes and toy car identical throughout, no morphing" },
      {
        id: "trio",
        en: "All three",
        ar: "الثلاثة معاً",
        prompt: `The three Kush Heroes together: ${yaseen}; ${mira}; ${ziad}. Height order: Yaseen tallest, Mira middle, Ziad about half Yaseen's height`,
        negative: kidsNegative,
        keep: "Keep all three designs identical throughout, no morphing, no swapping of clothes"
      },
      {
        id: "hala",
        en: "Dr. Hala",
        ar: "د. هالة",
        prompt:
          "DR. HALA, a 42-year-old Sudanese archaeologist and professor, tall, dark brown skin, short hair under a colourful geometric headscarf in ochre and burgundy, khaki field jacket with many pockets, sunglasses pushed up on her head, sturdy leather boots, always carrying a yellow notebook, warm and encouraging",
        negative: "glamour styling, lab coat, pale skin, European features",
        keep: "Keep Dr. Hala's face, headscarf and jacket identical throughout, no morphing"
      }
    ],
    style: [
      {
        id: "nubian",
        en: "Nubian Shadow",
        ar: "الظل النوبي",
        prompt:
          "Nubian Shadow animation style: cel-shaded 3D characters with bold warm-black outlines (thicker on near objects, thinner far away), three-tone shading only (full light, mid shadow, deep shadow, no soft gradients), a constant golden rim light on the characters outdoors, backgrounds hand-painted in dry watercolour and gouache with foreground, midground and background layers, master sand-gold palette (#D4A840), historically accurate details in the backgrounds",
        negative: "photorealism, soft airbrushed gradients, anime, chibi, neon colours"
      },
      {
        id: "pixar",
        en: "Feature 3D",
        ar: "ثلاثي الأبعاد سينمائي",
        prompt: "High-end 3D animated feature film look, soft global illumination, warm Nubian colour grading, cinematic rim lighting, family friendly",
        negative: "photorealism, anime, uncanny faces"
      },
      {
        id: "storybook",
        en: "Storybook 2D",
        ar: "رسم قصص الأطفال",
        prompt: "Children's picture-book illustration, hand-painted gouache, soft paper texture, warm earth palette",
        negative: "photorealism, 3D render, manga"
      }
    ],
    setting: [
      { id: "meroe", en: "Meroe pyramids", ar: "أهرامات مروي", prompt: "Setting (Episode 1): the pyramids of Meroe, steep narrow sandstone pyramids (much steeper than Egyptian ones) with small chapels facing east, golden desert, scattered acacia trees; inscriptions are Meroitic script, not Egyptian hieroglyphs", negative: "Giza pyramids, Egyptian hieroglyphs" },
      { id: "barkal", en: "Jebel Barkal", ar: "جبل البركل", prompt: "Setting (Episode 2): Jebel Barkal near Karima, a flat-topped sandstone mesa about 100 metres high with a tall free-standing rock pinnacle, the ruined temple of Amun at its foot, the Nile and palm groves behind", negative: "pointed mountain, cave entrance" },
      { id: "suakin", en: "Suakin", ar: "سواكن", prompt: "Setting (Episode 3): the ruined coral-stone town of Suakin on the Red Sea coast, narrow alleys between walls of cut coral blocks, carved wooden doors and mashrabiya windows, turquoise sea beyond", negative: "intact modern buildings, tropical beach resort" },
      { id: "musawwarat", en: "Musawwarat", ar: "المصورات الصفراء", prompt: "Setting (Episode 4): the open-air sandstone Great Enclosure of Musawwarat es-Sufra, low walls, courtyards and ramps under open sky, carved elephant reliefs", negative: "dark tunnels, underground maze" },
      { id: "dinder", en: "Dinder park", ar: "محمية الدندر", prompt: "Setting (Episode 5): Dinder National Park, acacia savanna woodland, tall grass, red soil paths, a seasonal water hole", negative: "jungle rainforest, snow" },
      { id: "sheet", en: "Reference sheet", ar: "ورقة مرجعية", prompt: "Setting: clean white background, character design sheet layout with annotation lines" }
    ],
    light: [
      { id: "golden", en: "Golden morning", ar: "صباح ذهبي", prompt: "Warm golden morning light" },
      { id: "midday", en: "Midday", ar: "الظهيرة", prompt: "Bright midday sun, strong graphic shadows" },
      { id: "sunset", en: "Magic hour", ar: "الغروب", prompt: "Crimson magic-hour sunset light" },
      { id: "beam", en: "Temple sunbeam", ar: "شعاع في المعبد", prompt: "A single beam of sunlight entering a temple doorway, dust particles in the light" },
      { id: "dapple", en: "Dappled shade", ar: "ظل الأشجار", prompt: "Dappled light through tree canopy, cool green shadows" }
    ],
    pose: [
      { id: "turnaround", en: "Turnaround sheet", ar: "ورقة دوران", prompt: "Character turnaround sheet: front, side and back views plus a close-up of the face" },
      { id: "expressions", en: "Expressions", ar: "التعابير", prompt: "Expression sheet: six head studies, excited, thinking, surprised, calm smile, worried, laughing" },
      { id: "explore", en: "Exploring", ar: "يستكشفون", prompt: "Wide shot, exploring the site, small against the monuments to show scale" },
      { id: "discover", en: "Discovery", ar: "لحظة الاكتشاف", prompt: "Medium close-up, the moment of discovery, eyes wide, pointing at a carved detail" },
      { id: "vlog", en: "Vlog shot", ar: "لقطة فلوق", prompt: "Selfie-style vlog shot from Yaseen's camera, slightly wide lens, the site behind" }
    ],
    shot: [
      { id: "pushin", en: "Slow push-in", ar: "اقتراب بطيء", prompt: "Animated shot, 5 seconds: slow push-in to a close-up as the expression changes to wonder" },
      { id: "track", en: "Tracking walk", ar: "تتبّع المشي", prompt: "Animated shot, 6 seconds: camera tracks beside the characters as they walk and talk" },
      { id: "reveal", en: "Rising reveal", ar: "كشف صاعد", prompt: "Animated shot, 6 seconds: camera rises behind the characters to reveal the whole site" },
      { id: "vlog", en: "Vlog moment", ar: "لحظة فلوق", prompt: "Animated shot, 5 seconds: handheld vlog camera, Yaseen talks to the lens and turns it to show the site" }
    ],
    ratio: [
      { id: "16:9", en: "16:9 episode", ar: "16:9 حلقة" },
      { id: "9:16", en: "9:16 reels", ar: "9:16 ريلز" },
      { id: "1:1", en: "1:1 square", ar: "1:1 مربع" },
      { id: "4:5", en: "4:5 post", ar: "4:5 منشور" }
    ]
  });
})();

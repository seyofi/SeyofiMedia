// Prompt options and composer for three Kerma subjects: the archer (SD-KER-CHR-010), the city
// and the pottery. Sources: content/kush-atlas/timeline/ERA_003_KERMA.
// A classic script (no import/export) so the page also works when opened as a file.
(() => {
  // The Western Deffufa is one rectangular mud-brick mass. Generators tend to draw a ziggurat.
  const deffufa =
    "the Western Deffufa, one massive solid rectangular block of sun-dried mudbrick with gently sloping walls and a flat top";
  const notDeffufa = "ziggurat, stepped pyramid, tiered terraces, Egyptian pylon temple";

  const options = {
    subject: [
      {
        id: "archer",
        label: "The archer",
        prompt:
          "A male archer from the ancient Kingdom of Kerma (c. 2500-1500 BCE), indigenous Nubian of present-day northern Sudan, deep brown skin, lean athletic build, tightly coiled black hair with short braids, calm focused expression, leather kilt over a wrapped linen waist garment, leather belt, handmade long wooden bow, reed arrows in a leather quiver, copper knife, barefoot, sun-weathered dusty skin, handmade and naturally worn materials",
        negative:
          "modern clothing, armor, helmet, steel, iron sword, firearms, plastic, synthetic fabric, modern hairstyle, modern shoes, Egyptian royal crown, Roman armor, magic, sci-fi, watermark, text",
        keep: "Keep the same face, clothing and weapons throughout, no morphing"
      },
      {
        id: "city",
        label: "The city",
        prompt: `The ancient town of Kerma in present-day northern Sudan (c. 2500-1500 BCE): ${deffufa}, surrounded by low mudbrick houses, workshops, granaries and an enclosure wall, roofs of timber, palm and mud, Nubian townspeople in linen and leather`,
        negative: `${notDeffufa}, stone columns, modern buildings, concrete, glass, vehicles, power lines, watermark, text`,
        keep: "Keep the architecture identical throughout, no morphing"
      },
      {
        id: "pottery",
        label: "The pottery",
        prompt:
          "A Classic Kerma beaker from ancient Nubia: thin-walled handmade pottery with a flaring rim, glossy black upper body, a mottled silvery-grey band and a red-brown base",
        negative:
          "porcelain, ceramic glaze, painted figures, Greek pottery, handles, modern ceramics, watermark, text",
        keep: "Keep the vessel shape and colours identical throughout, no morphing"
      }
    ],
    style: [
      {
        id: "real",
        label: "Photoreal",
        prompt:
          "Photorealistic documentary reconstruction, natural surface detail, historically grounded",
        negative: "cartoon, anime, glossy skin"
      },
      {
        id: "animation",
        label: "3D animation",
        prompt: "Stylized 3D animated feature film look, soft global illumination, family friendly",
        negative: "oversized eyes, anime, unrealistic colors"
      },
      {
        id: "game",
        label: "Video game",
        prompt: "High-end video game render, physically based materials, volumetric light",
        negative: "glowing effects, chrome, polished leather"
      },
      {
        id: "illustration",
        label: "2D illustration",
        prompt:
          "Museum-quality 2D historical illustration, clean line art, earth palette, educational",
        negative: "manga, superhero comic, exaggerated anatomy, neon colors"
      },
      {
        id: "pixel",
        label: "Pixel art",
        prompt: "Premium pixel art game asset, readable silhouette, limited earth-tone palette",
        negative: "photorealism, blur, neon palette"
      }
    ],
    setting: [
      {
        id: "settlement",
        label: "Mudbrick town",
        prompt: "Setting: a Kerma mudbrick settlement, compacted earth ground"
      },
      {
        id: "deffufa",
        label: "By the Deffufa",
        prompt: `Setting: in front of ${deffufa}`,
        negative: notDeffufa
      },
      {
        id: "nile",
        label: "Nile bank",
        prompt: "Setting: the bank of the Nile, acacia trees and green seasonal floodplain"
      },
      {
        id: "savannah",
        label: "Dry savannah",
        prompt: "Setting: dry savannah at the edge of the Nile Valley"
      },
      { id: "plain", label: "Plain backdrop", prompt: "Setting: plain neutral background" }
    ],
    light: [
      { id: "golden", label: "Golden hour", prompt: "Warm golden hour sunlight, soft dust" },
      { id: "morning", label: "Morning", prompt: "Soft warm morning light" },
      { id: "midday", label: "Midday", prompt: "Hard midday sun, short natural shadows" },
      { id: "fire", label: "Firelight", prompt: "Night, lit only by firelight" },
      { id: "moon", label: "Moonlight", prompt: "Night, cool natural moonlight" }
    ],
    pose: [
      {
        id: "portrait",
        subject: "archer",
        label: "Portrait",
        prompt: "Head-and-shoulders portrait at eye level, 85mm lens, shallow depth of field"
      },
      {
        id: "turnaround",
        subject: "archer",
        label: "Turnaround sheet",
        prompt:
          "Full-body character reference sheet with front, side and back views, neutral standing pose, 70mm lens"
      },
      {
        id: "draw",
        subject: "archer",
        label: "Drawing the bow",
        prompt: "Full body side view drawing the bow with an arrow nocked, 50mm lens"
      },
      {
        id: "guard",
        subject: "archer",
        label: "On guard",
        prompt: "Standing guard, bow held at his side, low camera angle, 35mm lens"
      },
      {
        id: "wide",
        subject: "city",
        label: "Wide view",
        prompt: "Wide establishing view from a low hill, the Nile behind the town, 24mm lens"
      },
      {
        id: "street",
        subject: "city",
        label: "Street level",
        prompt: "Eye-level view down a sandy lane toward the Deffufa, 35mm lens"
      },
      {
        id: "aerial",
        subject: "city",
        label: "From above",
        prompt: "High three-quarter aerial view showing the town layout and the enclosure wall"
      },
      {
        id: "still",
        subject: "pottery",
        label: "Museum still life",
        prompt: "Single vessel centred at eye level, museum still life, 100mm macro lens"
      },
      {
        id: "group",
        subject: "pottery",
        label: "Group of three",
        prompt: "Three vessels of different sizes arranged on a reed mat, 70mm lens"
      },
      {
        id: "hands",
        subject: "pottery",
        label: "In the maker's hands",
        prompt: "Close view of a Nubian potter's hands burnishing the vessel with a smooth pebble"
      }
    ],
    shot: [
      {
        id: "pushin",
        subject: "archer",
        label: "Slow push-in",
        prompt:
          "Video shot, 5 seconds: slow push-in toward his face as he lifts his eyes to the horizon, dust drifting"
      },
      {
        id: "release",
        subject: "archer",
        label: "Arrow release",
        prompt:
          "Video shot, 5 seconds: locked side camera, he draws the bow in one smooth motion, holds, then releases the arrow"
      },
      {
        id: "walk",
        subject: "archer",
        label: "Tracking walk",
        prompt:
          "Video shot, 5 seconds: camera tracks beside him at walking pace, balanced gait, quiver moving naturally"
      },
      {
        id: "reveal",
        subject: "archer",
        label: "Rising reveal",
        prompt:
          "Video shot, 6 seconds: camera rises slowly from behind his shoulder to reveal the settlement and the landscape"
      },
      {
        id: "glide",
        subject: "city",
        label: "Aerial glide",
        prompt: "Video shot, 6 seconds: slow aerial glide from the Nile toward the Deffufa"
      },
      {
        id: "lane",
        subject: "city",
        label: "Walk the lane",
        prompt:
          "Video shot, 6 seconds: camera walks down a lane as townspeople pass, smoke rising from hearths"
      },
      {
        id: "orbit",
        subject: "pottery",
        label: "Slow orbit",
        prompt: "Video shot, 5 seconds: slow orbit around the vessel, light sliding over the surface"
      },
      {
        id: "macro",
        subject: "pottery",
        label: "Macro slide",
        prompt:
          "Video shot, 5 seconds: macro camera slides from the black rim down to the red base"
      }
    ],
    ratio: [
      { id: "4:5", label: "4:5 post" },
      { id: "1:1", label: "1:1 square" },
      { id: "16:9", label: "16:9 wide" },
      { id: "9:16", label: "9:16 reels" }
    ]
  };

  function pick(group, id) {
    const found = options[group].find((option) => option.id === id);

    if (!found) {
      throw new Error(`Unknown ${group} option: ${id}`);
    }

    return found;
  }

  function compose({ mode, subject, style, setting, light, pose, shot, ratio }) {
    const chosenSubject = pick("subject", subject);
    const chosenStyle = pick("style", style);
    const view = mode === "video" ? pick("shot", shot) : pick("pose", pose);

    if (view.subject !== chosenSubject.id) {
      throw new Error(`Option ${view.id} does not apply to ${chosenSubject.id}`);
    }

    // The city is its own setting.
    const place = chosenSubject.id === "city" ? undefined : pick("setting", setting);
    const parts = [
      chosenSubject.prompt,
      mode === "video" ? `${view.prompt}. ${chosenSubject.keep}` : view.prompt,
      place?.prompt,
      pick("light", light).prompt,
      chosenStyle.prompt,
      `Aspect ratio ${pick("ratio", ratio).id}`
    ];
    const prompt = `${parts.filter(Boolean).join(". ")}.`;
    const negative = [chosenSubject.negative, place?.negative, chosenStyle.negative]
      .filter(Boolean)
      .join(", ");

    return { prompt, negative, full: `${prompt}\n\nAvoid: ${negative}.` };
  }

  globalThis.KushAtlas = { options, compose };
})();

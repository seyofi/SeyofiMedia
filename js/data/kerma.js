// Kerma, c. 2500-1500 BCE: the archer (SD-KER-CHR-010), the city and the pottery.
// Sources: content/kush-atlas/timeline/ERA_003_KERMA on the main branch.
(() => {
  const { register, shared } = globalThis.KushAtlas;

  // The Western Deffufa is one rectangular mud-brick mass. Generators tend to draw a ziggurat.
  const deffufa =
    "the Western Deffufa, one massive solid rectangular block of sun-dried mudbrick with gently sloping walls and a flat top";
  const notDeffufa = "ziggurat, stepped pyramid, tiered terraces, Egyptian pylon temple";

  register("kerma", {
    subject: [
      {
        id: "archer",
        en: "The archer",
        ar: "الرامي",
        prompt:
          "A male archer from the ancient Kingdom of Kerma (c. 2500-1500 BCE), indigenous Nubian of present-day northern Sudan, deep brown skin, lean athletic build, tightly coiled black hair with short braids, calm focused expression, leather kilt over a wrapped linen waist garment, leather belt, handmade long wooden bow, reed arrows in a leather quiver, copper knife, barefoot, sun-weathered dusty skin, handmade and naturally worn materials",
        negative:
          "modern clothing, armor, helmet, steel, iron sword, firearms, plastic, synthetic fabric, modern hairstyle, modern shoes, Egyptian royal crown, Roman armor, magic, sci-fi, watermark, text",
        keep: "Keep the same face, clothing and weapons throughout, no morphing"
      },
      {
        id: "city",
        en: "The city",
        ar: "المدينة",
        ownSetting: true,
        prompt: `The ancient town of Kerma in present-day northern Sudan (c. 2500-1500 BCE): ${deffufa}, surrounded by low mudbrick houses, workshops, granaries and an enclosure wall, roofs of timber, palm and mud, Nubian townspeople in linen and leather`,
        negative: `${notDeffufa}, stone columns, modern buildings, concrete, glass, vehicles, power lines, watermark, text`,
        keep: "Keep the architecture identical throughout, no morphing"
      },
      {
        id: "pottery",
        en: "The pottery",
        ar: "الفخار",
        prompt:
          "A Classic Kerma beaker from ancient Nubia: thin-walled handmade pottery with a flaring rim, glossy black upper body, a mottled silvery-grey band and a red-brown base",
        negative:
          "porcelain, ceramic glaze, painted figures, Greek pottery, handles, modern ceramics, watermark, text",
        keep: "Keep the vessel shape and colours identical throughout, no morphing"
      }
    ],
    style: shared.style,
    setting: [
      { id: "settlement", en: "Mudbrick town", ar: "بلدة الطين", prompt: "Setting: a Kerma mudbrick settlement, compacted earth ground" },
      { id: "deffufa", en: "By the Deffufa", ar: "جنب الدفوفة", prompt: `Setting: in front of ${deffufa}`, negative: notDeffufa },
      { id: "nile", en: "Nile bank", ar: "ضفة النيل", prompt: "Setting: the bank of the Nile, acacia trees and green seasonal floodplain" },
      { id: "savannah", en: "Dry savannah", ar: "السافنا الجافة", prompt: "Setting: dry savannah at the edge of the Nile Valley" },
      { id: "plain", en: "Plain backdrop", ar: "خلفية سادة", prompt: "Setting: plain neutral background" }
    ],
    light: shared.light,
    pose: [
      { id: "portrait", subject: "archer", en: "Portrait", ar: "بورتريه", prompt: "Head-and-shoulders portrait at eye level, 85mm lens, shallow depth of field" },
      { id: "turnaround", subject: "archer", en: "Turnaround sheet", ar: "ورقة دوران", prompt: "Full-body character reference sheet with front, side and back views, neutral standing pose, 70mm lens" },
      { id: "draw", subject: "archer", en: "Drawing the bow", ar: "يشدّ القوس", prompt: "Full body side view drawing the bow with an arrow nocked, 50mm lens" },
      { id: "guard", subject: "archer", en: "On guard", ar: "في الحراسة", prompt: "Standing guard, bow held at his side, low camera angle, 35mm lens" },
      { id: "wide", subject: "city", en: "Wide view", ar: "منظر واسع", prompt: "Wide establishing view from a low hill, the Nile behind the town, 24mm lens" },
      { id: "street", subject: "city", en: "Street level", ar: "من الشارع", prompt: "Eye-level view down a sandy lane toward the Deffufa, 35mm lens" },
      { id: "aerial", subject: "city", en: "From above", ar: "من فوق", prompt: "High three-quarter aerial view showing the town layout and the enclosure wall" },
      { id: "still", subject: "pottery", en: "Museum still life", ar: "صورة متحفية", prompt: "Single vessel centred at eye level, museum still life, 100mm macro lens" },
      { id: "group", subject: "pottery", en: "Group of three", ar: "مجموعة من ثلاثة", prompt: "Three vessels of different sizes arranged on a reed mat, 70mm lens" },
      { id: "hands", subject: "pottery", en: "In the maker's hands", ar: "في يد الصانع", prompt: "Close view of a Nubian potter's hands burnishing the vessel with a smooth pebble" }
    ],
    shot: [
      { id: "pushin", subject: "archer", en: "Slow push-in", ar: "اقتراب بطيء", prompt: "Video shot, 5 seconds: slow push-in toward his face as he lifts his eyes to the horizon, dust drifting" },
      { id: "release", subject: "archer", en: "Arrow release", ar: "إطلاق السهم", prompt: "Video shot, 5 seconds: locked side camera, he draws the bow in one smooth motion, holds, then releases the arrow" },
      { id: "walk", subject: "archer", en: "Tracking walk", ar: "تتبّع المشي", prompt: "Video shot, 5 seconds: camera tracks beside him at walking pace, balanced gait, quiver moving naturally" },
      { id: "reveal", subject: "archer", en: "Rising reveal", ar: "كشف صاعد", prompt: "Video shot, 6 seconds: camera rises slowly from behind his shoulder to reveal the settlement and the landscape" },
      { id: "glide", subject: "city", en: "Aerial glide", ar: "انزلاق جوي", prompt: "Video shot, 6 seconds: slow aerial glide from the Nile toward the Deffufa" },
      { id: "lane", subject: "city", en: "Walk the lane", ar: "مشي في الزقاق", prompt: "Video shot, 6 seconds: camera walks down a lane as townspeople pass, smoke rising from hearths" },
      { id: "orbit", subject: "pottery", en: "Slow orbit", ar: "دوران بطيء", prompt: "Video shot, 5 seconds: slow orbit around the vessel, light sliding over the surface" },
      { id: "macro", subject: "pottery", en: "Macro slide", ar: "انزلاق ماكرو", prompt: "Video shot, 5 seconds: macro camera slides from the black rim down to the red base" }
    ],
    ratio: shared.ratio
  });
})();

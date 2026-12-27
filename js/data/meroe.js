// Meroe, c. 300 BCE-350 CE: a kandake (queen), the pyramids of Meroe and the Lion Temple of Naqa.
// Sources: UNESCO 1336 (Archaeological Sites of the Island of Meroe); Wikipedia: Meroë, Naqa.
(() => {
  const { register, shared } = globalThis.KushAtlas;

  const pyramids =
    "the royal pyramids of Meroe, dozens of steep narrow sandstone pyramids with sharply pointed profiles, many with damaged or missing tops, each with a small pylon-fronted offering chapel on its east side, standing in rows on low sandy ridges";
  const notPyramids = "Giza pyramids, wide shallow pyramid, smooth white casing, golden capstone, Mayan pyramid, stepped pyramid";
  const lionTemple =
    "the Lion Temple of Apedemak at Naqa, a small sandstone temple with a pylon gateway carved in relief with the king and the queen and the lion-headed god Apedemak, alone in open desert";

  register("meroe", {
    subject: [
      {
        id: "kandake",
        en: "The kandake",
        ar: "الكنداكة",
        prompt:
          "A Meroitic queen (kandake) of the Kingdom of Kush (c. 1st century CE), indigenous Nubian of present-day Sudan, deep brown skin, full commanding figure, wearing a long draped robe with a fringed sash, a broad beaded collar, heavy gold jewellery and armlets, a close-fitting crown with a uraeus, holding a ceremonial sword, as shown in the temple reliefs of Naqa, proud steady gaze",
        negative:
          "Cleopatra, Egyptian nemes headdress, Greek dress, pale skin, European features, slim fashion-model body, fantasy armor, modern clothing, watermark, text",
        keep: "Keep the same face, robe and jewellery throughout, no morphing"
      },
      {
        id: "pyramids",
        en: "The pyramids",
        ar: "الأهرامات",
        ownSetting: true,
        prompt: `${pyramids}, near the Nile in present-day Sudan, scattered acacia trees, red-brown desert sand`,
        negative: `${notPyramids}, modern buildings, tourists, vehicles, watermark, text`,
        keep: "Keep the shape and number of the pyramids identical throughout, no morphing"
      },
      {
        id: "temple",
        en: "The Lion Temple",
        ar: "معبد الأسد",
        ownSetting: true,
        prompt: `${lionTemple}, Meroitic period (1st century CE), present-day Sudan`,
        negative: "Greek temple, Roman columns, Egyptian sphinx with human head, modern buildings, vehicles, watermark, text",
        keep: "Keep the temple and its reliefs identical throughout, no morphing"
      }
    ],
    style: shared.style,
    setting: [
      { id: "city", en: "Royal city", ar: "المدينة الملكية", prompt: "Setting: the royal city of Meroe by the Nile, sandstone and red-brick buildings, palms" },
      { id: "pyramids", en: "By the pyramids", ar: "جنب الأهرامات", prompt: `Setting: in front of ${pyramids}`, negative: notPyramids },
      { id: "naqa", en: "Naqa temple", ar: "معبد النقعة", prompt: `Setting: in front of ${lionTemple}` },
      { id: "court", en: "Palace court", ar: "ساحة القصر", prompt: "Setting: a palace courtyard with sandstone columns and painted plaster walls" },
      { id: "plain", en: "Plain backdrop", ar: "خلفية سادة", prompt: "Setting: plain neutral background" }
    ],
    light: shared.light,
    pose: [
      { id: "portrait", subject: "kandake", en: "Portrait", ar: "بورتريه", prompt: "Head-and-shoulders portrait at eye level, 85mm lens, shallow depth of field" },
      { id: "turnaround", subject: "kandake", en: "Turnaround sheet", ar: "ورقة دوران", prompt: "Full-body character reference sheet with front, side and back views, neutral standing pose, 70mm lens" },
      { id: "sword", subject: "kandake", en: "Raising the sword", ar: "ترفع السيف", prompt: "Full body, raising the ceremonial sword, low camera angle, 35mm lens" },
      { id: "throne", subject: "kandake", en: "Enthroned", ar: "على العرش", prompt: "Seated on a carved throne, frontal view, 50mm lens" },
      { id: "wide", subject: "pyramids", en: "Wide view", ar: "منظر واسع", prompt: "Wide establishing view of the pyramid field from a nearby dune, 24mm lens" },
      { id: "row", subject: "pyramids", en: "Along the row", ar: "على طول الصف", prompt: "Eye-level view along one row of pyramids and their chapels, 35mm lens" },
      { id: "aerial", subject: "pyramids", en: "From above", ar: "من فوق", prompt: "High aerial view of the cemetery on its ridge" },
      { id: "gate", subject: "temple", en: "The gateway", ar: "البوابة", prompt: "Frontal view of the carved pylon gateway, 35mm lens" },
      { id: "relief", subject: "temple", en: "Relief close-up", ar: "النقش عن قرب", prompt: "Close view of the carved relief of the lion-headed god, raking light, 100mm macro lens" }
    ],
    shot: [
      { id: "pushin", subject: "kandake", en: "Slow push-in", ar: "اقتراب بطيء", prompt: "Video shot, 5 seconds: slow push-in toward her face as she turns her head" },
      { id: "walk", subject: "kandake", en: "Royal walk", ar: "مشية ملكية", prompt: "Video shot, 6 seconds: camera tracks in front of her as she walks forward, robe and sash moving naturally" },
      { id: "glide", subject: "pyramids", en: "Aerial glide", ar: "انزلاق جوي", prompt: "Video shot, 6 seconds: slow aerial glide along the ridge of pyramids" },
      { id: "sunset", subject: "pyramids", en: "Sunset turn", ar: "دوران الغروب", prompt: "Video shot, 6 seconds: slow orbit around one pyramid as the sun sets behind it" },
      { id: "approach", subject: "temple", en: "Desert approach", ar: "اقتراب من الصحراء", prompt: "Video shot, 6 seconds: camera moves slowly across the desert toward the temple gateway" },
      { id: "rake", subject: "temple", en: "Light on relief", ar: "الضوء على النقش", prompt: "Video shot, 5 seconds: macro camera slides across the relief as low sunlight rakes over it" }
    ],
    ratio: shared.ratio
  });
})();

// Napata, c. 900-270 BCE: a Kushite king, Jebel Barkal with the Amun temple, and the royal pyramids.
// Sources: UNESCO 1073 (Gebel Barkal and the Sites of the Napatan Region); The Met 2002.8
// (kneeling Kushite king: cap crown, double uraeus, ram's-head amulets); Wikipedia: Jebel Barkal,
// Twenty-fifth Dynasty of Egypt.
(() => {
  const { register, shared } = globalThis.KushAtlas;

  const barkal =
    "Jebel Barkal, a lone flat-topped sandstone mesa about 100 metres high rising from the desert beside the Nile, with a tall free-standing rock pinnacle at one corner of its cliff face";
  const notBarkal = "pointed mountain, volcano, snowy peak, cave entrance, jungle";
  const pyramid =
    "small steep-sided Kushite royal pyramids of sandstone blocks, much narrower and steeper than the pyramids of Giza, each with a small offering chapel with a pylon-shaped doorway built against its east side";
  const notPyramid = "Giza pyramids, wide shallow pyramid, smooth white casing, golden capstone, Mayan pyramid, stepped pyramid";

  register("napata", {
    subject: [
      {
        id: "king",
        en: "The king",
        ar: "الملك",
        prompt:
          "A Kushite king of Napata (c. 750-650 BCE), indigenous Nubian of present-day northern Sudan, deep brown skin, strong dignified face, wearing the close-fitting Kushite cap crown with a double uraeus (two rearing cobras) at the brow, a cord necklace with gold ram's-head amulets, ram's-head earrings, a pleated linen kilt with a decorated belt, broad beaded collar, gold armlets, holding a staff, regal calm expression",
        negative:
          "Egyptian nemes headdress, pharaoh beard, pale skin, European features, medieval crown, Roman armor, iron sword, modern clothing, watermark, text",
        keep: "Keep the same face, crown and jewellery throughout, no morphing"
      },
      {
        id: "mountain",
        en: "Jebel Barkal",
        ar: "جبل البركل",
        ownSetting: true,
        prompt: `${barkal}; at its foot the sandstone columns and courtyards of the great temple of Amun of Napata, an avenue of ram-headed sphinxes, Kushite priests in white linen, palm groves along the Nile`,
        negative: `${notBarkal}, Greek temple, Roman columns, modern buildings, vehicles, power lines, watermark, text`,
        keep: "Keep the mountain and the temple identical throughout, no morphing"
      },
      {
        id: "pyramids",
        en: "The royal pyramids",
        ar: "الأهرامات الملكية",
        ownSetting: true,
        prompt: `A royal cemetery of the Kingdom of Kush near Napata, present-day northern Sudan: ${pyramid}, standing close together on a desert plateau, sand drifting against their bases`,
        negative: `${notPyramid}, modern buildings, tourists, vehicles, watermark, text`,
        keep: "Keep the shape and number of the pyramids identical throughout, no morphing"
      }
    ],
    style: shared.style,
    setting: [
      { id: "barkal", en: "At Jebel Barkal", ar: "عند جبل البركل", prompt: `Setting: at the foot of ${barkal}`, negative: notBarkal },
      { id: "temple", en: "Amun temple", ar: "معبد آمون", prompt: "Setting: a sandstone temple courtyard with columns and carved reliefs, the temple of Amun of Napata" },
      { id: "nile", en: "Nile bank", ar: "ضفة النيل", prompt: "Setting: the bank of the Nile near Napata, date palms and green fields" },
      { id: "pyramids", en: "Pyramid field", ar: "حقل الأهرامات", prompt: `Setting: a royal cemetery of ${pyramid}`, negative: notPyramid },
      { id: "plain", en: "Plain backdrop", ar: "خلفية سادة", prompt: "Setting: plain neutral background" }
    ],
    light: shared.light,
    pose: [
      { id: "portrait", subject: "king", en: "Portrait", ar: "بورتريه", prompt: "Head-and-shoulders portrait at eye level, 85mm lens, shallow depth of field" },
      { id: "turnaround", subject: "king", en: "Turnaround sheet", ar: "ورقة دوران", prompt: "Full-body character reference sheet with front, side and back views, neutral standing pose, 70mm lens" },
      { id: "kneel", subject: "king", en: "Offering kneel", ar: "راكع بالقربان", prompt: "Kneeling on one knee, presenting two small offering jars, side view, 50mm lens" },
      { id: "throne", subject: "king", en: "Enthroned", ar: "على العرش", prompt: "Seated on a carved throne, frontal view, low camera angle, 35mm lens" },
      { id: "wide", subject: "mountain", en: "Wide view", ar: "منظر واسع", prompt: "Wide establishing view across the Nile toward the mountain, 24mm lens" },
      { id: "avenue", subject: "mountain", en: "Sphinx avenue", ar: "طريق الكباش", prompt: "Eye-level view down the avenue of ram-headed sphinxes toward the temple gate, 35mm lens" },
      { id: "pinnacle", subject: "mountain", en: "The pinnacle", ar: "القمة الصخرية", prompt: "Low angle view up the cliff to the free-standing rock pinnacle, 50mm lens" },
      { id: "row", subject: "pyramids", en: "Row of pyramids", ar: "صف الأهرامات", prompt: "Eye-level view along a row of pyramids, 35mm lens" },
      { id: "chapel", subject: "pyramids", en: "Offering chapel", ar: "معبد القرابين", prompt: "Close view of one offering chapel doorway at the foot of a pyramid, carved relief inside, 35mm lens" },
      { id: "aerial", subject: "pyramids", en: "From above", ar: "من فوق", prompt: "High aerial view of the whole cemetery and its layout" }
    ],
    shot: [
      { id: "pushin", subject: "king", en: "Slow push-in", ar: "اقتراب بطيء", prompt: "Video shot, 5 seconds: slow push-in toward his face as he raises his eyes" },
      { id: "procession", subject: "king", en: "Procession", ar: "موكب", prompt: "Video shot, 6 seconds: camera tracks beside him as he walks in procession with priests toward the temple" },
      { id: "dawn", subject: "mountain", en: "Dawn reveal", ar: "كشف مع الفجر", prompt: "Video shot, 6 seconds: slow aerial rise over the palm groves as dawn light reaches the mountain face" },
      { id: "walk", subject: "mountain", en: "Walk the avenue", ar: "مشي بين الكباش", prompt: "Video shot, 6 seconds: camera walks slowly between the ram sphinxes toward the temple" },
      { id: "glide", subject: "pyramids", en: "Low glide", ar: "انزلاق منخفض", prompt: "Video shot, 6 seconds: low camera glides between the pyramids, sand blowing across the ground" },
      { id: "shadow", subject: "pyramids", en: "Shadow timelapse", ar: "حركة الظل", prompt: "Video shot, 5 seconds: locked camera timelapse, pyramid shadows sweep across the sand" }
    ],
    ratio: shared.ratio
  });
})();

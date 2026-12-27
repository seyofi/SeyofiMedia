"""Build the Kush Atlas site: every page in English and in Arabic (RTL, Cairo).

Run from the repository root:  python3 tools/build.py
It writes index.html, kerma.html, napata.html, meroe.html and heroes.html at the root and
the same five pages under ar/. Edit the content here, never the generated HTML.
"""

from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://seyofi.github.io/SeyofiMedia/"
PAGES = ["index", "kerma", "napata", "meroe", "heroes"]
VERSION = "8"  # bump to make browsers fetch the new CSS and scripts
SCENES = {"index": "journey", "kerma": "kerma", "napata": "napata", "meroe": "meroe", "heroes": "heroes"}

ICON = (
    "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
    "%3Crect width='32' height='32' fill='%230a0806'/%3E%3Cpath d='M7 25l2-14h14l2 14z' "
    "fill='%23d4a54a'/%3E%3C/svg%3E"
)
FONTS = {
    "en": "https://fonts.googleapis.com/css2?family=Cinzel:wght@500;700;900&family=EB+Garamond:ital,wght@0,400;0,600;1,400&display=swap",
    "ar": "https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;900&display=swap",
}


def t(text):
    """Escape page text. Content strings may hold simple inline HTML, marked with a leading '!'."""
    return text[1:] if text.startswith("!") else escape(text)


def link(href, label):
    return f'<a href="{href}" rel="noopener noreferrer" target="_blank">{escape(label)}</a>'


# ---------------------------------------------------------------- interface words

UI = {
    "en": {
        "home": "Home",
        "kerma": "Kerma",
        "napata": "Napata",
        "meroe": "Meroe",
        "heroes": "Kush Heroes",
        "studio": "Prompt Studio",
        "other": "العربية",
        "format": "Format",
        "image": "Image",
        "video": "Video",
        "subject": "Subject",
        "style": "Style",
        "view": "View",
        "move": "Camera move",
        "setting": "Setting",
        "light": "Light",
        "frame": "Frame",
        "your": "Your prompt",
        "copy": "Copy prompt",
        "copyneg": "Copy exclusions only",
        "copythis": "Copy this prompt",
        "show": "Show the prompt",
        "tools": "External sites with their own accounts and free limits. Gemini and Copilot make images free of charge.",
        "lang_note": "",
        "illustration": "Illustration, not a reconstruction",
        "ai": "AI-generated reconstruction",
        "rights": "© 2026 Seyofi Intelligent Core. All rights reserved.",
        "met": "Museum photographs: The Metropolitan Museum of Art, public domain.",
        "tell": "Copy the prompts, use them, and",
        "tell_link": "tell us what we got wrong",
        "next": "Pictures To Make Next",
        "next_intro": "This chapter has no generated pictures yet. These prompts are ready: make the picture in a free tool, compare it with the sources, and keep only what holds up.",
        "chapters": "The Kingdoms",
        "in_series": "In Kush Heroes",
    },
    "ar": {
        "home": "الرئيسية",
        "kerma": "كرمة",
        "napata": "نبتة",
        "meroe": "مروي",
        "heroes": "أبطال كوش",
        "studio": "استوديو البرومبت",
        "other": "English",
        "format": "النوع",
        "image": "صورة",
        "video": "فيديو",
        "subject": "الموضوع",
        "style": "الأسلوب",
        "view": "الزاوية",
        "move": "حركة الكاميرا",
        "setting": "المكان",
        "light": "الإضاءة",
        "frame": "المقاس",
        "your": "البرومبت الخاص بك",
        "copy": "انسخ البرومبت",
        "copyneg": "انسخ المحظورات فقط",
        "copythis": "انسخ هذا البرومبت",
        "show": "اعرض البرومبت",
        "tools": "مواقع خارجية لكلٍّ منها حساب وحدود مجانية. Gemini وCopilot يولّدان الصور مجاناً.",
        "lang_note": "البرومبت مكتوب بالإنجليزية عمداً، لأن أدوات التوليد تفهمه بدقة أعلى. الصقه كما هو.",
        "illustration": "رسم توضيحي، وليس إعادة بناء",
        "ai": "إعادة بناء مولّدة بالذكاء الاصطناعي",
        "rights": "© 2026 Seyofi Intelligent Core. جميع الحقوق محفوظة.",
        "met": "صور المتحف: متحف المتروبوليتان للفنون، ملكية عامة.",
        "tell": "انسخ البرومبتات واستخدمها، و",
        "tell_link": "أخبرنا بأي خطأ",
        "next": "صور جاهزة للتوليد",
        "next_intro": "هذا الفصل بلا صور مولّدة حتى الآن. البرومبتات جاهزة: ولّد الصورة بأداة مجانية، وقارنها بالمصادر، واحتفظ فقط بما يصمد أمامها.",
        "chapters": "الممالك",
        "in_series": "في رحلة أبطال كوش",
    },
}

ISSUES = "https://github.com/seyofi/SeyofiMedia/issues"

# ---------------------------------------------------------------- illustrations

SVG_BARKAL = """<svg class="scene" viewBox="0 0 1200 600" role="img" aria-label="{label}" preserveAspectRatio="xMidYMid slice">
  <defs>
    <linearGradient id="sky-n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b120a"/><stop offset=".62" stop-color="#6b3c14"/><stop offset="1" stop-color="#d4a54a"/></linearGradient>
    <linearGradient id="rock-n" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a2410"/><stop offset="1" stop-color="#140d06"/></linearGradient>
  </defs>
  <rect width="1200" height="600" fill="url(#sky-n)"/>
  <circle cx="930" cy="330" r="70" fill="#f5da92" opacity=".85"/>
  <path d="M520 470 L560 255 Q565 238 585 236 L1010 236 Q1032 238 1036 262 L1068 470 Z" fill="url(#rock-n)"/>
  <path d="M1004 236 L1010 150 Q1016 134 1030 140 L1040 206 L1036 262 Z" fill="#1d130a"/>
  <g fill="#0f0a05">
    <path d="M150 470 L196 330 L242 470 Z"/><path d="M250 470 L284 362 L318 470 Z"/>
    <path d="M330 470 L372 344 L414 470 Z"/><path d="M420 470 L446 392 L472 470 Z"/>
  </g>
  <path d="M0 470 H1200 V600 H0 Z" fill="#0a0806"/>
  <path d="M0 520 C300 500 520 540 820 515 C980 502 1100 520 1200 512" stroke="#d4a54a" stroke-width="3" fill="none" opacity=".55"/>
  <g fill="#0a0806"><path d="M70 470 q8-60 3-120 q-30 10-50 40 q30-25 47-30 q-35 5-60 30 q40-20 60-20 q-5 50 0 100z"/><path d="M1130 470 q6-50 2-100 q-25 8-42 34 q26-20 40-25 q-30 4-50 25 q34-16 50-16 q-4 42 0 82z"/></g>
</svg>"""

SVG_MEROE = """<svg class="scene" viewBox="0 0 1200 600" role="img" aria-label="{label}" preserveAspectRatio="xMidYMid slice">
  <defs>
    <linearGradient id="sky-m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#140c07"/><stop offset=".55" stop-color="#5a2a12"/><stop offset="1" stop-color="#c8743a"/></linearGradient>
  </defs>
  <rect width="1200" height="600" fill="url(#sky-m)"/>
  <circle cx="300" cy="300" r="60" fill="#f5da92" opacity=".8"/>
  <path d="M0 455 C220 420 420 470 640 440 C840 412 1020 446 1200 430 V600 H0 Z" fill="#2a170b"/>
  <g fill="#120b05">
    <path d="M520 450 L560 300 L600 450 Z"/><path d="M610 447 L652 286 L694 447 Z"/>
    <path d="M700 444 L736 314 L772 444 Z"/><path d="M780 440 L826 268 L872 440 Z"/>
    <path d="M880 438 L912 328 L944 438 Z"/><path d="M950 436 L992 292 L1034 436 Z"/>
    <path d="M1040 434 L1066 350 L1092 434 Z"/>
  </g>
  <g fill="#120b05"><rect x="836" y="398" width="34" height="42"/><rect x="662" y="404" width="30" height="43"/><rect x="1002" y="396" width="32" height="40"/></g>
  <path d="M0 520 C260 490 520 540 800 508 C960 490 1100 510 1200 500 V600 H0 Z" fill="#0a0806"/>
  <g fill="#0a0806"><path d="M150 500 q-40-30-90-20 q55-10 85 0 q-30-40-80-45 q55 5 85 35 q5-45 40-70 q-25 35-30 72 q40-30 90-25 q-50 5-80 40 z"/></g>
</svg>"""

SVG_HEROES = """<svg class="scene" viewBox="0 0 1200 600" role="img" aria-label="{label}" preserveAspectRatio="xMidYMid slice">
  <defs>
    <linearGradient id="sky-h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a3a5c"/><stop offset=".6" stop-color="#c47a3a"/><stop offset="1" stop-color="#d4a840"/></linearGradient>
  </defs>
  <rect width="1200" height="600" fill="url(#sky-h)"/>
  <g transform="translate(1200 0) scale(-1 1)">
  <circle cx="860" cy="250" r="80" fill="#fff2c4" opacity=".9"/>
  <g fill="#5c3a1e"><path d="M640 460 L690 290 L740 460 Z"/><path d="M750 460 L792 320 L834 460 Z"/><path d="M850 460 L908 262 L966 460 Z"/><path d="M980 460 L1016 340 L1052 460 Z"/></g>
  <path d="M0 460 H1200 V600 H0 Z" fill="#7a4e1e"/>
  <path d="M0 470 C300 452 600 488 1200 466" stroke="#3a2410" stroke-width="5" fill="none"/>
  <g stroke="#2a1608" stroke-width="5" stroke-linejoin="round">
    <g fill="#c4a267"><circle cx="300" cy="300" r="34" fill="#7b4f2e"/><path d="M262 340 h76 l10 110 h-96 z"/><path d="M272 450 h22 v60 h-22z M306 450 h22 v60 h-22z" fill="#d8c8a0"/></g>
    <g fill="#f0c040"><circle cx="420" cy="330" r="30" fill="#a0714f"/><path d="M388 366 h64 l8 90 h-80 z"/><path d="M396 456 h18 v52 h-18z M426 456 h18 v52 h-18z" fill="#7b5a3a"/><circle cx="410" cy="330" r="9" fill="none" stroke="#b87333"/><circle cx="432" cy="330" r="9" fill="none" stroke="#b87333"/></g>
    <g fill="#ffffff"><circle cx="515" cy="410" r="24" fill="#5c3317"/><path d="M492 438 h46 v40 h-46 z"/><path d="M494 478 h42 v18 h-42z" fill="#f08a24"/><path d="M496 496 h14 v14 h-14z M520 496 h14 v14 h-14z" fill="#d23a2a"/></g>
  </g>
  </g>
</svg>"""

# ---------------------------------------------------------------- page frame


def head(lang, page, title, description):
    root = "../" if lang == "ar" else ""
    path = f"{page}.html" if page != "index" else ""
    canonical = f"{SITE}{'ar/' if lang == 'ar' else ''}{path}"
    image = f"{SITE}images/hero.jpg"
    return f"""<!doctype html>
<html lang="{'ar' if lang == 'ar' else 'en'}" dir="{'rtl' if lang == 'ar' else 'ltr'}">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{escape(title)}</title>
    <meta name="description" content="{escape(description)}" />
    <meta name="theme-color" content="#0a0806" />
    <meta property="og:title" content="{escape(title)}" />
    <meta property="og:description" content="{escape(description)}" />
    <meta property="og:type" content="website" />
    <meta property="og:url" content="{canonical}" />
    <meta property="og:image" content="{image}" />
    <meta name="twitter:card" content="summary_large_image" />
    <link rel="canonical" href="{canonical}" />
    <link rel="alternate" hreflang="en" href="{SITE}{path}" />
    <link rel="alternate" hreflang="ar" href="{SITE}ar/{path}" />
    <link rel="icon" href="{ICON}" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link rel="stylesheet" href="{FONTS[lang]}" />
    <link rel="stylesheet" href="{root}styles.css?v={VERSION}" />
  </head>
  <body data-scene="{SCENES[page]}">
    <canvas id="stage" aria-hidden="true"></canvas>
    <div class="veil" aria-hidden="true"></div>
    <div class="progress" aria-hidden="true"><span></span></div>
"""


def nav(lang, page, links):
    u = UI[lang]
    file = f"{page}.html"
    switch = f"../{file}" if lang == "ar" else f"ar/{file}"
    items = "\n".join(
        f'        <a href="{href}"{" aria-current=\"page\"" if href == file else ""}>{escape(label)}</a>' for href, label in links
    )
    rail_items = "".join(
        f'<li><a href="{p}.html"{" aria-current=\"page\"" if p == page else ""}><span>{escape(u[p] if p != "index" else u["home"])}</span></a></li>'
        for p in ("index", "kerma", "napata", "meroe", "heroes")
    )
    studio = "#studio" if page != "index" else "kerma.html#studio"
    other_lang = "en" if lang == "ar" else "ar"
    return f"""    <header class="nav">
      <a class="brand" href="index.html">{'أطلس كوش' if lang == 'ar' else 'Kush Atlas'}</a>
      <nav aria-label="{'الأقسام' if lang == 'ar' else 'Sections'}">
{items}
      </nav>
      <a class="lang" href="{switch}" hreflang="{other_lang}" lang="{other_lang}">{u['other']}</a>
      <a class="button small" href="{studio}">{u['studio']}</a>
    </header>
    <ol class="rail" aria-label="{'الرحلة على النيل' if lang == 'ar' else 'Along the Nile'}">{rail_items}</ol>
"""


def site_links(lang):
    u = UI[lang]
    return [
        ("index.html", u["home"]),
        ("kerma.html", u["kerma"]),
        ("napata.html", u["napata"]),
        ("meroe.html", u["meroe"]),
        ("heroes.html", u["heroes"]),
    ]


def footer(lang, met=False, scripts=()):
    u = UI[lang]
    root = "../" if lang == "ar" else ""
    tags = "\n".join(f'    <script src="{root}js/{name}?v={VERSION}"></script>' for name in (*scripts, "motion.js"))
    tags += f'\n    <script type="module" src="{root}js/scene3d.js?v={VERSION}"></script>'
    return f"""    <footer>
      <p>{'أطلس كوش' if lang == 'ar' else 'Kush Atlas'}. {escape(u['tell'])}{'' if lang == 'ar' else ' '}{link(ISSUES, u['tell_link'])}.</p>
      <p class="rights">
        {escape(u['rights'])}{'<br />' + escape(u['met']) if met else ''}
      </p>
    </footer>
{tags}
  </body>
</html>
"""


def studio(lang, atlas, intro):
    u = UI[lang]
    form = f"studio-{atlas}"
    out = f"prompt-{atlas}"
    note = f'\n            <p class="note">{escape(u["lang_note"])}</p>' if u["lang_note"] else ""
    return f"""      <section id="studio">
        <h2>{escape(u['studio'])}</h2>
        <p class="intro">{t(intro)}</p>
        <div class="studio">
          <form id="{form}" data-atlas="{atlas}" data-output="#{out}">
            <fieldset>
              <legend>{escape(u['format'])}</legend>
              <div class="chips">
                <label><input type="radio" name="mode" value="image" checked /><span>{escape(u['image'])}</span></label>
                <label><input type="radio" name="mode" value="video" /><span>{escape(u['video'])}</span></label>
              </div>
            </fieldset>
            <fieldset><legend>{escape(u['subject'])}</legend><div class="chips" data-group="subject"></div></fieldset>
            <fieldset><legend>{escape(u['style'])}</legend><div class="chips" data-group="style"></div></fieldset>
            <fieldset data-mode="image"><legend>{escape(u['view'])}</legend><div class="chips" data-group="pose"></div></fieldset>
            <fieldset data-mode="video"><legend>{escape(u['move'])}</legend><div class="chips" data-group="shot"></div></fieldset>
            <fieldset data-setting><legend>{escape(u['setting'])}</legend><div class="chips" data-group="setting"></div></fieldset>
            <fieldset><legend>{escape(u['light'])}</legend><div class="chips" data-group="light"></div></fieldset>
            <fieldset><legend>{escape(u['frame'])}</legend><div class="chips" data-group="ratio"></div></fieldset>
          </form>
          <div class="result">
            <h3>{escape(u['your'])}</h3>
            <textarea id="{out}" rows="13" readonly dir="ltr" lang="en" aria-label="{escape(u['your'])}"></textarea>
            <div class="actions">
              <button type="button" class="button" data-copy="#{out}">{escape(u['copy'])}</button>
              <button type="button" class="button ghost" data-copy="negative:{form}">{escape(u['copyneg'])}</button>
            </div>{note}
            <ul class="tools" aria-label="Generators">
              <li>{link('https://gemini.google.com', 'Gemini')}</li>
              <li>{link('https://copilot.microsoft.com', 'Copilot')}</li>
              <li>{link('https://chatgpt.com', 'ChatGPT')}</li>
              <li>{link('https://klingai.com', 'Kling')}</li>
              <li>{link('https://runwayml.com', 'Runway')}</li>
            </ul>
            <p class="note">{escape(u['tools'])}</p>
          </div>
        </div>
      </section>
"""


def prompt_card(lang, pid, caption, text, image=None, alt=""):
    u = UI[lang]
    root = "../" if lang == "ar" else ""
    picture = f'\n            <img src="{root}images/{image}" alt="{escape(alt)}" loading="lazy" />' if image else ""
    return f"""          <figure>{picture}
            <figcaption>{escape(caption)}</figcaption>
            <details{'' if image else ' open'}>
              <summary>{escape(u['show'])}</summary>
              <textarea id="{pid}" rows="7" readonly dir="ltr" lang="en" aria-label="{escape(caption)}">{escape(text)}</textarea>
            </details>
            <button type="button" class="button ghost small" data-copy="#{pid}">{escape(u['copythis'])}</button>
          </figure>
"""


def facts(rows):
    cells = "".join(f"<div><dt>{escape(k)}</dt><dd>{escape(v)}</dd></div>" for k, v in rows)
    return f'    <dl class="facts">{cells}</dl>\n'


def facets(items):
    body = "".join(
        f"""          <article>
            <h3>{escape(title)}</h3>
            <p>{t(text)}</p>
          </article>
"""
        for title, text in items
    )
    return f'        <div class="facets">\n{body}        </div>\n'


def timeline(label, marks):
    items = "".join(
        f'<li{" class=\"on\"" if on else ""}>{escape(year)}<small>{escape(note)}</small></li>'
        for year, note, on in marks
    )
    return f'        <ol class="timeline" aria-label="{escape(label)}">{items}</ol>\n'


def specs(rows):
    cells = "".join(f"<div><dt>{escape(k)}</dt><dd>{escape(v)}</dd></div>" for k, v in rows)
    return f'          <dl class="specs">{cells}</dl>\n'


def section(sid, title, inner, intro=None):
    lead = f'        <p class="intro">{t(intro)}</p>\n' if intro else ""
    return f'      <section id="{sid}">\n        <h2>{escape(title)}</h2>\n{lead}{inner}      </section>\n'


def cue(lang):
    return f'      <p class="cue">{"مرّر لتبدأ الرحلة" if lang == "ar" else "Scroll to travel"}</p>\n'


def scene_hero(svg, label, title, sub, lead, ctas, credit, lang="en", eyebrow=""):
    buttons = "".join(f'<a class="button{" ghost" if i else ""}" href="{h}">{escape(l)}</a>' for i, (h, l) in enumerate(ctas))
    art = svg.format(label=escape(label)).replace('<svg class="scene"', '<svg class="fallback scene"')
    top = f'        <p class="eyebrow">{escape(eyebrow)}</p>\n' if eyebrow else ""
    return f"""    <div id="top" class="hero">
      {art}
      <div class="hero-content">
{top}        <h1>{escape(title)}</h1>
        <p class="sub">{escape(sub)}</p>
        <p class="lead">{t(lead)}</p>
        <p class="cta">{buttons}</p>
      </div>
      <p class="credit">{escape(credit)}</p>
{cue(lang)}    </div>
"""


def sources(lang, paragraphs):
    title = "المصادر والأمانة" if lang == "ar" else "Sources and Honesty"
    body = "".join(f"        <p>{t(p)}</p>\n" for p in paragraphs)
    return f'      <section id="sources">\n        <h2>{title}</h2>\n{body}      </section>\n'


def series_link(lang, text, episode):
    u = UI[lang]
    return f"""      <section id="series" class="band">
        <h2>{escape(u['in_series'])}</h2>
        <p class="statement">{t(text)}</p>
        <p class="cta center"><a class="button" href="heroes.html#places">{escape(episode)}</a></p>
      </section>
"""


# ---------------------------------------------------------------- shared prompts (galleries)

HERO_PROMPT = "Cinematic photorealistic historical reconstruction of ancient Kerma, northern Sudan, around 1700 BCE, golden hour. Mid-distance, left of centre: the Western Deffufa, ONE single massive solid rectangular block of sun-dried mudbrick, plain smooth walls leaning only very slightly inward, completely flat top. No steps, no terraces, no stacked tiers, no towers, no buttresses, no battlements; it is NOT a ziggurat, not a pyramid, not an Egyptian temple. Around its foot a dense town of low one-storey mudbrick houses and some round huts with conical thatched roofs, a simple mudbrick enclosure wall, acacia and date palms, the wide Nile behind. Right third foreground: a lean young Nubian archer seen from behind in three-quarter view, deep brown skin, short braided hair, leather kilt over a linen waist wrap, barefoot, leather quiver with reed arrows, holding a long wooden bow. Left side darker and calm. Warm dusty light. No text, no watermark."
CITY_PROMPT = "Photorealistic historical reconstruction of a street in ancient Kerma, northern Sudan, around 1700 BCE, golden hour. In the upper part of the frame stands the Western Deffufa: ONE single massive solid rectangular block of sun-dried mudbrick, plain smooth walls leaning only very slightly inward, completely flat top. No steps, no terraces, no stacked tiers, no towers, no buttresses, no battlements; it is NOT a ziggurat, not a pyramid, not an Egyptian temple. Below it a sandy lane between low one-storey mudbrick houses and round huts with conical thatched roofs, Nubian people with deep brown skin in linen wraps and leather kilts, barefoot, carrying baskets and red pottery beakers with black rims, grinding grain, an acacia tree, the Nile glimpsed behind. Warm dusty light. No text, no watermark."
PORTRAIT_PROMPT = "A male archer from the ancient Kingdom of Kerma (c. 2500-1500 BCE), indigenous Nubian of present-day northern Sudan, deep brown skin, lean athletic build, tightly coiled black hair with short braids, calm focused expression, leather kilt over a wrapped linen waist garment, leather belt, handmade long wooden bow, reed arrows in a leather quiver, copper knife, barefoot, sun-weathered dusty skin, handmade and naturally worn materials. Head-and-shoulders portrait at eye level, 85mm lens, shallow depth of field. Night, lit only by firelight, deep black background, golden rim light. Photorealistic documentary reconstruction, natural skin pores and fabric fibers, historically grounded. No text. Avoid: armor, helmet, steel, iron sword, Egyptian royal crown, modern clothing, glossy skin."
LEATHER_PROMPT = "Ultra-realistic natural leather, authentic organic surface, visible pores, collagen fiber structure, wrinkle memory, subtle grain variation, handcrafted imperfections, physically accurate roughness, museum-quality material scan, macro detail.\n\nAvoid: plastic, rubber, synthetic leather, repeated texture, procedural pattern, perfect symmetry, flat texture, fake reflections."

NAPATA_PROMPTS = [
    ("np-barkal", "Jebel Barkal at dawn", "جبل البركل مع الفجر",
     "Cinematic photorealistic historical reconstruction of Napata, northern Sudan, around 680 BCE, dawn. Jebel Barkal: ONE lone flat-topped sandstone mesa about 100 metres high with sheer cliffs and a tall free-standing rock pinnacle at its right corner; it is NOT a pointed mountain and has no cave. At its foot the great sandstone temple of Amun with pylon gateway, columned courts and an avenue of ram-headed sphinxes, Kushite priests in white linen walking toward it, date palms and the Nile in the foreground. Warm low sun on the cliff face, soft mist over the river. No text, no watermark."),
    ("np-king", "A king of Napata", "ملك من نبتة",
     "Photorealistic documentary portrait of a Kushite king of Napata (c. 690 BCE), indigenous Nubian of present-day northern Sudan, deep brown skin, strong dignified face, wearing the close-fitting Kushite cap crown with a double uraeus (two rearing cobras) at the brow, a cord necklace with gold ram's-head amulets, ram's-head earrings, broad beaded collar, gold armlets. Head and shoulders, 85mm lens, temple interior lit by oil lamps, deep shadows, golden rim light, cinematic 8K, soft contrast. No text. Avoid: Egyptian nemes headdress, false beard, pale skin, European features, medieval crown."),
]
MEROE_PROMPTS = [
    ("mr-pyramids", "The pyramids of Meroe at sunset", "أهرامات مروي عند الغروب",
     "Cinematic photorealistic historical reconstruction of the royal cemetery of Meroe, Sudan, around 100 CE, sunset. Rows of dozens of steep narrow sandstone pyramids with sharply pointed tops, much steeper and smaller than the pyramids of Giza, each with a small offering chapel with a pylon-shaped doorway on its east side, standing on low red-brown sandy ridges, scattered acacia trees, a funeral procession of Meroitic priests in white linen approaching one chapel. Long warm shadows, dust in the air. No text, no watermark. Avoid: Giza pyramids, smooth white casing, golden capstones."),
    ("mr-kandake", "A kandake of Meroe", "كنداكة من مروي",
     "Photorealistic documentary portrait of a Meroitic queen (kandake), Kingdom of Kush, 1st century CE, indigenous Nubian of present-day Sudan, deep brown skin, full commanding figure, long draped robe with a fringed sash, broad beaded collar, heavy gold jewellery and armlets, close-fitting crown with a uraeus, holding a ceremonial sword, standing before the carved sandstone gateway of a temple, proud steady gaze. 85mm lens, golden hour, cinematic 8K, soft contrast. No text. Avoid: Cleopatra, Egyptian nemes headdress, Greek dress, pale skin, slim fashion-model body, fantasy armor."),
]

STYLE_LOCK = "Nubian Shadow style lock (add to the end of every Kush Heroes prompt): cel-shaded 3D characters with bold warm-black outlines (thicker on near objects, thinner far away, no outlines on distant background), three-tone shading only (full light, mid shadow, deep shadow, no soft gradients), a constant golden rim light on the characters outdoors, desert shadows warm gold and forest shadows cool green, backgrounds hand-painted in dry watercolour and gouache in three depth layers, master sand-gold colour #D4A840 in every scene, each character always in the same fixed colours, historically accurate archaeological details in the backgrounds."


# ---------------------------------------------------------------- Kerma


def page_kerma(lang):
    ar = lang == "ar"
    u = UI[lang]
    root = "../" if ar else ""
    title = "أطلس كوش: كرمة، أول مملكة كبرى على النيل الأوسط" if ar else "Kush Atlas — Kerma, the first great kingdom of the Middle Nile"
    desc = ("استكشف مملكة كرمة في السودان وانسخ برومبتات مبنية على التاريخ لصور وفيديو الذكاء الاصطناعي."
            if ar else "Explore the Kingdom of Kerma in Sudan and copy historically grounded prompts for AI images and video.")
    links = [("index.html", u["home"]),
             ("#kingdom", "المملكة" if ar else "The Kingdom"),
             ("#archer", "الرامي" if ar else "The Archer"),
             ("#gallery", "المعرض" if ar else "Gallery"),
             ("#artifacts", "القطع" if ar else "Artifacts"),
             ("napata.html", u["napata"]),
             ("heroes.html", u["heroes"])]
    out = [head(lang, "kerma", title, desc), nav(lang, "kerma", links)]
    out.append(f"""    <div id="top" class="hero">
      <img class="fallback" src="{root}images/hero.jpg" alt="{escape('رامٍ من كرمة يطل على البلدة والدفوفة الغربية عند الغروب' if ar else 'A Kerma archer overlooking the town and the Western Deffufa at sunset')} ({escape(u['ai'])})" />
      <div class="hero-content">
        <p class="eyebrow">{'الفصل الأول · نحو 2500 ق.م' if ar else 'Chapter I · c. 2500 BCE'}</p>
        <h1>{'كرمة' if ar else 'Kerma'}</h1>
        <p class="sub">{'أول مملكة كبرى على النيل الأوسط' if ar else 'The first great kingdom of the Middle Nile'}</p>
        <p class="lead">{escape('قبل أربعة آلاف عام، في ما يُعرف اليوم بشمال السودان، قامت مدينة من الطوب اللبن ورماة مهرة على ضفة النهر. شاهدها، ثم أعد صنعها بأمانة.' if ar else 'Four thousand years ago, in what is now northern Sudan, a city of mud brick and master archers rose beside the river. See it, then recreate it faithfully.')}</p>
        <p class="cta">
          <a class="button" href="#studio">{'ابدأ بالبرومبتات' if ar else 'Create with the prompts'}</a>
          <a class="button ghost" href="#kingdom">{'ادخل المملكة' if ar else 'Enter the kingdom'}</a>
        </p>
      </div>
      <p class="credit">{escape('المشهد ثلاثي الأبعاد رسم توضيحي' if ar else 'The 3D scene is an illustration')}</p>
{cue(lang)}    </div>
""")
    out.append(facts([
        ("الحقبة" if ar else "Era", "2500 – 1500 ق.م" if ar else "2500 – 1500 BCE"),
        ("الأرض" if ar else "Land", "النوبة العليا، السودان" if ar else "Upper Nubia, Sudan"),
        ("العاصمة" if ar else "Capital", "كرمة" if ar else "Kerma"),
        ("اشتهرت بـ" if ar else "Famed for", "الرماة والفخار الرفيع" if ar else "Archers and fine pottery"),
    ]))
    out.append("    <main>\n")
    out.append(f"""      <section class="posters-only" aria-label="{'الفصول' if ar else 'Chapters'}"><div class="posters">
        <a class="poster" href="#kingdom"><img src="{root}images/city.jpg" alt="" loading="lazy" /><span><strong>{'المدينة' if ar else 'The City'}</strong>{'الطوب اللبن والدفوفة العظيمة' if ar else 'Mud brick and the great Deffufa'}</span></a>
        <a class="poster" href="#archer"><img src="{root}images/portrait.jpg" alt="" loading="lazy" /><span><strong>{'الرامي' if ar else 'The Archer'}</strong>{'القوس وسهام القصب والجلد' if ar else 'Bow, reed arrows, leather'}</span></a>
        <a class="poster" href="#artifacts"><img src="{root}images/beaker.jpg" alt="" loading="lazy" /><span><strong>{'الحرفة' if ar else 'The Craft'}</strong>{'فخار أحمر بحواف سوداء' if ar else 'Red pottery with black rims'}</span></a>
      </div></section>
""")
    deff = link("https://en.wikipedia.org/wiki/Western_Deffufa", "نحو 50 × 25 متراً وارتفاع 18 متراً" if ar else "50 by 25 metres and 18 high")
    inner = timeline("امتدت كرمة من 2500 إلى 1500 ق.م" if ar else "Kerma lasted from 2500 to 1500 BCE", [
        ("3000", "ق.م" if ar else "BCE", False), ("2500", "النشأة" if ar else "Rise", True),
        ("2000", "كرمة" if ar else "Kerma", True), ("1500", "نهاية الحقبة" if ar else "End of era", True),
        ("1000", "ق.م" if ar else "BCE", False)])
    inner += facets([
        ("العمارة" if ar else "Architecture",
         f"!{escape('طوب لبن وطين وخشب وحجر: قصر ملكي ومعابد والدفوفة وبيوت ومخازن غلال وورش وسور للمدينة. الدفوفة الغربية كتلة من الطوب اللبن مساحتها ' if ar else 'Mud brick, clay, wood and stone: a royal palace, temples, the Deffufa, homes, granaries, workshops and a city wall. The Western Deffufa is a mud-brick mass about ')}{deff}."),
        ("الملبس" if ar else "Dress",
         "أزر من الكتان وتنانير جلدية وعباءات من الجلد للرجال، وفساتين كتان وأحزمة من الخرز للنساء. الذهب والنحاس والعاج والصدف والقيشاني." if ar else
         "Linen waist garments, leather kilts and hide cloaks for men; linen dresses and beaded belts for women. Gold, copper, ivory, shell and faience."),
        ("السلاح" if ar else "Arms",
         "رماح وأقواس وخناجر وفؤوس وهراوات ودروع من الجلد والخشب. لا سيوف حديدية: لم يكن الحديد مادة السلاح المعتادة في تلك الحقبة." if ar else
         "Spears, bows, daggers, axes, clubs and shields of hide and wood. No iron swords: iron was not the standard weapon material of the period."),
        ("الحياة اليومية" if ar else "Daily life",
         "أوانٍ فخارية وجرار تخزين وحجارة طحن ومقاعد خشبية وحصائر وسلال وشباك صيد ومباخر وأطباق قرابين." if ar else
         "Clay pots and storage jars, grinding stones, wooden stools, sleeping mats, baskets, fishing nets, incense burners and offering bowls."),
    ])
    out.append(section("kingdom", "المملكة" if ar else "The Kingdom", inner,
                       "نمت كرمة مستقلةً لتصبح أقدم مملكة محلية كبرى على النيل الأوسط، تربطها بمصر القديمة وبأعماق أفريقيا الدبلوماسية والحرب والتجارة." if ar else
                       "Kerma grew independently into the earliest large indigenous kingdom of the Middle Nile, bound to ancient Egypt and to lands deeper in Africa by diplomacy, war and trade."))
    out.append(f"""      <section id="archer" class="split">
        <figure>
          <img src="{root}images/portrait.jpg" alt="{'بورتريه لرامٍ من كرمة على ضوء النار' if ar else 'Portrait of a Kerma archer by firelight'}" loading="lazy" />
          <figcaption>{'إعادة بناء مولّدة بالذكاء الاصطناعي. ملامح الوجه تفسيرية.' if ar else 'AI-generated reconstruction. Facial features are interpretive.'}</figcaption>
        </figure>
        <div>
          <h2>{'الرامي' if ar else 'The Archer'}</h2>
          <p class="intro">{'حامي الحدود ومرافق الملك والصياد. المرجع SD-KER-CHR-010.' if ar else 'Border defender, royal escort and hunter. Reference SD-KER-CHR-010.'}</p>
{specs([
        ("العمر" if ar else "Age", "18 – 35"),
        ("الطول" if ar else "Height", "168 – 178 سم" if ar else "168 – 178 cm"),
        ("البنية" if ar else "Build", "نحيل رياضي، كتفان وساعدان قويان" if ar else "Lean, athletic, powerful shoulders and forearms"),
        ("الشعر" if ar else "Hair", "أسود، مجعّد أو بضفائر قصيرة" if ar else "Black, coiled or in short braids"),
        ("الملبس" if ar else "Dress", "تنورة جلدية وإزار كتان، حافي القدمين غالباً" if ar else "Leather kilt, linen wrap, usually barefoot"),
        ("العتاد" if ar else "Gear", "قوس طويل وجعبة وسهام قصب وسكين وقربة ماء" if ar else "Long bow, quiver, reed arrows, knife, water skin"),
        ("أبداً" if ar else "Never", "خوذة أو درع فولاذي أو خيالي، سيف حديد، أي شيء حديث" if ar else "Helmet, steel or fantasy armour, iron sword, anything modern"),
    ])}        </div>
      </section>
""")
    out.append(studio(lang, "kerma", "اختر المشهد، انسخ البرومبت، والصقه في أي أداة توليد." if ar else "Choose your scene. Copy the prompt. Paste it into any generator."))
    gallery = '        <div class="gallery">\n'
    gallery += prompt_card(lang, "prompt-hero", "الحراسة فوق كرمة" if ar else "The watch over Kerma", HERO_PROMPT, "hero.jpg", "رامٍ يطل على كرمة والدفوفة الغربية" if ar else "A Kerma archer overlooking the town and the Western Deffufa")
    gallery += prompt_card(lang, "prompt-city", "زقاق تحت الدفوفة" if ar else "A lane below the Deffufa", CITY_PROMPT, "city.jpg", "زقاق في كرمة القديمة تحت الدفوفة الغربية" if ar else "A lane in ancient Kerma below the Western Deffufa")
    gallery += prompt_card(lang, "prompt-portrait", "الرامي على ضوء النار" if ar else "The archer by firelight", PORTRAIT_PROMPT, "portrait.jpg", "بورتريه لرامٍ من كرمة على ضوء النار" if ar else "Portrait of a Kerma archer by firelight")
    gallery += "        </div>\n"
    out.append(section("gallery", "صُنعت بهذه البرومبتات" if ar else "Made With These Prompts", gallery,
                       "البرومبتات التي صنعت صور هذه الصفحة. الكلمات نفسها تعطي صورة مختلفة كل مرة، فقارن كل نتيجة بالمصادر." if ar else
                       "The prompts behind the pictures on this page. The same words give a different picture every time, so compare each result with the sources."))
    met = [("545772", "beaker.jpg", "كأس كرمة الكلاسيكي، نحو 1802 – 1640 ق.م" if ar else "Classic Kerma beaker, c. 1802 – 1640 BCE", "كأس كرمة كلاسيكي بحافة سوداء وقاعدة حمراء" if ar else "Classic Kerma beaker with a black rim and red base"),
           ("546967", "bowl-1.jpg", "طبق من فخار كرمة، نحو 1580 – 1458 ق.م" if ar else "Kerma ware bowl, c. 1580 – 1458 BCE", "طبق من فخار كرمة" if ar else "Kerma ware bowl"),
           ("546969", "bowl-2.jpg", "طبق من فخار كرمة، نحو 1580 – 1458 ق.م" if ar else "Kerma ware bowl, c. 1580 – 1458 BCE", "طبق من فخار كرمة" if ar else "Kerma ware bowl")]
    arts = '        <div class="artifacts">\n' + "".join(
        f'          <figure><a href="https://www.metmuseum.org/art/collection/search/{oid}" rel="noopener noreferrer" target="_blank"><img src="{root}images/{img}" alt="{escape(alt)}" loading="lazy" /></a><figcaption>{escape(cap)}</figcaption></figure>\n'
        for oid, img, cap, alt in met) + "        </div>\n"
    out.append(section("artifacts", "من المتحف" if ar else "From the Museum", arts,
                       "قطع حقيقية من فخار كرمة. التصوير: متحف المتروبوليتان للفنون، ملكية عامة." if ar else "Real Kerma ware. Photographs by The Metropolitan Museum of Art, public domain."))
    leather = f"""        <textarea id="leather-prompt" rows="4" readonly dir="ltr" lang="en" aria-label="{'برومبت مادة الجلد' if ar else 'Leather material prompt'}">{escape(LEATHER_PROMPT)}</textarea>
        <div class="actions"><button type="button" class="button ghost" data-copy="#leather-prompt">{'انسخ برومبت الجلد' if ar else 'Copy leather prompt'}</button></div>
"""
    out.append(section("leather", "المادة: الجلد" if ar else "Material: Leather", leather,
                       "جلد الماعز والضأن والبقر والإبل، استُخدم في كرمة للعتاد والصنادل والقطع الطقسية. لا تتشابه قطعتان. المراجعة العلمية قيد الانتظار." if ar else
                       "Goat, sheep, cattle and camel hide, used in Kerma for equipment, sandals and ceremonial objects. No two pieces look alike. Scientific review pending."))
    out.append(series_link(lang,
        "كرمة ليست ضمن حلقات المسلسل الخمس الحالية، لكن الرامي يصلح شخصية زائرة في حلقة عن جذور كوش. أماكن المسلسل وشخصياته في صفحة أبطال كوش." if ar else
        "Kerma is not one of the series' five current episodes, but the archer would work as a guest character in an episode about the roots of Kush. The series' places and characters are on the Kush Heroes page.",
        "شخصيات المسلسل وأماكنه" if ar else "The series' characters and places"))
    out.append(sources(lang, [
        "!" + ("هذه الطبعة الأولى مأخوذة من مكتبة أطلس كوش، و<strong>ليست كل عبارة مربوطة بعد بمرجع محدد</strong>. تعامل معها كمسودة، لا كمرجع علمي نهائي." if ar else
               "This first edition is drawn from the Kush Atlas library, and <strong>not every statement is yet linked to a specific citation</strong>. Treat it as a draft, not a final scholarly reference."),
        "مراجع عامة: أعمال شارل بونيه وجورج رايسنر وديريك ولزبي ولازلو تورك؛ الهيئة القومية للآثار والمتاحف في السودان؛ متحف كرمة." if ar else
        "General references: the work of Charles Bonnet, George A. Reisner, Derek Welsby and László Török; the National Corporation for Antiquities and Museums, Sudan; Kerma Museum.",
        "!" + (escape("شكل الدفوفة الغربية وحجمها: ") if ar else escape("The shape and size of the Western Deffufa: ")) + link("https://en.wikipedia.org/wiki/Western_Deffufa", "Western Deffufa (Wikipedia)") + (" و" if ar else " and ") + "G. A. Reisner, <em>Excavations at Kerma</em> (1923).",
        "مشاهد الناس والأماكن إعادة بناء بالذكاء الاصطناعي وليست دليلاً. أدوات التوليد تخطئ في التفاصيل التاريخية، فراجع كل نتيجة." if ar else
        "Scenes of people and places are AI-generated reconstructions, not evidence. Generators get historical details wrong, so check every result.",
    ]))
    out.append("    </main>\n")
    out.append(footer(lang, met=True, scripts=("atlas.js", "data/kerma.js", "studio.js")))
    return "".join(out)


# ---------------------------------------------------------------- Napata and Meroe

UNESCO_NAPATA = "https://whc.unesco.org/en/list/1073"
UNESCO_MEROE = "https://whc.unesco.org/en/list/1336"
MET_KING = "https://www.metmuseum.org/toah/works-of-art/2002.8"

KINGDOMS = {
    "napata": {
        "svg": SVG_BARKAL,
        "prompts": NAPATA_PROMPTS,
        "en": {
            "title": "Kush Atlas — Napata, the kingdom of the sacred mountain",
            "desc": "Explore Napata and Jebel Barkal in Sudan and copy historically grounded prompts for AI images and video.",
            "eyebrow": "Chapter II · c. 900 BCE",
            "h1": "Napata",
            "sub": "The kingdom of the sacred mountain",
            "lead": "Below a lone mesa by the Nile, the kings of Kush were crowned, and for nearly a century they also ruled Egypt.",
            "scene": "Jebel Barkal, its pinnacle and royal pyramids at dusk",
            "facts": [("Era", "c. 900 – 270 BCE"), ("Land", "Northern Sudan"), ("Centre", "Napata, Jebel Barkal"), ("Famed for", "Kings who ruled Egypt")],
            "intro": "Napata is the first part of the second kingdom of Kush. Its royal city lay at Jebel Barkal, and its kings were buried under steep pyramids at el-Kurru and Nuri.",
            "timeline": ("Napata lasted from about 900 to 270 BCE", [("1000", "BCE", False), ("900", "Rise", True), ("744", "Rule of Egypt", True), ("656", "Back to Kush", True), ("270", "Meroe", False)]),
            "facets": [
                ("The mountain", f"!Jebel Barkal is a flat-topped sandstone mesa about 104 metres high beside the Nile at Karima, with a free-standing pinnacle on its cliff. It was sacred from about 1500 BCE and linked to the god Amun ({link(UNESCO_NAPATA, 'UNESCO')})."),
                ("The temple", "The largest temples, among them the temple of Amun, stand at the foot of the mountain. Kushite kings went there to be confirmed as rulers."),
                ("The kings", f"!From about 744 to 656 BCE the kings of Napata, among them Piye, Shabaka, Shebitku, Taharqa and Tantamani, also ruled Egypt as its Twenty-fifth Dynasty ({link('https://en.wikipedia.org/wiki/Twenty-fifth_Dynasty_of_Egypt', 'Wikipedia')})."),
                ("The pyramids", "Piye built the oldest known Kushite pyramid at el-Kurru. Taharqa built the largest, at Nuri. They are small and steep, each with an offering chapel at its east side."),
            ],
            "figure_title": "The King",
            "figure_intro": "A Kushite king of Napata, as his statues show him.",
            "specs": [("Crown", "Close-fitting cap crown"), ("Brow", "Double uraeus: two rearing cobras"), ("Neck", "Cord with gold ram's-head amulets"), ("Dress", "Pleated linen kilt, decorated belt, broad collar"), ("Never", "Egyptian nemes headdress, false beard, pale skin, medieval crown")],
            "spec_source": f"!Crown, double uraeus and ram's-head amulets: the kneeling Kushite king at {link(MET_KING, 'The Met (2002.8)')}.",
            "studio_intro": "Choose a scene at Napata. Copy the prompt. Paste it into any generator.",
            "series": "Episode 2 of Kush Heroes, The Secret of Jebel Barkal, takes place here: Mira explains how kings were crowned at the temple of Amun, and the children follow the shadow of the pinnacle.",
            "series_btn": "Jebel Barkal in the series",
            "sources": [
                f"!{link(UNESCO_NAPATA, 'UNESCO: Gebel Barkal and the Sites of the Napatan Region')}: Napatan culture 900–270 BCE; sacred mountain since about 1500 BCE; the sites of Gebel Barkal, Kurru, Nuri, Sanam and Zuma.",
                f"!{link('https://en.wikipedia.org/wiki/Jebel_Barkal', 'Jebel Barkal (Wikipedia)')}: height about 104 metres; capital of Kush after 800 BCE.",
                f"!{link('https://en.wikipedia.org/wiki/Twenty-fifth_Dynasty_of_Egypt', 'Twenty-fifth Dynasty of Egypt (Wikipedia)')}: rule of Egypt 744–656 BCE; the pyramids of Piye at el-Kurru and Taharqa at Nuri.",
                f"!{link(MET_KING, 'The Met, Kneeling statue of a Kushite king (2002.8)')}: cap crown, double uraeus, ram's-head amulets.",
                "The scene at the top of this page is a drawn illustration, not a reconstruction. Generated pictures are imagination, not evidence.",
            ],
        },
        "ar": {
            "title": "أطلس كوش: نبتة، مملكة الجبل المقدس",
            "desc": "استكشف نبتة وجبل البركل في السودان وانسخ برومبتات مبنية على التاريخ لصور وفيديو الذكاء الاصطناعي.",
            "eyebrow": "الفصل الثاني · نحو 900 ق.م",
            "h1": "نبتة",
            "sub": "مملكة الجبل المقدس",
            "lead": "تحت جبل منفرد على ضفة النيل كان ملوك كوش يُتوَّجون، وحكموا مصر أيضاً قرابة قرن.",
            "scene": "جبل البركل وقمته الصخرية والأهرامات الملكية عند الغسق",
            "facts": [("الحقبة", "نحو 900 – 270 ق.م"), ("الأرض", "شمال السودان"), ("المركز", "نبتة، جبل البركل"), ("اشتهرت بـ", "ملوك حكموا مصر")],
            "intro": "نبتة هي المرحلة الأولى من مملكة كوش الثانية. كانت مدينتها الملكية عند جبل البركل، ودُفن ملوكها تحت أهرامات شديدة الانحدار في الكرو ونوري.",
            "timeline": ("امتدت نبتة من نحو 900 إلى 270 ق.م", [("1000", "ق.م", False), ("900", "النشأة", True), ("744", "حكم مصر", True), ("656", "العودة إلى كوش", True), ("270", "مروي", False)]),
            "facets": [
                ("الجبل", f"!جبل البركل هضبة رملية مسطحة القمة ارتفاعها نحو 104 أمتار بجوار النيل عند كريمة، وفي جرفه قمة صخرية قائمة بذاتها. كان مقدساً منذ نحو 1500 ق.م ومرتبطاً بالإله آمون ({link(UNESCO_NAPATA, 'اليونسكو')})."),
                ("المعبد", "أكبر المعابد، ومنها معبد آمون، تقوم عند سفح الجبل. كان ملوك كوش يذهبون إليه ليُثبَّتوا حكاماً."),
                ("الملوك", f"!من نحو 744 إلى 656 ق.م حكم ملوك نبتة، ومنهم بعانخي وشباكا وشبتكو وطهارقا وتانوت أماني، مصرَ أيضاً بوصفهم الأسرة الخامسة والعشرين ({link('https://en.wikipedia.org/wiki/Twenty-fifth_Dynasty_of_Egypt', 'ويكيبيديا')})."),
                ("الأهرامات", "بنى بعانخي أقدم هرم كوشي معروف في الكرو، وبنى طهارقا أكبرها في نوري. هي صغيرة شديدة الانحدار، ولكل هرم معبد قرابين صغير في جهته الشرقية."),
            ],
            "figure_title": "الملك",
            "figure_intro": "ملك كوشي من نبتة، كما تُظهره تماثيله.",
            "specs": [("التاج", "تاج القلنسوة اللاصق بالرأس"), ("الجبين", "صل مزدوج: كوبرا اثنتان منتصبتان"), ("العنق", "خيط بتمائم ذهبية على شكل رأس كبش"), ("الملبس", "تنورة كتان مطوية وحزام مزخرف وطوق عريض"), ("أبداً", "غطاء النمس المصري، اللحية المستعارة، البشرة الفاتحة، تاج القرون الوسطى")],
            "spec_source": f"!التاج والصل المزدوج وتمائم رأس الكبش: تمثال الملك الكوشي الراكع في {link(MET_KING, 'متحف المتروبوليتان (2002.8)')}.",
            "studio_intro": "اختر مشهداً في نبتة، انسخ البرومبت، والصقه في أي أداة توليد.",
            "series": "الحلقة الثانية من رحلة أبطال كوش، «سر جبل البركل»، تجري هنا: ميرا تشرح كيف كان الملوك يُتوَّجون في معبد آمون، والأطفال يتتبعون ظل القمة الصخرية.",
            "series_btn": "جبل البركل في المسلسل",
            "sources": [
                f"!{link(UNESCO_NAPATA, 'اليونسكو: جبل البركل ومواقع منطقة نبتة')}: الثقافة النبتية 900–270 ق.م؛ جبل مقدس منذ نحو 1500 ق.م؛ مواقع البركل والكرو ونوري وصنم والزومة.",
                f"!{link('https://en.wikipedia.org/wiki/Jebel_Barkal', 'Jebel Barkal (ويكيبيديا)')}: الارتفاع نحو 104 أمتار؛ عاصمة كوش بعد 800 ق.م.",
                f"!{link('https://en.wikipedia.org/wiki/Twenty-fifth_Dynasty_of_Egypt', 'الأسرة الخامسة والعشرون (ويكيبيديا)')}: حكم مصر 744–656 ق.م؛ هرم بعانخي في الكرو وهرم طهارقا في نوري.",
                f"!{link(MET_KING, 'متحف المتروبوليتان، تمثال ملك كوشي راكع (2002.8)')}: تاج القلنسوة والصل المزدوج وتمائم رأس الكبش.",
                "المشهد أعلى الصفحة رسم توضيحي وليس إعادة بناء. الصور المولّدة خيال وليست دليلاً.",
            ],
        },
    },
    "meroe": {
        "svg": SVG_MEROE,
        "prompts": MEROE_PROMPTS,
        "en": {
            "title": "Kush Atlas — Meroe, the kingdom of the queens and the pyramids",
            "desc": "Explore Meroe, Naqa and Musawwarat es-Sufra in Sudan and copy historically grounded prompts for AI images and video.",
            "eyebrow": "Chapter III · c. 270 BCE",
            "h1": "Meroe",
            "sub": "The kingdom of queens, iron and pyramids",
            "lead": "South of Napata, the last royal city of Kush rose by the Nile, with more pyramids than Egypt and a script of its own.",
            "scene": "The pyramids of Meroe at sunset",
            "facts": [("Era", "c. 270 BCE – 350 CE"), ("Land", "Central Sudan"), ("Capital", "Meroe"), ("Famed for", "Pyramids, iron, its own script")],
            "intro": "Meroe was the heartland of Kush in its last centuries. The UNESCO site joins the royal city with the temples of Naqa and Musawwarat es-Sufra.",
            "timeline": ("Meroe lasted from about 270 BCE to 350 CE", [("590", "BCE", False), ("270", "Rise", True), ("1", "CE", True), ("350", "End", True), ("600", "CE", False)]),
            "facets": [
                ("The pyramids", f"!More than 200 pyramids stand in three groups at Meroe, many of them ruined ({link('https://en.wikipedia.org/wiki/Mero%C3%AB', 'Wikipedia')}). They are steep and narrow, with an offering chapel at each east side."),
                ("The script", "By the 3rd century BCE Kush wrote its own language in a 23-sign Meroitic script, in a hieroglyphic form for stone and a cursive form for records. Scholars can read the signs, but the language is still poorly understood."),
                ("The queens", "Kings ruled with a queen mother called the kandake. At Naqa, Queen Amanitore stands beside King Natakamani on the gateway of the Lion Temple, holding a sword."),
                ("The gods and iron", "The lion-headed god Apedemak was worshipped beside gods taken from Egypt. Iron working was central to the kingdom's wealth, though its scale is still debated."),
            ],
            "figure_title": "The Kandake",
            "figure_intro": "A queen of Meroe, as the temple reliefs of Naqa show her.",
            "specs": [("Figure", "Full, commanding, not slim"), ("Dress", "Long draped robe, fringed sash"), ("Jewellery", "Broad beaded collar, heavy gold, armlets"), ("Holds", "A ceremonial sword"), ("Never", "Cleopatra, Egyptian nemes headdress, Greek dress, fantasy armour")],
            "spec_source": f"!Queen Amanitore with a sword on the Lion Temple gateway: {link('https://en.wikipedia.org/wiki/Naqa', 'Naqa (Wikipedia)')}. Dress details still need a museum source.",
            "studio_intro": "Choose a scene at Meroe. Copy the prompt. Paste it into any generator.",
            "series": "Two Kush Heroes episodes take place here: Episode 1 at the pyramids of Meroe, where Mira reads Meroitic script, and Episode 4 at Musawwarat es-Sufra, the open-air enclosure carved with elephants.",
            "series_btn": "Meroe in the series",
            "sources": [
                f"!{link(UNESCO_MEROE, 'UNESCO: Archaeological Sites of the Island of Meroe')}: heartland of Kush from the 8th century BCE to the 4th century CE; Meroe, Naqa and Musawwarat es-Sufra; pyramids, temples and water works.",
                f"!{link('https://en.wikipedia.org/wiki/Mero%C3%AB', 'Meroë (Wikipedia)')}: more than 200 pyramids; Meroitic script; the kandake; iron; Apedemak.",
                f"!{link('https://en.wikipedia.org/wiki/Naqa', 'Naqa (Wikipedia)')}: the Lion Temple of Apedemak, King Natakamani and Queen Amanitore.",
                "The scene at the top of this page is a drawn illustration, not a reconstruction. Generated pictures are imagination, not evidence.",
            ],
        },
        "ar": {
            "title": "أطلس كوش: مروي، مملكة الكنداكات والأهرامات",
            "desc": "استكشف مروي والنقعة والمصورات الصفراء في السودان وانسخ برومبتات مبنية على التاريخ لصور وفيديو الذكاء الاصطناعي.",
            "eyebrow": "الفصل الثالث · نحو 270 ق.م",
            "h1": "مروي",
            "sub": "مملكة الكنداكات والحديد والأهرامات",
            "lead": "جنوب نبتة قامت آخر مدن كوش الملكية على ضفة النيل، فيها أهرامات أكثر من مصر وكتابة خاصة بها.",
            "scene": "أهرامات مروي عند الغروب",
            "facts": [("الحقبة", "نحو 270 ق.م – 350 م"), ("الأرض", "وسط السودان"), ("العاصمة", "مروي"), ("اشتهرت بـ", "الأهرامات والحديد وكتابتها الخاصة")],
            "intro": "كانت مروي قلب كوش في قرونها الأخيرة. موقع اليونسكو يجمع المدينة الملكية مع معابد النقعة والمصورات الصفراء.",
            "timeline": ("امتدت مروي من نحو 270 ق.م إلى 350 م", [("590", "ق.م", False), ("270", "النشأة", True), ("1", "م", True), ("350", "النهاية", True), ("600", "م", False)]),
            "facets": [
                ("الأهرامات", f"!في مروي أكثر من 200 هرم في ثلاث مجموعات، كثير منها مهدّم ({link('https://en.wikipedia.org/wiki/Mero%C3%AB', 'ويكيبيديا')}). هي شديدة الانحدار وضيقة، ولكل هرم معبد قرابين في جهته الشرقية."),
                ("الكتابة", "منذ القرن الثالث ق.م كتبت كوش لغتها بالخط المروي ذي الثلاثة والعشرين حرفاً، بشكل هيروغليفي للحجر وشكل مختصر للسجلات. يقرأ العلماء الحروف، لكن اللغة نفسها ما زالت غير مفهومة جيداً."),
                ("الكنداكات", "حكم الملوك مع الملكة الأم المسماة الكنداكة. في النقعة تقف الملكة أماني توري بجوار الملك نتكاماني على بوابة معبد الأسد، وفي يدها سيف."),
                ("الآلهة والحديد", "عُبد الإله أبادماك برأس الأسد إلى جانب آلهة مأخوذة من مصر. وكانت صناعة الحديد أساس ثروة المملكة، وإن ظل حجمها موضع نقاش."),
            ],
            "figure_title": "الكنداكة",
            "figure_intro": "ملكة من مروي، كما تُظهرها نقوش معابد النقعة.",
            "specs": [("القوام", "ممتلئ مهيب، وليس نحيفاً"), ("الملبس", "ثوب طويل منسدل ووشاح مهدّب"), ("الحلي", "طوق عريض من الخرز وذهب ثقيل وأساور للعضد"), ("تحمل", "سيفاً احتفالياً"), ("أبداً", "كليوباترا، غطاء النمس المصري، الثوب الإغريقي، الدروع الخيالية")],
            "spec_source": f"!الملكة أماني توري بالسيف على بوابة معبد الأسد: {link('https://en.wikipedia.org/wiki/Naqa', 'Naqa (ويكيبيديا)')}. تفاصيل الملبس ما زالت تحتاج مصدراً متحفياً.",
            "studio_intro": "اختر مشهداً في مروي، انسخ البرومبت، والصقه في أي أداة توليد.",
            "series": "حلقتان من رحلة أبطال كوش تجريان هنا: الحلقة الأولى عند أهرامات مروي، حيث تقرأ ميرا الكتابة المروية، والحلقة الرابعة في المصورات الصفراء، الساحة المفتوحة المنقوشة بالفيلة.",
            "series_btn": "مروي في المسلسل",
            "sources": [
                f"!{link(UNESCO_MEROE, 'اليونسكو: المواقع الأثرية لجزيرة مروي')}: قلب كوش من القرن الثامن ق.م إلى القرن الرابع م؛ مروي والنقعة والمصورات الصفراء؛ أهرامات ومعابد ومنشآت مياه.",
                f"!{link('https://en.wikipedia.org/wiki/Mero%C3%AB', 'Meroë (ويكيبيديا)')}: أكثر من 200 هرم؛ الكتابة المروية؛ الكنداكة؛ الحديد؛ أبادماك.",
                f"!{link('https://en.wikipedia.org/wiki/Naqa', 'Naqa (ويكيبيديا)')}: معبد الأسد أبادماك، والملك نتكاماني والملكة أماني توري.",
                "المشهد أعلى الصفحة رسم توضيحي وليس إعادة بناء. الصور المولّدة خيال وليست دليلاً.",
            ],
        },
    },
}


def page_kingdom(lang, key):
    ar = lang == "ar"
    u = UI[lang]
    cfg = KINGDOMS[key]
    c = cfg[lang]
    links = [("index.html", u["home"]), ("#kingdom", "المملكة" if ar else "The Kingdom"),
             ("#figure", c["figure_title"]), ("#studio", u["studio"]), ("#next", "الصور" if ar else "Pictures"),
             ("heroes.html", u["heroes"])]
    out = [head(lang, key, c["title"], c["desc"]), nav(lang, key, links)]
    out.append(scene_hero(cfg["svg"], c["scene"], c["h1"], c["sub"], c["lead"],
                          [("#studio", "ابدأ بالبرومبتات" if ar else "Create with the prompts"), ("#kingdom", "ادخل المملكة" if ar else "Enter the kingdom")],
                          u["illustration"], lang, c["eyebrow"]))
    out.append(facts(c["facts"]))
    out.append("    <main>\n")
    label, marks = c["timeline"]
    out.append(section("kingdom", "المملكة" if ar else "The Kingdom", timeline(label, marks) + facets(c["facets"]), c["intro"]))
    figure = specs(c["specs"]).replace("          <dl", "        <dl") + f'        <p class="note center">{t(c["spec_source"])}</p>\n'
    out.append(section("figure", c["figure_title"], figure, c["figure_intro"]).replace('<section id="figure">', '<section id="figure" class="solo">'))
    out.append(studio(lang, key, c["studio_intro"]))
    cards = '        <div class="gallery even">\n' + "".join(
        prompt_card(lang, pid, cap_ar if ar else cap_en, text) for pid, cap_en, cap_ar, text in cfg["prompts"]) + "        </div>\n"
    out.append(section("next", u["next"], cards, u["next_intro"]))
    out.append(series_link(lang, c["series"], c["series_btn"]))
    out.append(sources(lang, c["sources"]))
    out.append("    </main>\n")
    out.append(footer(lang, scripts=("atlas.js", f"data/{key}.js", "studio.js")))
    return "".join(out)


# ---------------------------------------------------------------- Kush Heroes

CHARACTERS = [
    # id, name en, name ar, age en, age ar, description en, description ar, colours
    ("yaseen", "Yaseen", "ياسين", "10 years", "10 سنوات",
     "Energetic and quick. Short tight curly black hair, khaki explorer shirt, beige cargo pants, brown backpack, a small black vlog camera on a green strap.",
     "نشيط وسريع. شعر أسود مجعّد قصير، قميص مستكشف كاكي، بنطال بجيوب بيج، حقيبة ظهر بنية، وكاميرا فلوق سوداء صغيرة بحزام أخضر.",
     ["#7B4F2E", "#C4A267", "#4CAF50"]),
    ("mira", "Mira", "ميرا", "8 years", "8 سنوات",
     "Calm and precise, the one who reads the past. Twin braids with gold bands, round copper-framed glasses, white shirt, yellow cardigan, brown skirt, a field book.",
     "هادئة ودقيقة، هي من تقرأ الماضي. ضفيرتان بشرائط ذهبية، نظارة دائرية بإطار نحاسي، قميص أبيض، كارديجان أصفر، تنورة بنية، ودفتر ميداني.",
     ["#A0714F", "#F0C040", "#B87333"]),
    ("ziad", "Ziad", "زياد", "3 years", "3 سنوات",
     "Playful and expressive, often the one who spots the clue first. Orange shorts, white shirt, red sneakers, a small yellow toy car.",
     "مرح ومعبّر، وكثيراً ما يلمح الدليل أولاً. شورت برتقالي، قميص أبيض، حذاء رياضي أحمر، وسيارة لعبة صفراء صغيرة.",
     ["#5C3317", "#F08A24", "#FFD700"]),
    ("hala", "Dr. Hala", "د. هالة", "42 years", "42 سنة",
     "Archaeologist at the University of Khartoum and the children's guide in every episode. Geometric ochre and burgundy headscarf, khaki field jacket, yellow notebook. Her line: \u201cGreat question. What do you think?\u201d",
     "عالمة آثار في جامعة الخرطوم ومرشدة الأطفال في كل حلقة. وشاح بنقوش هندسية بالمغرة والعنابي، سترة ميدانية كاكي، ودفتر أصفر. جملتها: «سؤال ممتاز، ماذا تظنون أنتم؟»",
     ["#6B4020", "#C4A267", "#F0C040"]),
]

PLACES = [
    # episode, name en, name ar, note en, note ar, atlas page or None
    (1, "The pyramids of Meroe", "أهرامات مروي",
     "The Riddle of the Lost Symbol. Mira reads Meroitic script, not Egyptian hieroglyphs.",
     "لغز الرمز المفقود. ميرا تقرأ الكتابة المروية، لا الهيروغليفية المصرية.", "meroe.html"),
    (2, "Jebel Barkal", "جبل البركل",
     "The Secret of Jebel Barkal. The pinnacle's shadow and the coronations at the temple of Amun.",
     "سر جبل البركل. ظل القمة الصخرية وتتويج الملوك في معبد آمون.", "napata.html"),
    (3, "Suakin", "سواكن",
     "The Secrets of Suakin. Coral-stone houses, an Ottoman-era map and Red Sea trade.",
     "أسرار سواكن. بيوت من حجر المرجان، وخريطة من العهد العثماني، وتجارة البحر الأحمر.", None),
    (4, "Musawwarat es-Sufra", "المصورات الصفراء",
     "The Riddle of Musawwarat. An open-air enclosure of courtyards, ramps and elephant carvings.",
     "لغز المصورات الصفراء. ساحة مفتوحة من الأفنية والمنحدرات ونقوش الفيلة.", "meroe.html"),
    (5, "Dinder National Park", "محمية الدندر",
     "The Treasure of Dinder. Tracking animals across the savanna, the way scientists do.",
     "كنز الدندر. تتبّع الحيوانات في السافنا بطريقة العلماء.", None),
]


def page_heroes(lang):
    ar = lang == "ar"
    u = UI[lang]
    title = "أطلس كوش: رحلة أبطال كوش، المرجع البصري للمسلسل" if ar else "Kush Atlas — Kush Heroes Journey, the series' visual reference"
    desc = ("الشخصيات والأماكن وأسلوب الظل النوبي لمسلسل رحلة أبطال كوش، مع برومبتات جاهزة للنسخ." if ar else
            "Characters, places and the Nubian Shadow style of the animated series Kush Heroes Journey, with prompts to copy.")
    links = [("index.html", u["home"]), ("#characters", "الشخصيات" if ar else "Characters"),
             ("#places", "الأماكن" if ar else "Places"), ("#style", "الأسلوب" if ar else "The Style"), ("#studio", u["studio"])]
    out = [head(lang, "heroes", title, desc), nav(lang, "heroes", links)]
    out.append(scene_hero(SVG_HEROES, "ياسين وميرا وزياد أمام أهرامات مروي" if ar else "Yaseen, Mira and Ziad before the pyramids of Meroe",
                          "رحلة أبطال كوش" if ar else "Kush Heroes",
                          "مسلسل رسوم متحركة عربي عن آثار السودان" if ar else "An Arabic animated series at the landmarks of Sudan",
                          "ثلاثة أطفال وعالمة آثار يحلّون ألغازاً حقيقية في مواقع السودان التاريخية. هذه الصفحة مرجعهم البصري الثابت." if ar else
                          "Three children and an archaeologist solve real puzzles at Sudan's historic sites. This page is their fixed visual reference.",
                          [("#studio", "ابدأ بالبرومبتات" if ar else "Create with the prompts"), ("#characters", "تعرّف على الأبطال" if ar else "Meet the heroes")],
                          u["illustration"], lang, "مرجع المسلسل" if ar else "The series reference"))
    out.append("    <main>\n")
    cards = '        <div class="cast">\n'
    for cid, en, arn, age_en, age_ar, d_en, d_ar, colours in CHARACTERS:
        swatches = "".join(f'<span style="background:{c}" title="{c}"></span>' for c in colours)
        cards += f"""          <article class="card">
            <h3>{escape(arn if ar else en)}</h3>
            <p class="age">{escape(age_ar if ar else age_en)}</p>
            <p>{escape(d_ar if ar else d_en)}</p>
            <p class="swatches" aria-label="{'الألوان الثابتة' if ar else 'Fixed colours'}">{swatches}</p>
          </article>
"""
    cards += "        </div>\n"
    out.append(section("characters", "الشخصيات" if ar else "The Characters", cards,
                       "تصاميم ثابتة لا تتغير من حلقة إلى حلقة، حتى يُعرف كل طفل فوراً في أي لقطة. المرجع: دليل إنتاج المسلسل، الإصدار 2.0." if ar else
                       "Fixed designs that never change between episodes, so each child is known at once in any shot. Source: the series production bible, version 2.0."))
    rows = '        <ol class="places">\n'
    for ep, en, arn, n_en, n_ar, page in PLACES:
        more = f' <a href="{page}">{"صفحة المملكة في الأطلس" if ar else "Its kingdom in the Atlas"}</a>' if page else ""
        rows += f'          <li><span class="ep">{"الحلقة" if ar else "Episode"} {ep}</span><strong>{escape(arn if ar else en)}</strong><span>{escape(n_ar if ar else n_en)}{more}</span></li>\n'
    rows += "        </ol>\n"
    out.append(section("places", "الأماكن" if ar else "The Places", rows,
                       "كل حلقة في موقع حقيقي. الخلفيات تلتزم بالتفاصيل الأثرية، فيمكن إيقاف أي لقطة وتعلّم شيء منها." if ar else
                       "Every episode is set at a real site. Backgrounds keep to the archaeological detail, so any frame can be paused and learnt from."))
    style = f"""        <div class="facets">
          <article><h3>{'الخط' if ar else 'Outline'}</h3><p>{'خط خارجي سميك أسود دافئ للشخصيات، أسمك للقريب وأرفع للبعيد، وبلا خطوط في الخلفيات البعيدة.' if ar else 'Bold warm-black outlines on the characters, thicker near and thinner far, none on distant backgrounds.'}</p></article>
          <article><h3>{'الظل' if ar else 'Shading'}</h3><p>{'ثلاث درجات فقط: ضوء كامل وظل متوسط وظل عميق، مع إضاءة حافية ذهبية ثابتة في المشاهد الخارجية.' if ar else 'Three tones only: full light, mid shadow, deep shadow, with a constant golden rim light outdoors.'}</p></article>
          <article><h3>{'الخلفيات' if ar else 'Backgrounds'}</h3><p>{'مرسومة رقمياً بأسلوب المائية الجافة والغواش، في ثلاث طبقات عمق: مقدمة ووسط وخلفية.' if ar else 'Digitally hand-painted in dry watercolour and gouache, in three depth layers: fore, mid and background.'}</p></article>
          <article><h3>{'الألوان' if ar else 'Colour'}</h3><p>{'ذهبي الرمل #D4A840 في كل حلقة، ولون إضافي لكل حلقة: أزرق البحر في سواكن وأخضر الدندر.' if ar else 'Sand gold #D4A840 in every episode, plus one colour per episode: sea blue at Suakin, green at Dinder.'}</p></article>
        </div>
        <textarea id="style-lock" rows="6" readonly dir="ltr" lang="en" aria-label="{'قفل الأسلوب' if ar else 'Style lock'}">{escape(STYLE_LOCK)}</textarea>
        <div class="actions"><button type="button" class="button ghost" data-copy="#style-lock">{'انسخ قفل الأسلوب' if ar else 'Copy the style lock'}</button></div>
"""
    out.append(section("style", "أسلوب الظل النوبي" if ar else "The Nubian Shadow Style", style,
                       "شخصيات ثلاثية الأبعاد بتظليل مسطّح فوق خلفيات مرسومة يدوياً، مستوحاة من الفن النوبي والسوداني: الأنماط الهندسية وألوان الخزف المروي." if ar else
                       "Cel-shaded 3D characters over hand-painted backgrounds, drawing on Nubian and Sudanese art: geometric patterns and the colours of Meroitic pottery."))
    out.append(studio(lang, "heroes", "اختر الشخصية والمكان، انسخ البرومبت، والصقه في أي أداة توليد. كل برومبت يحمل الأسلوب والألوان الثابتة." if ar else
                      "Choose a character and a place. Copy the prompt. Paste it into any generator. Every prompt carries the fixed style and colours."))
    out.append(sources(lang, [
        "تصاميم الشخصيات والحلقات وأسلوب الظل النوبي من دليل إنتاج رحلة أبطال كوش، الإصدار 2.0." if ar else
        "Character designs, episodes and the Nubian Shadow style come from the Kush Heroes Journey production bible, version 2.0.",
        "!" + ("حقائق المواقع في صفحات " if ar else "Facts about the sites are on the ") + f'<a href="napata.html">{u["napata"]}</a>' + (" و" if ar else " and ") + f'<a href="meroe.html">{u["meroe"]}</a>' + (" بمصادرها." if ar else " pages, with their sources."),
        "الشخصيات خيالية. لا تستخدم صور أطفال حقيقيين مرجعاً للتوليد." if ar else "The characters are fictional. Do not use photos of real children as generation references.",
    ]))
    out.append("    </main>\n")
    out.append(footer(lang, scripts=("atlas.js", "data/heroes.js", "studio.js")))
    return "".join(out)


# ---------------------------------------------------------------- home


def page_index(lang):
    ar = lang == "ar"
    u = UI[lang]
    root = "../" if ar else ""
    title = "أطلس كوش: شاهد كوش القديمة، ثم اصنعها بأمانة" if ar else "Kush Atlas — See ancient Kush, then create it faithfully"
    desc = ("دليل بصري مجاني للسودان القديم مع برومبتات مبنية على التاريخ لصور وفيديو الذكاء الاصطناعي: كرمة ونبتة ومروي." if ar else
            "A free visual guide to ancient Sudan with historically grounded prompts for AI images and video: Kerma, Napata and Meroe.")
    links = [("#about", "عن الأطلس" if ar else "About"), ("#kingdoms", u["chapters"]),
             ("#series", u["heroes"]), ("#how", "طريقة الاستخدام" if ar else "How it works")]
    out = [head(lang, "index", title, desc), nav(lang, "index", links)]
    out.append(f"""    <div id="top" class="hero">
      <img class="fallback" src="{root}images/hero.jpg" alt="" />
      <div class="hero-content">
        <p class="eyebrow">{'كرمة · نبتة · مروي' if ar else 'Kerma · Napata · Meroe'}</p>
        <h1>{'أطلس كوش' if ar else 'Kush Atlas'}</h1>
        <p class="sub">{'شاهد كوش القديمة، ثم اصنعها بأمانة.' if ar else 'See ancient Kush. Then create it, faithfully.'}</p>
        <p class="lead">{'دليل بصري مجاني لممالك السودان القديمة، لمن يحكي القصص بالصور. مرّر لتسافر على النيل عبر ثلاثة آلاف عام.' if ar else 'A free visual guide to the ancient kingdoms of Sudan, made for people who tell stories with pictures. Scroll to travel the Nile across three thousand years.'}</p>
        <p class="cta">
          <a class="button" href="#kingdoms">{'استكشف الممالك' if ar else 'Explore the kingdoms'}</a>
          <a class="button ghost" href="kerma.html#studio">{'اصنع صورتك' if ar else 'Make your own image'}</a>
        </p>
      </div>
      <p class="credit">{escape('المشهد ثلاثي الأبعاد رسم توضيحي' if ar else 'The 3D scene is an illustration')}</p>
{cue(lang)}    </div>
    <main>
""")
    out.append(f"""      <section id="about">
        <h2>{'ما هذا؟' if ar else 'What Is This?'}</h2>
        <p class="statement">{escape('اطلب من أداة ذكاء اصطناعي صورة للسودان القديم، وغالباً ستعطيك مصر أو خيالاً بحتاً. أطلس كوش يعطيك التفاصيل لتصيب: من كان هؤلاء الناس، وماذا لبسوا، وماذا بنوا، والكلمات الدقيقة التي تطلب ذلك من أداة التوليد.' if ar else 'Ask an AI tool for ancient Sudan and it often hands you Egypt, or pure fantasy. Kush Atlas gives you the details to get it right: who these people were, what they wore, what they built, and the exact words that ask a generator for it.')}</p>
      </section>
""")
    kingdoms = [
        ("kerma.html", f'<img src="{root}images/city.jpg" alt="" loading="lazy" />', u["kerma"], "2500 – 1500 ق.م · الدفوفة والرماة" if ar else "2500 – 1500 BCE · The Deffufa and the archers"),
        ("napata.html", SVG_BARKAL.format(label=""), u["napata"], "900 – 270 ق.م · جبل البركل وملوك مصر" if ar else "900 – 270 BCE · Jebel Barkal and the kings of Egypt"),
        ("meroe.html", SVG_MEROE.format(label=""), u["meroe"], "270 ق.م – 350 م · الأهرامات والكنداكات" if ar else "270 BCE – 350 CE · Pyramids and queens"),
    ]
    cards = "".join(f'          <a class="poster" href="{h}">{img}<span><strong>{escape(name)}</strong>{escape(note)}</span></a>\n' for h, img, name, note in kingdoms)
    out.append(section("kingdoms", u["chapters"], f'        <div class="posters">\n{cards}        </div>\n',
                       "ثلاث ممالك متتالية على النيل نفسه. لكل مملكة حقائقها ومصادرها واستوديو برومبت خاص بها." if ar else
                       "Three kingdoms in turn on the same river. Each has its facts, its sources and its own Prompt Studio."))
    out.append(f"""      <section id="series" class="band">
        <h2>{escape(u['heroes'])}</h2>
        <p class="statement">{escape('الأطلس هو أيضاً المرجع البصري لمسلسل رحلة أبطال كوش: ياسين وميرا وزياد، وأماكن حلقاتهم الخمس، وأسلوب الظل النوبي.' if ar else 'The Atlas is also the visual reference for the animated series Kush Heroes Journey: Yaseen, Mira and Ziad, the places of their five episodes, and the Nubian Shadow style.')}</p>
        <p class="cta center"><a class="button" href="heroes.html">{'افتح مرجع المسلسل' if ar else 'Open the series reference'}</a></p>
      </section>
""")
    steps = [("اختر مشهداً" if ar else "Choose a scene", "الموضوع والأسلوب والزاوية والإضاءة. صورة أو فيديو." if ar else "Pick a subject, a style, a view and the light. Image or video."),
             ("انسخ البرومبت" if ar else "Copy the prompt", "زر واحد ينسخه مع قائمة ما يجب ألا تحتويه الصورة." if ar else "One button copies it, with the list of things the picture must not contain."),
             ("الصق وولّد" if ar else "Paste and create", "استخدمه في أي أداة صور أو فيديو. Gemini وCopilot مجانيان." if ar else "Use it in the image or video tool you like. Gemini and Copilot are free.")]
    items = "".join(f"<li><h3>{escape(a)}</h3><p>{escape(b)}</p></li>" for a, b in steps)
    out.append(section("how", "طريقة الاستخدام" if ar else "How It Works",
                       f'        <ol class="steps">{items}</ol>\n        <p class="intro">{escape("لصنّاع الأفلام والمحتوى، والمعلمين والطلاب، وفناني الألعاب والقصص المصورة، وكل مهتم بتاريخ السودان." if ar else "For filmmakers and content creators, teachers and students, game and comic artists, and anyone curious about Sudan’s history.")}</p>\n'))
    out.append(f"""      <section id="honesty">
        <h2>{'أمين بالتصميم' if ar else 'Honest by Design'}</h2>
        <p class="statement">{escape('الصور المولّدة خيال وليست دليلاً، ونحن نوسمها بذلك. هذه طبعة أولى: ليست كل عبارة لها مرجعها بعد. إن وجدت خطأ، ' if ar else 'Generated pictures are imagination, not evidence, and we label them. This is a first edition: not every statement has its own citation yet. If you find a mistake, ')}{link(ISSUES, 'أخبرنا' if ar else 'tell us')}.</p>
        <p class="cta center"><a class="button" href="kerma.html">{'ابدأ بكرمة' if ar else 'Start with Kerma'}</a></p>
      </section>
    </main>
""")
    out.append(footer(lang, met=False))
    return "".join(out)


# ---------------------------------------------------------------- cinema edition
# Full-screen photoreal scenes (AI-generated reconstructions, Seedream 5.5, Dec 2026).
# The site switches from the 3D stage to the cinema edition once every hero still is in
# images/cinema/. A shot whose file is missing is left out, so a page never shows a hole.

CINEMA_DIR = ROOT / "images" / "cinema"
CINEMA = {
    # key: (place en, place ar, title en, title ar, line en, line ar)
    "k-deffufa": ("Kerma · c. 1700 BCE", "كرمة · نحو 1700 ق.م", "The Western Deffufa", "الدفوفة الغربية",
                  "One solid block of mudbrick at the heart of the town: the great temple of Kerma.",
                  "كتلة واحدة صلبة من الطوب اللبن في قلب المدينة: معبد كرمة الكبير."),
    "k-potter": ("Kerma · c. 1700 BCE", "كرمة · نحو 1700 ق.م", "A Kerma beaker", "كأس كرمة",
                 "Thin walls, a glossy black rim and a silvery band: the pottery Kerma is famous for.",
                 "جدران رقيقة وحافة سوداء لامعة وحزام فضي: الفخار الذي اشتهرت به كرمة."),
    "n-barkal": ("Napata · c. 680 BCE", "نبتة · نحو 680 ق.م", "Jebel Barkal", "جبل البركل",
                 "The holy mountain of Kush, a lone flat-topped mesa with the temple of Amun at its foot.",
                 "الجبل المقدس في كوش، هضبة منفردة مسطحة القمة ومعبد آمون عند سفحها."),
    "n-king": ("Napata · c. 690 BCE", "نبتة · نحو 690 ق.م", "A king of Napata", "ملك من نبتة",
               "The Kushite cap crown with two cobras, often read as one for Kush and one for Egypt.",
               "التاج الكوشي اللاصق بكوبرتين، ويُقرأ غالباً أن واحدة لكوش والأخرى لمصر."),
    "n-pyramids": ("Nuri · c. 650 BCE", "نوري · نحو 650 ق.م", "The pyramids of Nuri", "أهرامات نوري",
                   "Steep and narrow. Taharqa was the first king of Kush buried here.",
                   "حادة وضيقة. طهارقا أول ملوك كوش الذين دُفنوا هنا."),
    "n-procession": ("Napata · c. 690 BCE", "نبتة · نحو 690 ق.م", "A royal procession", "موكب ملكي",
                     "Kings of Kush came to Jebel Barkal to be crowned by the god Amun.",
                     "كان ملوك كوش يأتون إلى جبل البركل ليتوَّجوا عند الإله آمون."),
    "m-pyramids": ("Meroe · c. 100 CE", "مروي · نحو 100 م", "The pyramids of Meroe", "أهرامات مروي",
                   "More pyramids stand in Sudan than in Egypt, and Meroe has the most of them.",
                   "في السودان أهرامات أكثر مما في مصر، ومروي فيها أكثرها."),
    "m-kandake": ("Meroe · 1st century CE", "مروي · القرن الأول م", "A kandake", "كنداكة",
                  "Some queens of Meroe ruled in their own right, and Greek and Roman writers knew the title.",
                  "حكمت بعض ملكات مروي بأنفسهن، وعرف الكتّاب الإغريق والرومان هذا اللقب."),
    "m-lion": ("Naqa · 1st century CE", "النقعة · القرن الأول م", "Naqa", "النقعة",
               "A sandstone temple alone in the desert, where Kush honoured Apedemak, its lion god.",
               "معبد من الحجر الرملي وحده في الصحراء، حيث كرّمت كوش أبادماك، إلهها الأسد."),
    "m-iron": ("Meroe · 1st century BCE", "مروي · القرن الأول ق.م", "The iron of Meroe", "حديد مروي",
               "Heaps of slag around the city still mark where Meroe smelted its iron.",
               "ما زالت تلال الخبث حول المدينة تدل على المكان الذي صهرت فيه مروي حديدها."),
    "h-suakin": ("Suakin · today", "سواكن · اليوم", "Suakin", "سواكن",
                 "Coral-stone houses on the Red Sea, the setting of episode 3.",
                 "بيوت من حجر المرجان على البحر الأحمر، مكان الحلقة الثالثة."),
    "h-dinder": ("Dinder · today", "الدندر · اليوم", "Dinder National Park", "محمية الدندر",
                 "Water holes, acacia and antelope, the setting of episode 5.",
                 "برك الماء والأكاسيا والظباء، مكان الحلقة الخامسة."),
}
# page: (hero still or None to keep the page's own hero picture, [(shot, before section id)])
SHOTS = {
    "index": (None, [("k-deffufa", "kingdoms"), ("n-barkal", "kingdoms"), ("m-pyramids", "kingdoms"), ("h-suakin", "series")]),
    "kerma": (None, [("k-deffufa", "archer"), ("k-potter", "artifacts")]),
    "napata": ("n-barkal", [("n-king", "figure"), ("n-procession", "studio"), ("n-pyramids", "series")]),
    "meroe": ("m-pyramids", [("m-kandake", "figure"), ("m-lion", "studio"), ("m-iron", "series")]),
    "heroes": ("m-pyramids", [("n-barkal", "places"), ("h-suakin", "style"), ("h-dinder", "studio")]),
}
AI_LABEL = {"en": "AI-generated reconstruction", "ar": "إعادة بناء مولّدة بالذكاء الاصطناعي"}


def still(key):
    return (CINEMA_DIR / f"{key}.jpg").exists()


def cinema_on():
    return all(still(hero) for hero, _ in SHOTS.values() if hero)


def shot(lang, key):
    ar = lang == "ar"
    root = "../" if ar else ""
    pen, par, ten, tar, len_, lar = CINEMA[key]
    place, title, line = (par, tar, lar) if ar else (pen, ten, len_)
    return f"""    <div class="shot" aria-label="{escape(title)}">
      <div class="shot-frame">
        <img src="{root}images/cinema/{key}.jpg" alt="{escape(title)} ({escape(AI_LABEL[lang])})" loading="lazy" decoding="async" />
        <div class="shot-text">
          <p class="eyebrow">{escape(place)}</p>
          <p class="shot-title">{escape(title)}</p>
          <p class="shot-line">{escape(line)}</p>
          <p class="credit">{escape(AI_LABEL[lang])}</p>
        </div>
      </div>
    </div>
"""


def to_cinema(lang, page, html):
    import re
    root = "../" if lang == "ar" else ""
    hero, shots = SHOTS[page]
    html = html.replace('<body data-scene=', '<body class="cinema" data-scene=', 1)
    html = html.replace('    <canvas id="stage" aria-hidden="true"></canvas>\n    <div class="veil" aria-hidden="true"></div>\n', "", 1)
    html = re.sub(r'\n    <script type="module" src="[^"]*scene3d\.js[^"]*"></script>',
                  f'\n    <script src="{root}js/cinema.js?v={VERSION}"></script>', html, count=1)
    if hero:
        _, _, title, title_ar, _, _ = CINEMA[hero]
        alt = f"{title_ar if lang == 'ar' else title} ({AI_LABEL[lang]})"
        img = f'<img class="fallback still" src="{root}images/cinema/{hero}.jpg" alt="{escape(alt)}" />'
        html = re.sub(r'<svg class="fallback scene".*?</svg>', lambda m: img, html, count=1, flags=re.S)
    else:
        html = html.replace('<img class="fallback"', '<img class="fallback still"', 1)
    html = re.sub(r'(<div id="top" class="hero">.*?<p class="credit">).*?(</p>)',
                  lambda m: m.group(1) + escape(AI_LABEL[lang]) + m.group(2), html, count=1, flags=re.S)
    html = html.replace("<p class=\"cue\">مرّر لتبدأ الرحلة</p>", "<p class=\"cue\">مرّر</p>").replace(
        '<p class="cue">Scroll to travel</p>', '<p class="cue">Scroll</p>')
    for a, b in (
        ("This chapter has no generated pictures yet. These prompts are ready: make the picture in a free tool, compare it with the sources, and keep only what holds up.",
         "The full-screen scenes on this page were made from prompts like these. Make your own in a free tool, compare it with the sources, and keep only what holds up."),
        ("هذا الفصل بلا صور مولّدة حتى الآن. البرومبتات جاهزة: ولّد الصورة بأداة مجانية، وقارنها بالمصادر، واحتفظ فقط بما يصمد أمامها.",
         "المشاهد بملء الشاشة في هذه الصفحة صُنعت ببرومبتات مثل هذه. ولّد صورتك بأداة مجانية، وقارنها بالمصادر، واحتفظ فقط بما يصمد أمامها."),
        ("The scene at the top of this page is a drawn illustration, not a reconstruction. Generated pictures are imagination, not evidence.",
         "The full-screen scenes on this page are AI-generated reconstructions (Seedream 5.5). Generated pictures are imagination, not evidence."),
        ("المشهد أعلى الصفحة رسم توضيحي وليس إعادة بناء. الصور المولّدة خيال وليست دليلاً.",
         "المشاهد بملء الشاشة في هذه الصفحة إعادة بناء مولّدة بالذكاء الاصطناعي (Seedream 5.5). الصور المولّدة خيال وليست دليلاً."),
    ):
        html = html.replace(a, b)
    for key, before in shots:
        if still(key):
            marker = f'      <section id="{before}"'
            html = html.replace(marker, shot(lang, key) + marker, 1)
    return html


BUILDERS = {"index": page_index, "kerma": page_kerma, "napata": lambda l: page_kingdom(l, "napata"),
            "meroe": lambda l: page_kingdom(l, "meroe"), "heroes": page_heroes}


def main():
    (ROOT / "ar").mkdir(exist_ok=True)
    for lang in ("en", "ar"):
        for page in PAGES:
            target = ROOT / ("ar" if lang == "ar" else "") / f"{page}.html"
            html = BUILDERS[page](lang)
            if cinema_on():
                html = to_cinema(lang, page, html)
            target.write_text(html, encoding="utf-8")
            print("wrote", target.relative_to(ROOT))


if __name__ == "__main__":
    main()

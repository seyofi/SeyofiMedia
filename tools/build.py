"""Build the Kush Atlas site: every page in English and in Arabic (RTL, Cairo).

Run from the repository root:  python3 tools/build.py
It writes index.html, kerma.html, napata.html and meroe.html at the root and
the same four pages under ar/. Edit the content here, never the generated HTML.
"""

from html import escape
from pathlib import Path

from story import STORIES
from read import PIECES, W as READ_SOURCES, STORY_NOTE
from eras import ERAS

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://seyofi.github.io/SeyofiMedia/"
PAGES = ["index", "kerma", "napata", "meroe", "nubia", "funj"]
VERSION = "19"  # bump to make browsers fetch the new CSS and scripts
SCENES = {"index": "journey", "kerma": "kerma", "napata": "napata", "meroe": "meroe", "nubia": "nubia", "funj": "funj"}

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
        "nubia": "Christian Nubia",
        "funj": "The Funj",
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
        "tell": "History of ancient Sudan, with sources. Found a mistake?",
        "tell_link": "Tell us",
        "next": "Pictures To Make Next",
        "next_intro": "This chapter has no generated pictures yet. These prompts are ready: make the picture in a free tool, compare it with the sources, and keep only what holds up.",
        "chapters": "The Kingdoms",
    },
    "ar": {
        "home": "الرئيسية",
        "kerma": "كرمة",
        "napata": "نبتة",
        "meroe": "مروي",
        "nubia": "النوبة المسيحية",
        "funj": "الفونج",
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
        "tell": "تاريخ السودان القديم مع مصادره. وجدت خطأ؟ ",
        "tell_link": "أخبرنا",
        "next": "صور جاهزة للتوليد",
        "next_intro": "هذا الفصل بلا صور مولّدة حتى الآن. البرومبتات جاهزة: ولّد الصورة بأداة مجانية، وقارنها بالمصادر، واحتفظ فقط بما يصمد أمامها.",
        "chapters": "الممالك",
    },
}

ISSUES = "https://github.com/seyofi/SeyofiMedia/issues"
# Cloudflare Web Analytics token for seyofi.github.io (free, no cookies). Empty = no counter.
CF_BEACON = ""
PUBLISHED = "2026-12-27"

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


def head(lang, page, title, description, og=None, kind="website", ld=None):
    root = "../" if lang == "ar" else ""
    path = f"{page}.html" if page != "index" else ""
    canonical = f"{SITE}{'ar/' if lang == 'ar' else ''}{path}"
    card = og or page
    if not (ROOT / "images" / "og" / f"{card}-{lang}.jpg").exists():
        card = "index"
    image = f"{SITE}images/og/{card}-{lang}.jpg?v={VERSION}"
    alt = "أطلس كوش: " + title if lang == "ar" else title
    if lang == "en" and page == "index":
        # Arabic is the front door: a first visit to the English home goes to ar/, unless the
        # visitor chose English (the language link or any English page stores the choice).
        pick = ('<script>try{if(localStorage.getItem("kush-lang")!=="en"&&!/bot|crawl|spider|slurp/i.test(navigator.userAgent))'
                'location.replace("ar/"+location.hash)}catch(e){}</script>')
    else:
        pick = f'<script>try{{localStorage.setItem("kush-lang","{lang}")}}catch(e){{}}</script>'
    data = ""
    if ld:
        import json
        data = f'\n    <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
    return f"""<!doctype html>
<html lang="{'ar' if lang == 'ar' else 'en'}" dir="{'rtl' if lang == 'ar' else 'ltr'}">
  <head>
    <meta charset="utf-8" />
    {pick}
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>{escape(title)}</title>
    <meta name="description" content="{escape(description)}" />
    <meta name="theme-color" content="#0a0806" />
    <meta property="og:title" content="{escape(title)}" />
    <meta property="og:description" content="{escape(description)}" />
    <meta property="og:type" content="{kind}" />
    <meta property="og:url" content="{canonical}" />
    <meta property="og:site_name" content="{'أطلس كوش' if lang == 'ar' else 'Kush Atlas'}" />
    <meta property="og:locale" content="{'ar_AR' if lang == 'ar' else 'en_US'}" />
    <meta property="og:image" content="{image}" />
    <meta property="og:image:width" content="1200" />
    <meta property="og:image:height" content="630" />
    <meta property="og:image:alt" content="{escape(alt)}" />
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:title" content="{escape(title)}" />
    <meta name="twitter:description" content="{escape(description)}" />
    <meta name="twitter:image" content="{image}" />
    <link rel="canonical" href="{canonical}" />
    <link rel="alternate" hreflang="en" href="{SITE}{path}" />
    <link rel="alternate" hreflang="ar" href="{SITE}ar/{path}" />
    <link rel="alternate" hreflang="x-default" href="{SITE}ar/{path}" />{data}
    <link rel="icon" href="{ICON}" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link rel="stylesheet" href="{FONTS[lang]}" />
    <link rel="stylesheet" href="{root}styles.css?v={VERSION}" />
  </head>
  <body data-scene="{SCENES.get(page, "journey")}">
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
        for p in ("index", "kerma", "napata", "meroe", "nubia", "funj")
    )
    other_lang = "en" if lang == "ar" else "ar"
    return f"""    <header class="nav">
      <a class="brand" href="index.html">{'أطلس كوش' if lang == 'ar' else 'Kush Atlas'}</a>
      <nav aria-label="{'الأقسام' if lang == 'ar' else 'Sections'}">
{items}
      </nav>
      <a class="lang" href="{switch}" hreflang="{other_lang}" lang="{other_lang}" onclick="try{{localStorage.setItem('kush-lang','{other_lang}')}}catch(e){{}}">{u['other']}</a>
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
        ("nubia.html", u["nubia"]),
        ("funj.html", u["funj"]),
    ]


def footer(lang, met=False, scripts=()):
    u = UI[lang]
    root = "../" if lang == "ar" else ""
    tags = "\n".join(f'    <script src="{root}js/{name}?v={VERSION}"></script>' for name in (*scripts, "motion.js"))
    tags += f'\n    <script src="{root}js/cinema.js?v={VERSION}"></script>'
    if CF_BEACON:
        tags += ('\n    <script defer src="https://static.cloudflareinsights.com/beacon.min.js" '
                 f'data-cf-beacon=\'{{"token": "{CF_BEACON}"}}\'></script>')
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


def creators(lang, kingdom):
    ar = lang == "ar"
    title = "للمبدعين" if ar else "For Creators"
    text = (f"إن كنت تصنع صوراً أو فيديو عن {kingdom}، فهذه برومبتات مبنية على ما سبق من تاريخ، تساعد أدوات التوليد على الابتعاد عن الصورة المصرية الشائعة. الصور المولّدة خيال وليست دليلاً."
            if ar else f"If you make pictures or video about {kingdom}, these prompts are built on the history above and help generators avoid the usual Egyptian look. Generated pictures are imagination, not evidence.")
    return f'      <section id="creators" class="creators">\n        <h2>{title}</h2>\n        <p class="statement">{escape(text)}</p>\n      </section>\n'


def sources(lang, paragraphs):
    title = "المصادر والأمانة" if lang == "ar" else "Sources and Honesty"
    body = "".join(f"        <p>{t(p)}</p>\n" for p in paragraphs)
    return f'      <section id="sources">\n        <h2>{title}</h2>\n{body}      </section>\n'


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



# ---------------------------------------------------------------- Kerma


def page_kerma(lang):
    ar = lang == "ar"
    u = UI[lang]
    root = "../" if ar else ""
    title = "أطلس كوش: كرمة، أول مملكة كبرى على النيل الأوسط" if ar else "Kush Atlas — Kerma, the first great kingdom of the Middle Nile"
    desc = ("كرمة، أول مملكة كبرى على النيل الأوسط في السودان: مدينتها ودفوفتها ورماتها وفخارها، مع المصادر."
            if ar else "Kerma, the first great kingdom of the Middle Nile in Sudan: its city, its Deffufa, its archers and its pottery, with sources.")
    links = [("index.html", u["home"]),
             ("#kingdom", "المملكة" if ar else "The Kingdom"),
             ("#archer", "الرامي" if ar else "The Archer"),
             ("#artifacts", "القطع" if ar else "Artifacts"),
             ("#creators", "للمبدعين" if ar else "For creators"),
             ("napata.html", u["napata"])]
    out = [head(lang, "kerma", title, desc), nav(lang, "kerma", links)]
    out.append(f"""    <div id="top" class="hero">
      <img class="fallback" src="{root}images/hero.jpg" alt="{escape('رامٍ من كرمة يطل على البلدة والدفوفة الغربية عند الغروب' if ar else 'A Kerma archer overlooking the town and the Western Deffufa at sunset')} ({escape(u['ai'])})" />
      <div class="hero-content">
        <p class="eyebrow">{'الفصل الأول · نحو 2500 ق.م' if ar else 'Chapter I · c. 2500 BCE'}</p>
        <h1>{'كرمة' if ar else 'Kerma'}</h1>
        <p class="sub">{'أول مملكة كبرى على النيل الأوسط' if ar else 'The first great kingdom of the Middle Nile'}</p>
        <p class="lead">{escape('قبل أربعة آلاف عام، في ما يُعرف اليوم بشمال السودان، قامت مدينة من الطوب اللبن ورماة مهرة على ضفة النهر. هذه قصتها كما يرويها علم الآثار.' if ar else 'Four thousand years ago, in what is now northern Sudan, a city of mud brick and master archers rose beside the river. This is its story, as archaeology tells it.')}</p>
        <p class="cta">
          <a class="button" href="#kingdom">{'ادخل المملكة' if ar else 'Enter the kingdom'}</a>
          <a class="button ghost" href="#artifacts">{'شاهد القطع' if ar else 'See the artifacts'}</a>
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
    met = [("545772", "beaker.jpg", "كأس كرمة الكلاسيكي، نحو 1802 – 1640 ق.م" if ar else "Classic Kerma beaker, c. 1802 – 1640 BCE", "كأس كرمة كلاسيكي بحافة سوداء وقاعدة حمراء" if ar else "Classic Kerma beaker with a black rim and red base"),
           ("546967", "bowl-1.jpg", "طبق من فخار كرمة، نحو 1580 – 1458 ق.م" if ar else "Kerma ware bowl, c. 1580 – 1458 BCE", "طبق من فخار كرمة" if ar else "Kerma ware bowl"),
           ("546969", "bowl-2.jpg", "طبق من فخار كرمة، نحو 1580 – 1458 ق.م" if ar else "Kerma ware bowl, c. 1580 – 1458 BCE", "طبق من فخار كرمة" if ar else "Kerma ware bowl")]
    arts = '        <div class="artifacts">\n' + "".join(
        f'          <figure><a href="https://www.metmuseum.org/art/collection/search/{oid}" rel="noopener noreferrer" target="_blank"><img src="{root}images/{img}" alt="{escape(alt)}" loading="lazy" /></a><figcaption>{escape(cap)}</figcaption></figure>\n'
        for oid, img, cap, alt in met) + "        </div>\n"
    out.append(section("artifacts", "من المتحف" if ar else "From the Museum", arts,
                       "قطع حقيقية من فخار كرمة. التصوير: متحف المتروبوليتان للفنون، ملكية عامة." if ar else "Real Kerma ware. Photographs by The Metropolitan Museum of Art, public domain."))
    out.append(sources(lang, [
        "!" + ("هذه الطبعة الأولى مأخوذة من مكتبة أطلس كوش، و<strong>ليست كل عبارة مربوطة بعد بمرجع محدد</strong>. تعامل معها كمسودة، لا كمرجع علمي نهائي." if ar else
               "This first edition is drawn from the Kush Atlas library, and <strong>not every statement is yet linked to a specific citation</strong>. Treat it as a draft, not a final scholarly reference."),
        "مراجع عامة: أعمال شارل بونيه وجورج رايسنر وديريك ولزبي ولازلو تورك؛ الهيئة القومية للآثار والمتاحف في السودان؛ متحف كرمة." if ar else
        "General references: the work of Charles Bonnet, George A. Reisner, Derek Welsby and László Török; the National Corporation for Antiquities and Museums, Sudan; Kerma Museum.",
        "!" + (escape("شكل الدفوفة الغربية وحجمها: ") if ar else escape("The shape and size of the Western Deffufa: ")) + link("https://en.wikipedia.org/wiki/Western_Deffufa", "Western Deffufa (Wikipedia)") + (" و" if ar else " and ") + "G. A. Reisner, <em>Excavations at Kerma</em> (1923).",
        "مشاهد الناس والأماكن إعادة بناء بالذكاء الاصطناعي وليست دليلاً. أدوات التوليد تخطئ في التفاصيل التاريخية، فراجع كل نتيجة." if ar else
        "Scenes of people and places are AI-generated reconstructions, not evidence. Generators get historical details wrong, so check every result.",
    ]))
    out.append(creators(lang, "كرمة" if ar else "Kerma"))
    out.append(studio(lang, "kerma", "اختر المشهد، انسخ البرومبت، والصقه في أي أداة توليد." if ar else "Choose your scene. Copy the prompt. Paste it into any generator."))
    gallery = '        <div class="gallery">\n'
    gallery += prompt_card(lang, "prompt-hero", "الحراسة فوق كرمة" if ar else "The watch over Kerma", HERO_PROMPT, "hero.jpg", "رامٍ يطل على كرمة والدفوفة الغربية" if ar else "A Kerma archer overlooking the town and the Western Deffufa")
    gallery += prompt_card(lang, "prompt-city", "زقاق تحت الدفوفة" if ar else "A lane below the Deffufa", CITY_PROMPT, "city.jpg", "زقاق في كرمة القديمة تحت الدفوفة الغربية" if ar else "A lane in ancient Kerma below the Western Deffufa")
    gallery += prompt_card(lang, "prompt-portrait", "الرامي على ضوء النار" if ar else "The archer by firelight", PORTRAIT_PROMPT, "portrait.jpg", "بورتريه لرامٍ من كرمة على ضوء النار" if ar else "Portrait of a Kerma archer by firelight")
    gallery += "        </div>\n"
    out.append(section("gallery", "صُنعت بهذه البرومبتات" if ar else "Made With These Prompts", gallery,
                       "البرومبتات التي صنعت صور هذه الصفحة. الكلمات نفسها تعطي صورة مختلفة كل مرة، فقارن كل نتيجة بالمصادر." if ar else
                       "The prompts behind the pictures on this page. The same words give a different picture every time, so compare each result with the sources."))
    leather = f"""        <textarea id="leather-prompt" rows="4" readonly dir="ltr" lang="en" aria-label="{'برومبت مادة الجلد' if ar else 'Leather material prompt'}">{escape(LEATHER_PROMPT)}</textarea>
        <div class="actions"><button type="button" class="button ghost" data-copy="#leather-prompt">{'انسخ برومبت الجلد' if ar else 'Copy leather prompt'}</button></div>
"""
    out.append(section("leather", "المادة: الجلد" if ar else "Material: Leather", leather,
                       "جلد الماعز والضأن والبقر والإبل، استُخدم في كرمة للعتاد والصنادل والقطع الطقسية. لا تتشابه قطعتان. المراجعة العلمية قيد الانتظار." if ar else
                       "Goat, sheep, cattle and camel hide, used in Kerma for equipment, sandals and ceremonial objects. No two pieces look alike. Scientific review pending."))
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
            "desc": "Napata and Jebel Barkal in Sudan: the sacred mountain, the temple of Amun and the kings who ruled Egypt, with sources.",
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
            "desc": "نبتة وجبل البركل في السودان: الجبل المقدس ومعبد آمون والملوك الذين حكموا مصر، مع المصادر.",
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
            "desc": "Meroe, Naqa and Musawwarat es-Sufra in Sudan: the pyramids, the queens, the script and the iron of Kush, with sources.",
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
            "sources": [
                f"!{link(UNESCO_MEROE, 'UNESCO: Archaeological Sites of the Island of Meroe')}: heartland of Kush from the 8th century BCE to the 4th century CE; Meroe, Naqa and Musawwarat es-Sufra; pyramids, temples and water works.",
                f"!{link('https://en.wikipedia.org/wiki/Mero%C3%AB', 'Meroë (Wikipedia)')}: more than 200 pyramids; Meroitic script; the kandake; iron; Apedemak.",
                f"!{link('https://en.wikipedia.org/wiki/Naqa', 'Naqa (Wikipedia)')}: the Lion Temple of Apedemak, King Natakamani and Queen Amanitore.",
                "The scene at the top of this page is a drawn illustration, not a reconstruction. Generated pictures are imagination, not evidence.",
            ],
        },
        "ar": {
            "title": "أطلس كوش: مروي، مملكة الكنداكات والأهرامات",
            "desc": "مروي والنقعة والمصورات الصفراء في السودان: الأهرامات والكنداكات والكتابة والحديد في كوش، مع المصادر.",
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
             ("#figure", c["figure_title"]), ("#sources", "المصادر" if ar else "Sources"), ("#creators", "للمبدعين" if ar else "For creators")]
    out = [head(lang, key, c["title"], c["desc"]), nav(lang, key, links)]
    out.append(scene_hero(cfg["svg"], c["scene"], c["h1"], c["sub"], c["lead"],
                          [("#kingdom", "ادخل المملكة" if ar else "Enter the kingdom"), ("#figure", c["figure_title"])],
                          u["illustration"], lang, c["eyebrow"]))
    out.append(facts(c["facts"]))
    out.append("    <main>\n")
    label, marks = c["timeline"]
    out.append(section("kingdom", "المملكة" if ar else "The Kingdom", timeline(label, marks) + facets(c["facets"]), c["intro"]))
    figure = specs(c["specs"]).replace("          <dl", "        <dl") + f'        <p class="note center">{t(c["spec_source"])}</p>\n'
    out.append(section("figure", c["figure_title"], figure, c["figure_intro"]).replace('<section id="figure">', '<section id="figure" class="solo">'))
    out.append(sources(lang, c["sources"]))
    out.append(creators(lang, u[key]))
    out.append(studio(lang, key, c["studio_intro"]))
    cards = '        <div class="gallery even">\n' + "".join(
        prompt_card(lang, pid, cap_ar if ar else cap_en, text) for pid, cap_en, cap_ar, text in cfg["prompts"]) + "        </div>\n"
    out.append(section("next", u["next"], cards, u["next_intro"]))
    out.append("    </main>\n")
    out.append(footer(lang, scripts=("atlas.js", f"data/{key}.js", "studio.js")))
    return "".join(out)


# ---------------------------------------------------------------- home


def poster_art(root, key):
    if (ROOT / "images" / "cinema" / f"{key}.jpg").exists():
        return f'<img src="{root}images/cinema/{key}.jpg" alt="" loading="lazy" />'
    return '<div class="frame-empty" aria-hidden="true"></div>'


def page_index(lang):
    ar = lang == "ar"
    u = UI[lang]
    root = "../" if ar else ""
    title = "أطلس كوش: حضارات السودان القديم على النيل" if ar else "Kush Atlas — The ancient civilizations of Sudan on the Nile"
    desc = ("تاريخ ممالك كوش الثلاث في السودان، كرمة ونبتة ومروي، كما يرويه علم الآثار ومع مصادره." if ar else
            "The history of the three kingdoms of Kush in Sudan, Kerma, Napata and Meroe, as archaeology tells it, with sources.")
    links = [("#about", "عن الأطلس" if ar else "About"), ("#kingdoms", u["chapters"]),
             ("#legacy", "لماذا كوش" if ar else "Why Kush"), ("#creators", "للمبدعين" if ar else "For creators")]
    ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "أطلس كوش" if ar else "Kush Atlas",
          "alternateName": "Kush Atlas" if ar else "أطلس كوش", "url": f"{SITE}{'ar/' if ar else ''}",
          "inLanguage": lang, "description": desc, "publisher": {"@type": "Organization", "name": "Seyofi Intelligent Core"}}
    out = [head(lang, "index", title, desc, ld=ld), nav(lang, "index", links)]
    out.append(f"""    <div id="top" class="hero">
      <img class="fallback" src="{root}images/hero.jpg" alt="" />
      <div class="hero-content">
        <p class="eyebrow">{'كرمة · نبتة · مروي' if ar else 'Kerma · Napata · Meroe'}</p>
        <h1>{'أطلس كوش' if ar else 'Kush Atlas'}</h1>
        <p class="sub">{'حضارات السودان القديم على ضفاف النيل.' if ar else 'The ancient civilizations of Sudan, on the banks of the Nile.'}</p>
        <p class="lead">{'أربعة آلاف عام على النيل: مدن من الطوب اللبن، وملوك حكموا مصر، وأهرامات أكثر مما في مصر، وممالك مسيحية، وسلطنة على النيل الأزرق. مرّر لتسافر على النيل.' if ar else 'Four thousand years on the Nile: cities of mud brick, kings who ruled Egypt, more pyramids than Egypt has, Christian kingdoms, and a sultanate on the Blue Nile. Scroll to travel the Nile.'}</p>
        <p class="cta">
          <a class="button" href="#kingdoms">{'استكشف الممالك' if ar else 'Explore the kingdoms'}</a>
          <a class="button ghost" href="#legacy">{'لماذا كوش' if ar else 'Why Kush matters'}</a>
        </p>
      </div>
      <p class="credit">{escape('المشهد ثلاثي الأبعاد رسم توضيحي' if ar else 'The 3D scene is an illustration')}</p>
{cue(lang)}    </div>
    <main>
""")
    out.append(f"""      <section id="about">
        <h2>{'حضارة على النيل' if ar else 'A Civilization on the Nile'}</h2>
        <p class="statement">{escape('قبل أن تقوم أهرامات مروي بألفي عام، كانت كرمة مدينة كبيرة على النيل. أطلس كوش يحكي قصة ثلاث ممالك سودانية متتالية، كرمة ونبتة ومروي، بما يقوله علم الآثار ومع مصادره.' if ar else 'Two thousand years before the pyramids of Meroe rose, Kerma was already a great town on the Nile. Kush Atlas tells the story of three Sudanese kingdoms in turn, Kerma, Napata and Meroe, as archaeology tells it, with its sources.')}</p>
      </section>
""")
    kingdoms = [
        ("kerma.html", f'<img src="{root}images/city.jpg" alt="" loading="lazy" />', u["kerma"], "2500 – 1500 ق.م · الدفوفة والرماة" if ar else "2500 – 1500 BCE · The Deffufa and the archers"),
        ("napata.html", f'<img src="{root}images/cinema/n-barkal.jpg" alt="" loading="lazy" />', u["napata"], "900 – 270 ق.م · جبل البركل وملوك مصر" if ar else "900 – 270 BCE · Jebel Barkal and the kings of Egypt"),
        ("meroe.html", f'<img src="{root}images/cinema/m-pyramids.jpg" alt="" loading="lazy" />', u["meroe"], "270 ق.م – 350 م · الأهرامات والكنداكات" if ar else "270 BCE – 350 CE · Pyramids and queens"),
        ("nubia.html", poster_art(root, "x-dongola"), u["nubia"], "350 – 1500 م · الكنائس والرماة والبقط" if ar else "350 – 1500 CE · Churches, archers and the Baqt"),
        ("funj.html", poster_art(root, "f-sennar"), u["funj"], "1504 – 1821 · سنار والنيل الأزرق" if ar else "1504 – 1821 · Sennar and the Blue Nile"),
    ]
    cards = "".join(f'          <a class="poster" href="{h}">{img}<span><strong>{escape(name)}</strong>{escape(note)}</span></a>\n' for h, img, name, note in kingdoms)
    out.append(section("kingdoms", u["chapters"], f'        <div class="posters">\n{cards}        </div>\n',
                       "خمس حقب متتالية على النيل نفسه، لكل منها مدنها وآثارها ومصادرها." if ar else
                       "Five eras in turn on the same river, each with its cities, its monuments and its sources."))
    legacy = [
        ("ملوك حكموا مصر" if ar else "Kings who ruled Egypt",
         f"!{'من نحو 744 إلى 656 ق.م حكم ملوك نبتة مصر بوصفهم الأسرة الخامسة والعشرين، ومنهم بعانخي وطهارقا' if ar else 'From about 744 to 656 BCE the kings of Napata ruled Egypt as its Twenty-fifth Dynasty, among them Piye and Taharqa'} ({link('https://en.wikipedia.org/wiki/Twenty-fifth_Dynasty_of_Egypt', 'ويكيبيديا' if ar else 'Wikipedia')})."),
        ("أهرامات أكثر من مصر" if ar else "More pyramids than Egypt",
         f"!{'في مروي وحدها أكثر من 200 هرم، صغيرة وشديدة الانحدار، ولكل منها معبد قرابين' if ar else 'Meroe alone has more than 200 pyramids, small and steep, each with an offering chapel'} ({link('https://en.wikipedia.org/wiki/Mero%C3%AB', 'ويكيبيديا' if ar else 'Wikipedia')})."),
        ("كتابة خاصة بها" if ar else "A script of its own",
         f"!{'منذ القرن الثالث ق.م كتبت كوش لغتها بالخط المروي. يقرأ العلماء حروفه، لكن اللغة نفسها ما زالت غير مفهومة جيداً' if ar else 'From the 3rd century BCE Kush wrote its language in the Meroitic script. Scholars can read its letters, but the language itself is still poorly understood'} ({link('https://en.wikipedia.org/wiki/Mero%C3%AB', 'ويكيبيديا' if ar else 'Wikipedia')})."),
        ("تراث عالمي" if ar else "World Heritage",
         f"!{'اليونسكو تدرج جبل البركل ومواقع نبتة، والمواقع الأثرية لجزيرة مروي، في قائمة التراث العالمي' if ar else 'UNESCO lists Jebel Barkal and the sites of the Napatan region, and the archaeological sites of the Island of Meroe, as World Heritage'} ({link('https://whc.unesco.org/en/list/1073', 'نبتة' if ar else 'Napata')}{'، ' if ar else ', '}{link('https://whc.unesco.org/en/list/1336', 'مروي' if ar else 'Meroe')})."),
    ]
    out.append(section("legacy", "لماذا كوش" if ar else "Why Kush Matters", facets(legacy)))
    out.append(f"""      <section id="creators" class="creators">
        <h2>{'للمبدعين' if ar else 'For Creators'}</h2>
        <p class="statement">{escape('في آخر كل مملكة قسم صغير ببرومبتات لصنع صور تلك الحقبة بأمانة، بعيداً عن الصورة المصرية الشائعة.' if ar else 'At the end of each kingdom is a small section of prompts for making pictures of that era faithfully, away from the usual Egyptian look.')}</p>
        <p class="cta center"><a class="button ghost" href="kerma.html#creators">{'برومبتات كرمة' if ar else 'Kerma prompts'}</a></p>
      </section>
""")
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
    "m-lion": ("Naqa · 1st century CE", "النقعة · القرن الأول م", "The Lion Temple", "معبد الأسد",
               "On its gateway King Natakamani and Queen Amanitore strike their enemies; on its walls stands Apedemak, the lion-headed god of Kush.",
               "على بوابته يضرب الملك نتكاماني والملكة أماني توري أعداءهما، وعلى جدرانه يقف أبادماك، إله كوش برأس الأسد."),
    "m-iron": ("Meroe · 1st century BCE", "مروي · القرن الأول ق.م", "The iron of Meroe", "حديد مروي",
               "Heaps of slag around the city still mark where Meroe smelted its iron.",
               "ما زالت تلال الخبث حول المدينة تدل على المكان الذي صهرت فيه مروي حديدها."),
}
# page: (hero still or None to keep the page's own hero picture, [(shot, before section id)])
SHOTS = {
    "index": (None, [("k-deffufa", "kingdoms"), ("n-barkal", "kingdoms"), ("m-pyramids", "kingdoms")]),
    "kerma": (None, []),
    "napata": ("n-barkal", []),
    "meroe": ("m-pyramids", []),
    "nubia": (None, []),
    "funj": (None, []),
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


def story(lang, page):
    ar = lang == "ar"
    root = "../" if ar else ""
    cfg = STORIES[page]
    src_word = "المصدر" if ar else "Source"
    out = [f'    <div id="story" class="story" aria-label="{escape(cfg["title"][0 if ar else 1])}">\n      <p class="era" aria-hidden="true"><span class="era-when"></span><span class="era-bar"><i></i></span></p>\n']
    for image, beats in cfg["chapters"]:
        out.append(f"""      <div class="chapter">
        <div class="chapter-frame">
          {f'<img src="{root}images/{image}" alt="" loading="lazy" decoding="async" />' if (ROOT / "images" / image).exists() else '<div class="frame-empty" aria-hidden="true"></div>'}
          <p class="credit">{escape(AI_LABEL[lang]) if (ROOT / "images" / image).exists() else ""}</p>
        </div>
        <div class="beats">
""")
        for a_when, a_title, a_text, e_when, e_title, e_text, url, label in beats:
            when, title, text = (a_when, a_title, a_text) if ar else (e_when, e_title, e_text)
            out.append(f"""          <article class="beat" data-when="{escape(when)}"><div class="beat-card">
            <p class="eyebrow">{escape(when)}</p>
            <h3>{escape(title)}</h3>
            <p>{escape(text)}</p>
            <p class="src">{src_word}: {link(url, label)}</p>
          </div></article>
""")
        out.append("        </div>\n      </div>\n")
    href, a_t, a_x, e_t, e_x, a_btn, e_btn = cfg["next"]
    t_, x_, b_ = (a_t, a_x, a_btn) if ar else (e_t, e_x, e_btn)
    out.append(f"""      <div class="story-next">
        <p class="story-next-title">{escape(t_)}</p>
        <p class="story-next-line">{escape(x_)}</p>
        <p class="cta center"><a class="button" href="{href}">{escape(b_)}</a></p>
      </div>
    </div>
""")
    return "".join(out)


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
    if page in STORIES:
        html = html.replace('    <main>\n', '    <main>\n' + story(lang, page), 1)
    def motion(m):
        key = m.group(2)
        if not (CINEMA_DIR / f"{key}.mp4").exists():
            return m.group(0)
        cls = f' class="{m.group(1)}"' if m.group(1) else ""
        src = f"{root}images/cinema/{key}"
        return (f'<video{cls} src="{src}.mp4" poster="{src}.jpg" autoplay muted loop playsinline preload="metadata" aria-hidden="true"></video>')
    for key, before in shots:
        if still(key):
            marker = f'      <section id="{before}"'
            html = html.replace(marker, shot(lang, key) + marker, 1)
    html = re.sub(r'<img (?:class="([^"]*)" )?src="(?:\.\./)?images/cinema/([a-z-]+)\.jpg"[^>]*/>', motion, html)
    return html



# ---------------------------------------------------------------- the eras after Kush


def page_era(lang, key):
    ar = lang == "ar"
    root = "../" if ar else ""
    cfg = ERAS[key]
    c = cfg[lang]
    links = [("index.html", UI[lang]["home"]), ("#kingdom", "الحقبة" if ar else "The Era"),
             ("#sources", "المصادر" if ar else "Sources"), ("#creators", "للمبدعين" if ar else "For creators")]
    out = [head(lang, key, c["title"], c["desc"]), nav(lang, key, links)]
    hero = cfg["hero"]
    has = (CINEMA_DIR / f"{hero}.jpg").exists()
    art = (f'<img class="fallback still" src="{root}images/cinema/{hero}.jpg" alt="" />' if has
           else '<div class="fallback frame-empty" aria-hidden="true"></div>')
    out.append(f"""    <div id="top" class="hero">
      {art}
      <div class="hero-content">
        <p class="eyebrow">{escape(c['eyebrow'])}</p>
        <h1>{escape(c['h1'])}</h1>
        <p class="sub">{escape(c['sub'])}</p>
        <p class="lead">{escape(c['lead'])}</p>
        <p class="cta"><a class="button" href="#story">{'ادخل القصة' if ar else 'Enter the story'}</a><a class="button ghost" href="#kingdom">{'الحقبة باختصار' if ar else 'The era in short'}</a></p>
      </div>
      <p class="credit">{escape(AI_LABEL[lang]) if has else ''}</p>
{cue(lang)}    </div>
""")
    out.append(facts(c["facts"]))
    out.append("    <main>\n")
    label, marks = c["timeline"]
    out.append(section("kingdom", "الحقبة" if ar else "The Era", timeline(label, marks) + facets(c["facets"]), c["intro"]))
    out.append(sources(lang, c["sources"]))
    out.append(creators(lang, UI[lang][key]))
    cards = '        <div class="gallery even">\n' + "".join(
        prompt_card(lang, pid, cap_ar if ar else cap_en, text) for pid, cap_en, cap_ar, text in cfg["prompts"]) + "        </div>\n"
    out.append(section("next", UI[lang]["next"], cards, UI[lang]["next_intro"]))
    out.append("    </main>\n")
    out.append(footer(lang))
    return "".join(out)


# ---------------------------------------------------------------- articles and stories

KIND = {"article": ("مقالة", "Article"), "story": ("قصة", "Story")}
ERA = {"kerma": ("كرمة · 2500 – 1500 ق.م", "Kerma · 2500 – 1500 BCE"),
       "napata": ("نبتة · 900 – 270 ق.م", "Napata · 900 – 270 BCE"),
       "meroe": ("مروي · 270 ق.م – 350 م", "Meroe · 270 BCE – 350 CE")}


def minutes(lang, piece):
    words = len(" ".join(piece[lang]["body"]).split())
    n = max(1, -(-words // (170 if lang == "ar" else 210)))
    if lang == "ar":
        return "دقيقة قراءة" if n == 1 else ("دقيقتا قراءة" if n == 2 else f"{n} دقائق قراءة")
    return f"{n} min read"


def read_card(lang, piece):
    ar = lang == "ar"
    root = "../" if ar else ""
    c = piece[lang]
    kind = KIND[piece["kind"]][0 if ar else 1]
    return (f'          <a class="read-card{" is-story" if piece["kind"] == "story" else ""}" href="read-{piece["slug"]}.html">'
            f'<img src="{root}images/{piece["image"]}" alt="" loading="lazy" />'
            f'<span class="read-body"><span class="read-kind">{escape(kind)} · {escape(minutes(lang, piece))}</span>'
            f'<strong>{escape(c["title"])}</strong><span class="read-dek">{escape(c["dek"])}</span></span></a>\n')


def read_section(lang, kingdom):
    ar = lang == "ar"
    items = [p for p in PIECES if p["kingdom"] == kingdom]
    name = UI[lang][kingdom]
    cards = "".join(read_card(lang, p) for p in items)
    more = f'        <p class="cta center"><a class="button ghost" href="library.html">{"كل المقالات والقصص" if ar else "All articles and stories"}</a></p>\n'
    return section("read", f"اقرأ عن {name}" if ar else f"Read about {name}",
                   f'        <div class="reads">\n{cards}        </div>\n{more}',
                   "مقالتان وقصة، كل واحدة بمصادرها." if ar else "Two articles and a story, each with its sources.")


def strip_stage(html):
    html = html.replace('    <canvas id="stage" aria-hidden="true"></canvas>\n    <div class="veil" aria-hidden="true"></div>\n', "", 1)
    return html.replace('<body data-scene=', '<body class="cinema reading-page" data-scene=', 1)


def body_html(lines):
    out = []
    for line in lines:
        if line.startswith("## "):
            out.append(f"        <h2>{escape(line[3:])}</h2>\n")
        elif line.startswith("> "):
            out.append(f"        <blockquote><p>{escape(line[2:])}</p></blockquote>\n")
        else:
            out.append(f"        <p>{escape(line)}</p>\n")
    return "".join(out)


def read_links(lang):
    ar = lang == "ar"
    return site_links(lang) + [("library.html", "المكتبة" if ar else "Library")]


def page_read(lang, piece):
    ar = lang == "ar"
    root = "../" if ar else ""
    c = piece[lang]
    page = f"read-{piece['slug']}"
    kind = KIND[piece["kind"]][0 if ar else 1]
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": c["title"], "description": c["dek"],
          "inLanguage": lang, "datePublished": PUBLISHED, "image": f"{SITE}images/{piece['image']}",
          "url": f"{SITE}{'ar/' if ar else ''}{page}.html",
          "author": {"@type": "Organization", "name": "Kush Atlas", "url": SITE},
          "publisher": {"@type": "Organization", "name": "Seyofi Intelligent Core"},
          "citation": [READ_SOURCES[k][0] for k in piece["sources"]],
          "isPartOf": {"@type": "WebSite", "name": "أطلس كوش" if ar else "Kush Atlas", "url": SITE}}
    out = [head(lang, page, f"{c['title']} | {'أطلس كوش' if ar else 'Kush Atlas'}", c["dek"], og=piece["kingdom"], kind="article", ld=ld),
           nav(lang, page, read_links(lang))]
    out.append(f"""    <div id="top" class="hero article-hero">
      <img class="fallback still" src="{root}images/{piece['image']}" alt="" />
      <div class="hero-content">
        <p class="eyebrow">{escape(kind)} · {escape(ERA[piece['kingdom']][0 if ar else 1])}</p>
        <h1>{escape(c['title'])}</h1>
        <p class="sub">{escape(c['dek'])}</p>
        <p class="meta">{escape(minutes(lang, piece))}</p>
      </div>
      <p class="credit">{escape(AI_LABEL[lang])}</p>
    </div>
    <main class="reading">
      <article class="article">
""")
    if piece["kind"] == "story":
        out.append(f'        <p class="story-note">{escape(STORY_NOTE[lang])}</p>\n')
    out.append(body_html(c["body"]))
    src = "".join(f'          <li>{link(*READ_SOURCES[k])}</li>\n' for k in piece["sources"])
    out.append(f"""        <aside class="article-sources">
          <h2>{'المصادر' if ar else 'Sources'}</h2>
          <ol>
{src}          </ol>
          <p class="note">{escape('الصورة أعلى الصفحة إعادة بناء مولّدة بالذكاء الاصطناعي، وليست دليلاً.' if ar else 'The picture at the top is an AI-generated reconstruction, not evidence.')}</p>
        </aside>
      </article>
""")
    others = [p for p in PIECES if p["kingdom"] == piece["kingdom"] and p is not piece]
    cards = "".join(read_card(lang, p) for p in others)
    kname = UI[lang][piece["kingdom"]]
    out.append(f"""      <section id="more">
        <h2>{'اقرأ أيضاً' if ar else 'Read next'}</h2>
        <div class="reads two">
{cards}        </div>
        <p class="cta center"><a class="button" href="{piece['kingdom']}.html">{f'ادخل قصة {kname}' if ar else f'Enter the story of {kname}'}</a> <a class="button ghost" href="library.html">{'المكتبة' if ar else 'Library'}</a></p>
      </section>
    </main>
""")
    out.append(footer(lang))
    return strip_stage("".join(out))


def page_library(lang):
    ar = lang == "ar"
    root = "../" if ar else ""
    title = "المكتبة | أطلس كوش" if ar else "Library | Kush Atlas"
    desc = ("مقالات وقصص عن ممالك كوش الثلاث، كرمة ونبتة ومروي، كل واحدة بمصادرها." if ar else
            "Articles and stories about the three kingdoms of Kush, Kerma, Napata and Meroe, each with its sources.")
    out = [head(lang, "library", title, desc, og="index"), nav(lang, "library", read_links(lang))]
    out.append(f"""    <div id="top" class="hero article-hero short">
      <img class="fallback still" src="{root}images/cinema/m-pyramids.jpg" alt="" />
      <div class="hero-content">
        <p class="eyebrow">{'كرمة · نبتة · مروي' if ar else 'Kerma · Napata · Meroe'}</p>
        <h1>{'المكتبة' if ar else 'Library'}</h1>
        <p class="sub">{escape(desc)}</p>
      </div>
      <p class="credit">{escape(AI_LABEL[lang])}</p>
    </div>
    <main class="reading">
""")
    for k in ("kerma", "napata", "meroe"):
        cards = "".join(read_card(lang, p) for p in PIECES if p["kingdom"] == k)
        out.append(f"""      <section id="{k}">
        <h2>{escape(UI[lang][k])}</h2>
        <p class="intro">{escape(ERA[k][0 if ar else 1])}</p>
        <div class="reads">
{cards}        </div>
        <p class="cta center"><a class="button ghost" href="{k}.html">{f'ادخل قصة {UI[lang][k]}' if ar else f'Enter the story of {UI[lang][k]}'}</a></p>
      </section>
""")
    out.append("    </main>\n")
    out.append(footer(lang))
    return strip_stage("".join(out))


def add_reading(lang, page, html):
    """Put each kingdom's articles before its sources, and a library teaser on the home page."""
    ar = lang == "ar"
    label = "اقرأ" if ar else "Read"
    if page in ("kerma", "napata", "meroe"):
        html = html.replace('      <section id="sources">', read_section(lang, page) + '      <section id="sources">', 1)
        html = html.replace('<a href="#creators">', f'<a href="#read">{label}</a>\n        <a href="#creators">', 1)
    elif page == "index":
        stories = [p for p in PIECES if p["kind"] == "story"]
        cards = "".join(read_card(lang, p) for p in stories)
        teaser = section("library", "المكتبة" if ar else "Library",
                         f'        <div class="reads">\n{cards}        </div>\n        <p class="cta center"><a class="button" href="library.html">{"كل المقالات والقصص" if ar else "All articles and stories"}</a></p>\n',
                         "تسع مقالات وقصص عن الممالك الثلاث. ابدأ بالقصص." if ar else "Nine articles and stories about the three kingdoms. Start with the stories.")
        html = html.replace('      <section id="creators"', teaser + '      <section id="creators"', 1)
        html = html.replace('<a href="#creators">', f'<a href="library.html">{"المكتبة" if ar else "Library"}</a>\n        <a href="#creators">', 1)
    return html


BUILDERS = {"index": page_index, "kerma": page_kerma, "napata": lambda l: page_kingdom(l, "napata"),
            "meroe": lambda l: page_kingdom(l, "meroe"), "nubia": lambda l: page_era(l, "nubia"),
            "funj": lambda l: page_era(l, "funj")}


def main():
    (ROOT / "ar").mkdir(exist_ok=True)
    for lang in ("en", "ar"):
        for page in PAGES:
            target = ROOT / ("ar" if lang == "ar" else "") / f"{page}.html"
            html = BUILDERS[page](lang)
            if cinema_on():
                html = to_cinema(lang, page, html)
            html = add_reading(lang, page, html)
            target.write_text(html, encoding="utf-8")
            print("wrote", target.relative_to(ROOT))
        extra = [("library", page_library(lang))] + [(f"read-{p['slug']}", page_read(lang, p)) for p in PIECES]
        for name, html in extra:
            target = ROOT / ("ar" if lang == "ar" else "") / f"{name}.html"
            target.write_text(html, encoding="utf-8")
            print("wrote", target.relative_to(ROOT))


def sitemap():
    names = PAGES + ["library"] + [f"read-{p['slug']}" for p in PIECES]
    rows = []
    for n in names:
        path = "" if n == "index" else f"{n}.html"
        for lang in ("ar", "en"):
            loc = f"{SITE}{'ar/' if lang == 'ar' else ''}{path}"
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{"ar/" if l == "ar" else ""}{path}"/>' for l in ("ar", "en"))
            rows.append(f"  <url><loc>{loc}</loc><lastmod>{PUBLISHED}</lastmod>{alts}</url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}sitemap.xml\n", encoding="utf-8")
    print("wrote sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
    sitemap()

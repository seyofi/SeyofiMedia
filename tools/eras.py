"""The two eras after Kush: Christian Nubia (c. 350 – 1500) and the Funj Sultanate (1504 – 1821).

Each era gets a page like the kingdoms of Kush: a hero, a scroll story (in story.py),
the era in short, sources, and prompts for creators. Hero and story images live in
images/cinema/; until a file is there, its frame shows plain dark ground, never a stand-in.
"""

MK = "https://en.wikipedia.org/wiki/Makuria"
AL = "https://en.wikipedia.org/wiki/Alodia"
FA = "https://en.wikipedia.org/wiki/Faras"
OD = "https://en.wikipedia.org/wiki/Old_Dongola"
DB = "https://en.wikipedia.org/wiki/Second_Battle_of_Dongola"
FU = "https://en.wikipedia.org/wiki/Funj_Sultanate"

ERAS = {
    "nubia": {
        "hero": "x-dongola",
        "era": ("نحو 350 – 1500 م", "c. 350 – 1500 CE"),
        "ar": {
            "title": "أطلس كوش: النوبة المسيحية، نوباديا والمقرة وعلوة",
            "desc": "الممالك النوبية المسيحية الثلاث بعد مروي: نوباديا والمقرة وعلوة، من نحو 350 إلى 1500 م، مع مصادرها.",
            "eyebrow": "الفصل الرابع · نحو 350 م",
            "h1": "النوبة المسيحية",
            "sub": "نوباديا والمقرة وعلوة",
            "lead": "بعد مروي قامت على النيل ثلاث ممالك نوبية، اعتنقت المسيحية وكتبت لغتها ورسمت كنائسها، وصمدت قرابة ألف عام.",
            "facts": [("الحقبة", "نحو 350 – 1500 م"), ("الأرض", "من أسوان إلى الخرطوم"), ("العواصم", "فرس، دنقلا، سوبا"), ("اشتهرت بـ", "الرسوم الجدارية والرماة والبقط")],
            "intro": "ثلاث ممالك على النيل نفسه: نوباديا في الشمال وعاصمتها فرس، والمقرة في الوسط وعاصمتها دنقلا، وقد ضمّت نوباديا في القرن السابع، وعلوة في الجنوب وعاصمتها سوبا.",
            "timeline": ("امتدت الممالك النوبية المسيحية من نحو 350 إلى 1500 م", [("350", "م", False), ("543", "المسيحية", True), ("652", "البقط", True), ("1317", "قاعة العرش مسجداً", True), ("1500", "سقوط سوبا", False)]),
            "facets": [
                ("الكتابة", f"!كتب النوبيون لغتهم النوبية القديمة بحروف مأخوذة من اليونانية، وأقدم نقش مؤرخ بها من عام 797. وكانت اليونانية لغة الكنيسة، والقبطية والعربية لغتي التجارة والرسائل (<a href=\"{MK}\" rel=\"noopener noreferrer\" target=\"_blank\">ويكيبيديا</a>)."),
                ("الرسوم", f"!في كاتدرائية فرس 169 لوحة جدارية بالألوان على الجص، من القرن الثامن إلى الرابع عشر: ملوك وأساقفة وقديسون ومشاهد من الكتاب المقدس (<a href=\"{FA}\" rel=\"noopener noreferrer\" target=\"_blank\">ويكيبيديا</a>)."),
                ("دنقلا", f"!قامت دنقلا حصناً في القرن الخامس، وفيها كنيسة بستة عشر عموداً من الجرانيت، وقاعة عرش من طابقين، ودير فيه نحو مئة لوحة جدارية (<a href=\"{OD}\" rel=\"noopener noreferrer\" target=\"_blank\">ويكيبيديا</a>)."),
                ("سوبا", f"!تغطي أطلال سوبا نحو 2.75 كيلومتر مربع، ولم يُعرف من كنائس علوة غير سبع، خمس منها في سوبا (<a href=\"{AL}\" rel=\"noopener noreferrer\" target=\"_blank\">ويكيبيديا</a>)."),
            ],
            "sources": [
                f"!<a href=\"{MK}\" rel=\"noopener noreferrer\" target=\"_blank\">Makuria (ويكيبيديا)</a>: النشأة، المسيحية، البقط، الكتابة، الانحدار.",
                f"!<a href=\"{AL}\" rel=\"noopener noreferrer\" target=\"_blank\">Alodia (ويكيبيديا)</a>: سوبا، أوصاف الأسواني وابن حوقل، السقوط.",
                f"!<a href=\"{FA}\" rel=\"noopener noreferrer\" target=\"_blank\">Faras (ويكيبيديا)</a> و<a href=\"{OD}\" rel=\"noopener noreferrer\" target=\"_blank\">Old Dongola (ويكيبيديا)</a>: الكاتدرائية والرسوم وقاعة العرش.",
                "المشاهد بملء الشاشة في هذه الصفحة إعادة بناء مولّدة بالذكاء الاصطناعي، وليست دليلاً.",
            ],
        },
        "en": {
            "title": "Kush Atlas: Christian Nubia, Nobadia, Makuria and Alodia",
            "desc": "The three Christian Nubian kingdoms after Meroe: Nobadia, Makuria and Alodia, c. 350 to 1500 CE, with sources.",
            "eyebrow": "Chapter four · c. 350 CE",
            "h1": "Christian Nubia",
            "sub": "Nobadia, Makuria and Alodia",
            "lead": "After Meroe three Nubian kingdoms rose on the Nile. They became Christian, wrote their own language, painted their churches, and lasted almost a thousand years.",
            "facts": [("Era", "c. 350 – 1500 CE"), ("Land", "From Aswan to Khartoum"), ("Capitals", "Faras, Dongola, Soba"), ("Famed for", "Wall paintings, archers, the Baqt")],
            "intro": "Three kingdoms on the same river: Nobadia in the north, capital Faras; Makuria in the middle, capital Dongola, which took in Nobadia in the 7th century; and Alodia in the south, capital Soba.",
            "timeline": ("The Christian Nubian kingdoms lasted from about 350 to 1500 CE", [("350", "CE", False), ("543", "Christianity", True), ("652", "The Baqt", True), ("1317", "Throne hall a mosque", True), ("1500", "Fall of Soba", False)]),
            "facets": [
                ("Writing", f"!Nubians wrote Old Nubian in a script taken from Greek; the oldest dated inscription is from 797. Greek was the church's language, Coptic and Arabic those of trade and letters (<a href=\"{MK}\" rel=\"noopener noreferrer\" target=\"_blank\">Wikipedia</a>)."),
                ("Paintings", f"!The cathedral of Faras held 169 wall paintings in tempera on plaster, from the 8th to the 14th century: kings, bishops, saints and Bible scenes (<a href=\"{FA}\" rel=\"noopener noreferrer\" target=\"_blank\">Wikipedia</a>)."),
                ("Dongola", f"!Dongola began as a 5th-century fortress, with a church of sixteen granite columns, a two-storey throne hall, and a monastery with about a hundred wall paintings (<a href=\"{OD}\" rel=\"noopener noreferrer\" target=\"_blank\">Wikipedia</a>)."),
                ("Soba", f"!The ruins of Soba cover about 2.75 square kilometres; only seven of Alodia's churches are known, five of them at Soba (<a href=\"{AL}\" rel=\"noopener noreferrer\" target=\"_blank\">Wikipedia</a>)."),
            ],
            "sources": [
                f"!<a href=\"{MK}\" rel=\"noopener noreferrer\" target=\"_blank\">Makuria (Wikipedia)</a>: origins, Christianity, the Baqt, writing, decline.",
                f"!<a href=\"{AL}\" rel=\"noopener noreferrer\" target=\"_blank\">Alodia (Wikipedia)</a>: Soba, the accounts of al-Aswani and Ibn Hawqal, the fall.",
                f"!<a href=\"{FA}\" rel=\"noopener noreferrer\" target=\"_blank\">Faras (Wikipedia)</a> and <a href=\"{OD}\" rel=\"noopener noreferrer\" target=\"_blank\">Old Dongola (Wikipedia)</a>: the cathedral, the paintings, the throne hall.",
                "The full-screen scenes on this page are AI-generated reconstructions, not evidence.",
            ],
        },
        "prompts": [
            ("dongola", "Old Dongola, capital of Makuria", "دنقلا العجوز، عاصمة المقرة",
             "Cinematic photorealistic historical reconstruction of Old Dongola, capital of the Christian Nubian kingdom of Makuria, Sudan, around 900 CE. A two-storey red-brick and mudbrick royal hall on a rocky ridge above the Nile, below it a town of mudbrick houses and a large church with grey granite columns and a domed roof, palm groves along the river, Nubian townspeople in white cotton robes. Golden hour, soft dust, anamorphic lens, 8K, deliberate lighting, soft contrast, film grain. 16:9. No text, no watermark. Avoid: European castle, Gothic cathedral, Egyptian temples, pyramids."),
            ("faras", "The cathedral of Faras", "رسوم كاتدرائية فرس",
             "Cinematic photorealistic interior of the cathedral of Faras, Christian Nubia, Sudan, around 1000 CE. Plastered mudbrick walls covered with large vivid wall paintings in Nubian Christian style: dark-skinned Nubian bishops and saints with large eyes in rich robes, red, yellow and ochre colours. Soft daylight through small high windows, oil lamps, a robed Nubian priest standing in front of the paintings. 8K, deliberate lighting, soft contrast, film grain. 16:9. No text, no watermark. Avoid: European faces, Byzantine gold mosaics, Gothic arches."),
            ("soba", "Soba, capital of Alodia", "سوبا، عاصمة علوة",
             "Cinematic photorealistic historical reconstruction of Soba, capital of the Nubian kingdom of Alodia, on the Blue Nile near present-day Khartoum, around 1100 CE. A wide town of mudbrick houses and red-brick churches, a busy riverside market with traders, cattle and camels, boats on the Blue Nile, acacia trees, flat savannah beyond. Morning light, haze over the river, 8K, deliberate lighting, soft contrast, film grain. 16:9. No text, no watermark. Avoid: pyramids, Egyptian temples, modern buildings."),
        ],
    },
    "funj": {
        "hero": "f-sennar",
        "era": ("1504 – 1821", "1504 – 1821"),
        "ar": {
            "title": "أطلس كوش: سلطنة الفونج وعاصمتها سنار",
            "desc": "سلطنة الفونج على النيل الأزرق، من تأسيس سنار عام 1504 إلى عام 1821، مع مصادرها.",
            "eyebrow": "الفصل الخامس · 1504",
            "h1": "سلطنة الفونج",
            "sub": "سنار على النيل الأزرق",
            "lead": "على أنقاض علوة قامت سلطنة إسلامية عاصمتها سنار، جمعت الفرسان والعلماء والتجار، وحكمت أكثر من ثلاثة قرون.",
            "facts": [("الحقبة", "1504 – 1821"), ("الأرض", "وسط السودان والنيل الأزرق"), ("العاصمة", "سنار"), ("اشتهرت بـ", "التجارة والفرسان وشيوخ الطرق")],
            "intro": "بدأت السلطنة حين أسس عمارة دنقس سنار عام 1504، وبلغت أوسع حدودها في أواخر القرن السابع عشر، ثم تفككت حتى أنهاها الجيش التركي المصري عام 1821.",
            "timeline": ("امتدت سلطنة الفونج من 1504 إلى 1821", [("1500", "م", False), ("1504", "سنار", True), ("1585", "حنّك", True), ("1744", "الدندر", True), ("1821", "النهاية", False)]),
            "facets": [
                ("الإسلام والعربية", f"!دعا السلاطين المتصوفة للاستقرار في المملكة، فانتشر الإسلام وصارت العربية لغة الإدارة والتجارة، ولغة البلاط نحو 1700 (<a href=\"{FU}\" rel=\"noopener noreferrer\" target=\"_blank\">ويكيبيديا</a>)."),
                ("التجارة", f"!في أواخر القرن السابع عشر وُصفت سنار بأنها تكاد تكون أعظم مدينة تجارية في أفريقيا، ووُجدت فيها عملات أجنبية مثل الريالات الإسبانية (<a href=\"{FU}\" rel=\"noopener noreferrer\" target=\"_blank\">ويكيبيديا</a>)."),
                ("الجيش", f"!في ذروتها نحو خمسة آلاف فارس بدروع من الجلد أو القماش المحشو أو الزرد، وقدّر الرحالة جيمس بروس عام 1772 نحو 14 ألف مقاتل مشاة من الرقيق (<a href=\"{FU}\" rel=\"noopener noreferrer\" target=\"_blank\">ويكيبيديا</a>)."),
                ("الحروب", f"!سحق الفونج غزواً عثمانياً في حنّك عام 1585، وهزموا جيش الحبشة على نهر الدندر عام 1744 (<a href=\"{FU}\" rel=\"noopener noreferrer\" target=\"_blank\">ويكيبيديا</a>)."),
            ],
            "sources": [
                f"!<a href=\"{FU}\" rel=\"noopener noreferrer\" target=\"_blank\">Funj Sultanate (ويكيبيديا)</a>: التأسيس، الإسلام والتعريب، الحروب، التجارة، الجيش، الهمج، النهاية.",
                f"!<a href=\"{AL}\" rel=\"noopener noreferrer\" target=\"_blank\">Alodia (ويكيبيديا)</a>: سقوط سوبا وعبد الله جمّاع.",
                "المشهد بملء الشاشة في هذه الصفحة إعادة بناء مولّدة بالذكاء الاصطناعي، وليس دليلاً.",
            ],
        },
        "en": {
            "title": "Kush Atlas: the Funj Sultanate and its capital Sennar",
            "desc": "The Funj Sultanate on the Blue Nile, from the founding of Sennar in 1504 to 1821, with sources.",
            "eyebrow": "Chapter five · 1504",
            "h1": "The Funj Sultanate",
            "sub": "Sennar on the Blue Nile",
            "lead": "On the ruins of Alodia rose a Muslim sultanate with Sennar as its capital, a meeting place of horsemen, scholars and traders that ruled for more than three centuries.",
            "facts": [("Era", "1504 – 1821"), ("Land", "Central Sudan and the Blue Nile"), ("Capital", "Sennar"), ("Famed for", "Trade, horsemen, Sufi shaykhs")],
            "intro": "The sultanate began when Amara Dunqas founded Sennar in 1504, reached its widest borders in the late 17th century, then came apart until the Turco-Egyptian army ended it in 1821.",
            "timeline": ("The Funj Sultanate lasted from 1504 to 1821", [("1500", "CE", False), ("1504", "Sennar", True), ("1585", "Hannik", True), ("1744", "Dinder", True), ("1821", "End", False)]),
            "facets": [
                ("Islam and Arabic", f"!The sultans invited Sufi holy men to settle, so Islam spread and Arabic became the language of government and trade, and of the court by about 1700 (<a href=\"{FU}\" rel=\"noopener noreferrer\" target=\"_blank\">Wikipedia</a>)."),
                ("Trade", f"!In the late 17th century Sennar was called close to the greatest trading city in Africa, and foreign coins such as Spanish reals circulated there (<a href=\"{FU}\" rel=\"noopener noreferrer\" target=\"_blank\">Wikipedia</a>)."),
                ("The army", f"!At its height about 5,000 horsemen in leather, quilted or mail armour; in 1772 the traveller James Bruce estimated some 14,000 enslaved infantry (<a href=\"{FU}\" rel=\"noopener noreferrer\" target=\"_blank\">Wikipedia</a>)."),
                ("Wars", f"!The Funj crushed an Ottoman invasion at Hannik in 1585 and beat an Ethiopian army on the Dinder river in 1744 (<a href=\"{FU}\" rel=\"noopener noreferrer\" target=\"_blank\">Wikipedia</a>)."),
            ],
            "sources": [
                f"!<a href=\"{FU}\" rel=\"noopener noreferrer\" target=\"_blank\">Funj Sultanate (Wikipedia)</a>: founding, Islam and Arabic, wars, trade, the army, the Hamaj, the end.",
                f"!<a href=\"{AL}\" rel=\"noopener noreferrer\" target=\"_blank\">Alodia (Wikipedia)</a>: the fall of Soba and Abdallah Jamma.",
                "The full-screen scene on this page is an AI-generated reconstruction, not evidence.",
            ],
        },
        "prompts": [
            ("sennar", "Sennar, capital of the Funj", "سنار، عاصمة الفونج",
             "Cinematic photorealistic historical reconstruction of Sennar, capital of the Funj Sultanate on the Blue Nile, Sudan, around 1700 CE. Heavy cavalry of the Funj in mail armour with long spears and shields riding past a large mudbrick royal compound and a mosque of mudbrick, a crowded market with traders from Egypt, Ethiopia and Arabia, camels and horses, the Blue Nile behind. Late afternoon golden light, dust in the air, 8K, deliberate lighting, soft contrast, film grain. 16:9. No text, no watermark. Avoid: European knights, Ottoman palaces, modern buildings."),
        ],
    },
}

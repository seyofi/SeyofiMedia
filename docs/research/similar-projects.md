# مشاريع مشابهة — ماذا نأخذ من كل واحد

- **التاريخ:** 2026-12-07
- **المصدر:** بحث ويب؛ الرخص وأعداد النجوم من صفحات المشاريع ومواقع تجميع، ويجب التحقق من ملف LICENSE قبل أي إعادة استخدام للكود.

> **قاعدة الرخص (ADR-0004):** لا ننسخ كوداً من مشاريع AGPL-3.0 إلى هذا المستودع. نأخذ الأفكار ونماذج البيانات
> وأنماط التجربة فقط، أو نشغّلها كخدمة منفصلة دون تعديل. كود MIT وApache-2.0 قابل لإعادة الاستخدام مع ذكر المصدر.

## أ) استوديوهات إنتاج بالذكاء الاصطناعي

| المشروع | الرخصة | ما نأخذه | المرحلة |
|---|---|---|---|
| [ArcReel](https://github.com/ArcReel/ArcReel) | AGPL-3.0 | مراحل المسار، ونموذج الأصول (شخصيات/مشاهد/دعائم)، وتعدد المزوّدين، وتتبّع التكلفة، والتصدير لمسودات CapCut. مبني على Claude Agent SDK | 1، 4، 5 |
| [EvoLinkAI AIDrama Studio](https://github.com/EvoLinkAI/ai-short-drama) | MIT | "ورشة الشخصيات" لثبات الملامح عبر اللقطات، وتقدير التكلفة (حوالي 1–5$ لدقيقتين) | 4 |
| [Toonflow](https://github.com/HBAI-Ltd/Toonflow-app) | Apache-2.0 في الـREADME، وبعض النسخ تذكر AGPL — يلزم تحقق | تجربة السكربت ← الستوريبورد، وإدارة الأصول. Node وTypeScript وVue | 2 |
| [huobao-drama](https://ossinsight.io/analyze/chatfire-AI/huobao-drama) | غير مؤكدة | مسار كامل من مُدخل واحد. Go وVue، حوالي 16.8 ألف نجمة | 2 |
| [Jellyfish](https://github.com/Forget-C/Jellyfish) | يلزم تحقق | لوحة ستوريبورد لتوليد عدة لقطات ومقارنتها | 2، 4 |
| [ViMax](https://github.com/hkuds/vimax) | يلزم تحقق | أدوار الوكلاء: مخرج، وكاتب سيناريو، ومنتج (مشروع بحثي) | 4 |
| [drama-skills](https://github.com/zenstory-ai/drama-skills) | MIT | "قفل الاستمرارية" وتثبيت الإطارات المرجعية لكل لقطة — يضاف إلى Prompt Pack | 4 |
| [ai-film-director](https://github.com/simodev25/ai-film-director) | يلزم تحقق | سلسلة وكلاء من القصة إلى الفيلم النهائي | مرجع |
| [take](https://github.com/XucroYuri/take) | يلزم تحقق | نمط تقديم الأدوات كخادم MCP للوكلاء | بعد الإطلاق |
| [awesome-ai-short-drama](https://github.com/charliewwdev/awesome-ai-short-drama) | قائمة | فهرس لمتابعة الجديد | — |

## ب) إدارة الإنتاج

| المشروع | الرخصة | ما نأخذه |
|---|---|---|
| [Kitsu](https://www.mintlify.com/cgwire/kitsu/introduction) (CGWire) | AGPL-3.0 | نموذج البيانات (إنتاج ← سيكونس ← لقطة، وأنواع المهام وحالاتها) ومسار المراجعة. بديل مفتوح لـ ShotGrid وftrack؛ الاستضافة من 20€ للمستخدم شهرياً. **بعد الإطلاق: تكامل عبر API بدل بناء الجدولة** |

## ج) المعرفة والتراث (KUSH ATLAS)

| المشروع | الرخصة | ما نأخذه |
|---|---|---|
| [Arches](https://www.archesproject.org/what-is-arches) (Getty وWMF) | AGPL-3.0 | لا نشغّله. نتبنّى معاييره: **CIDOC-CRM / Linked Art** لنمذجة الكيانات التراثية، و**SKOS** لقوائم المصطلحات (الحقب، والمناطق، والمواد). أكثر من 130 جهة تستخدمه |
| [Kanka](https://docs.kanka.io/en/latest/self-hosting.html) | الكود متاح للاطلاع، والرخصة غير واضحة | العلاقات بين الكيانات والخط الزمني في "كتاب العالم" |

## د) المنظمة الافتراضية (بعد الإطلاق)

| المشروع | الرخصة | ما نأخذه |
|---|---|---|
| [Paperclip](https://github.com/paperclipai/paperclip) | MIT | هيكل تنظيمي للوكلاء، وأدوار وتسلسل، وميزانية شهرية لكل وكيل، ومهام دورية، وموافقات بشرية. ينفّذ فكرة المنظمة الافتراضية المؤرشفة. Node وReact |

## هـ) مرجع تجاري

| المنتج | الملاحظة |
|---|---|
| [LTX Studio](https://ltx.studio) | المرجع لتجربة "سكربت ← مشاهد ← ستوريبورد ← فيديو". الأسعار تقريباً بين 12 و125$ شهرياً، والباقة المجانية لا تسمح بالاستخدام التجاري |
| StudioBinder وBoords وFilmustage | مراجع لتفكيك السكربت والستوريبورد وPDF للعملاء |

## و) مكوّنات جاهزة

| المكوّن | الرخصة | الاستخدام |
|---|---|---|
| [fountain-js](https://www.npmjs.com/package/fountain-js) / [screenplay-js](https://github.com/nguernse/screenplay-js) | يلزم تحقق | استيراد السكربت بصيغة Fountain (المرحلة 5) |
| [Payload CMS](https://payloadcms.com) | MIT | مرشّح لواجهة إدارة مكتبة المعرفة: لغة لكل حقل، وRTL لكل لغة، ومسودات ونسخ. يستخدم طبقة بيانات خاصة به، فيلزم تقييم التعارض مع Prisma (المرحلة 3) |
| [Storyboarder](https://wonderunit.com/software/storyboarder) | MIT مع استثناءات | مرجع لتجربة الستوريبورد ويقبل Fountain |

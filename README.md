# Mr. Marketer OS v1.2.0 — Public Edition
حزمة معرفة وتسويق متعددة المهارات باللغة العربية. هذه نسخة عامة منقحة تستبقي المهارات والمنهجيات دون بيانات المشاريع الخاصة. النطاق المطلوب 2025-01-01 – 2026-12-03؛ أقدم دليل مسترجع في يونيو 2025. لا تدعي اكتمال الأرشيف أو التدريب التقني أو استرجاع الملفات الأصلية. راجع core/sources.md.

**تحديث 1.2.0 (27 ديسمبر 2026):** إضافة منهجيات عمليات التسويق من مكتبتين، 53 مهارة مصدر موزعة في المراجع التشغيلية الفريدة ضمن الاثني عشر وضعًا الحاليًا. البحث والتسعير وتجارب التحويل والـCRM والاحتفاظ، قياس الإعلانات، البريد والإطلاق، الشراكات والمجتمع، SEO/ASO/الاكتشاف، وتسليم التصميم والإنتاج. سجل مصدر مستقل وحدود التحقق، دون استيراد موصلات أو أدوات طرف ثالث.

**تحديث 1.1.0 (27 ديسمبر 2026):** مراجع تشغيلية للمحتوى القصير والاحتفاظ وتحويل المحتوى وتموضع العلامة واستراتيجية YouTube، مبنية على مراجعة مصادر تعليمية مع توثيق حدود الدليل. يتضمن الإصدار 12 مهارة كما في السابق، ويعزل النتائج غير المدققة عن القواعد العامة.

## التثبيت حسب المنصة | Installation

> تم تحديث الدليل في 3 ديسمبر 2026 وفق الوثائق الرسمية. Mr. Marketer OS حزمة تعليمات وملفات معرفة، لا تحتاج API key أو MCP server خاص بها. تحتاج إلى حساب/تطبيق الوكيل المستهدف وصلاحيات التثبيت الخاصة به. لم تُختبر عمليات التثبيت فعليًا على كل منصة؛ لا تعني هذه التعليمات اعتمادًا من متاجر المنصات.

| المنصة | طريقة التثبيت | الاستدعاء |
|---|---|---|
| Claude Code | Plugin من GitHub marketplace أو محلي | `/mr-marketer:run` |
| Claude Web / Desktop chat | ZIP لكل Skill | اطلب المهارة بالاسم |
| ChatGPT Desktop / Codex | Portable Plugin عبر local marketplace | اختر الإضافة أو اذكرها بـ @ في ChatGPT؛ اطلب المهارة |
| ChatGPT Web (مساحة مؤهلة) | Upload plugin ZIP أو Upload skill | @ للإضافة، أو اطلب المهارة |
| ChatGPT الشخصي دون صلاحية رفع | Project + ملف المعرفة الموحد، أو Plugin Creator إذا توفر | أوامر نصية لا Slash مسجلة |
| Codex CLI | Agent Skills في .agents/skills | اذكر اسم المهارة أو اخترها من قائمة المهارات |
| Cursor | Agent Skills في .cursor/skills | اختر المهارة أو اطلبها بالاسم |
| Gemini CLI | gemini skills install | اطلب المهارة بالاسم |
| GitHub Copilot / VS Code | Agent Skills في .github/skills | اختر المهارة أو اطلبها بالاسم |
| وكلاء آخرون | Agent Skills أو ملف مرجعي موحد | حسب دعم الوكيل |

### 1. Claude Code — تثبيت Plugin من GitHub

تأكد من تثبيت Claude Code وتسجيل الدخول. من الطرفية:

```bash
claude plugin marketplace add mosa0in/Mr-Marketer-OS
claude plugin install mr-marketer@mr-marketer-marketplace
claude plugin list
claude
```

أو داخل جلسة Claude Code:

```text
/plugin marketplace add mosa0in/Mr-Marketer-OS
/plugin install mr-marketer@mr-marketer-marketplace
```

افتح جلسة جديدة عند الحاجة، ثم نفّذ:

```text
/mr-marketer:run حلل مشروعي التسويقي
/mr-marketer:strategy ابنِ استراتيجية بعد تحديد المعطيات
/mr-marketer:critical قيّم هذه الخطة
```

للتجربة المحلية دون تثبيت دائم:

```bash
git clone https://github.com/mosa0in/Mr-Marketer-OS.git
cd Mr-Marketer-OS
claude --plugin-dir .
```

[وثائق Claude Code Plugins](https://code.claude.com/docs/en/plugins) · [Marketplace](https://code.claude.com/docs/en/plugin-marketplaces)

### 2. تجهيز النسخ القابلة للنقل — مرة واحدة

لا ترفع ZIP المستودع كاملاً كمهارة واحدة. المهارات الأصلية في `skills/` تعتمد على النواة في `core/` وعلى سياق Claude Code. لذلك أضفنا أداة تجهيز تنسخ النواة داخل كل Skill، وتحول المسارات إلى مراجع نسبية، وتزيل متغيرات Claude الخاصة بالاستدعاء. لا تعدّل الأداة ملفات الإعدادات أو تثبّت شيئًا تلقائيًا.

المتطلبات: Git وPython 3.9+ (أو نزّل [ZIP المستودع](https://github.com/mosa0in/Mr-Marketer-OS/archive/refs/heads/main.zip) وفك الضغط، ثم افتح طرفية داخله).

```bash
git clone https://github.com/mosa0in/Mr-Marketer-OS.git
cd Mr-Marketer-OS
python scripts/build_portable.py
```

إذا كان المستودع موجودًا لديك، استخدم `git pull` بدل clone. إن لم يعمل python استخدم `python3` (macOS/Linux) أو `py -3` (Windows).

المخرجات في `dist/`:

- `skill-zips/mr-marketer-run.zip` — المنسق المستقل ومعه النواة ومراجع الأوضاع الـ11 الأخرى.
- `skill-zips/mr-marketer-*.zip` — 12 ملف ZIP مستقلًا (يتضمن المنسق).
- `portable-skills/` — مجلدات Skills مكتملة وجاهزة للنسخ لوكلاء البرمجة.
- `mr-marketer-openai.zip` — Plugin بصيغة Agent Plugins مع manifest محمول.
- `openai-marketplace/` — Marketplace محلي يحتوي Plugin الخاص بـ ChatGPT/Codex.
- `mr-marketer-reference.md` — النواة والمهارات كلها في مرجع نصي واحد للمحادثات العادية.

المخرجات مشتقة من المصدر نفسه؛ لا تعدل النسخ المولدة مباشرة. إذا حدثت النواة، أعد تشغيل أداة البناء.

### 3. Claude Web / Desktop — تثبيت Custom Skills

1. في Claude: Settings > Capabilities، فعّل إنشاء الملفات/تشغيل الكود إن لم يكن مفعّلًا.
2. انتقل إلى [Customize > Skills](https://claude.ai/customize/skills).
3. اضغط + ثم Create skill > Upload a skill.
4. اختر `dist/skill-zips/mr-marketer-run.zip` لاستخدام المنسق والمهارات كلها من مرجع واحد.
5. لتثبيت المهارات كعناصر منفصلة، ارفع ملفات ZIP الإضافية من `dist/skill-zips/` واحدًا تلو الآخر وفعّلها.
6. ابدأ محادثة واطلب: «استخدم مهارة mr-marketer-run لمراجعة خطتي». أو اطلب `mr-marketer-copywriter` مباشرة.

كل ZIP له مجلد Skill مستقل ونواة مضمّنة. أوامر Slash الأصلية المذكورة في القسم الأول تخص Claude Code، وليس بالضرورة واجهة المحادثة.

[وثائق استخدام Skills في Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [صيغة ZIP](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills)

### 4. ChatGPT Desktop وCodex — Plugin محلي

إذا كانت نسختك تدعم Marketplace المحلي (مثل Work أو Codex داخل تطبيق ChatGPT Desktop)، تتوفر حزمة Marketplace جاهزة في هذا المستودع دون بناء إضافي (لبناء ملفات ZIP أو تعديل المصدر، استخدم القسم 2)، وثبّت Codex CLI وسجّل الدخول إن كنت ستستخدم الأمر التالي.

من جذر المستودع:

```bash
codex plugin marketplace add .
codex plugin marketplace list
```

مسار Marketplace المحلي المولّد أيضًا: `./dist/openai-marketplace`.

أعد تشغيل تطبيق ChatGPT Desktop، وافتح Plugins Directory، واختر مصدر Mr. Marketer OS المحلي، ثم افتح الإضافة واضغط Install (+) إن ظهرت لك. ابدأ محادثة جديدة واختر الإضافة أو اذكرها بـ @، واطلب مهارة محددة بالاسم.

بديل عند توفر Plugin Creator: استخدم `@plugin-creator` في ChatGPT Work/Desktop، أو `$plugin-creator` في Codex، واطلب ربط مجلد `dist/openai-marketplace/plugins/mr-marketer` بمتجر محلي للتثبيت والاختبار. يلزم أن تكون الملفات متاحة للبيئة التي تعمل فيها.

[توثيق OpenAI: حزم Plugins والمتاجر المحلية](https://developers.openai.com/plugins/build/plugins) · [الاختبار](https://developers.openai.com/plugins/deploy/connect-chatgpt)

### 5. ChatGPT Web — رفع Plugin أو Skill عندما يكون متاحًا

**Plugin ZIP:** لمسؤولي المساحات المخولين بالرفع، افتح [Admin console](https://admin.openai.com) > Plugins > Add > Upload plugin، وارفع `dist/mr-marketer-openai.zip`. راجع الحزمة والتصاريح، ثم ثبّتها من المساحة عند إتاحتها.

**Skills مستقلة:** في الحسابات المؤهلة (Business، Enterprise، Healthcare، Edu وفق توفر الميزة وإعدادات المساحة): Plugins > Skills > Create > Upload from your computer. ارفع `dist/skill-zips/mr-marketer-run.zip` أولًا، أو المهارات منفردة. انتظر فحص المنصة وفعّل المهارة حسب الواجهة المتاحة.

**Plugin Creator:** إذا كانت الإضافة متاحة على حسابك، افتح [Plugins Directory](https://chatgpt.com/plugins)، ثبّت Plugin Creator، ثم ابدأ محادثة بها وأرفق حزمة `dist/mr-marketer-openai.zip` واطلب استيراد مهاراتها وإنشاء Plugin. راجع النتيجة وتأكد من بقاء كل ملفات references قبل تثبيتها؛ لا تفترض أن إنشاء الإضافة أو استيراد ZIP متاح تلقائيًا على كل حساب.

**ChatGPT Plus / Free أو حساب لا تظهر فيه خيارات الرفع:** استخدم Project بدل الادعاء بوجود زر تثبيت غير متاح:
1. New project > سمّه Mr. Marketer OS.
2. أضف `dist/mr-marketer-reference.md` إلى ملفات المشروع.
3. في Project settings / Instructions الصق التعليمات التالية:

```text
أنت تعمل وفق Mr. Marketer OS. قبل أي مهمة اقرأ ملف mr-marketer-reference.md،
وطبّق أقسام Core (خصوصًا constitution وconflicts)، ثم اقرأ Mode المطابق.
اعتبر /mr-marketer:<mode> اسمًا نصيًا لاختيار وضع، وليس أمرًا مسجلًا في التطبيق.
استخدم run للتنسيق، ولا تنتج محتوى قبل اكتمال المعطيات. إذا تعذر الوصول
للمرجع، صرّح بذلك. كل المخرجات مسودات حتى الاعتماد، ولا نشر أو إنفاق دون إذن.
```

4. افتح محادثة داخل المشروع واكتب `/mr-marketer:run` ثم طلبك.

هذه طريقة محادثة مرجعية، وليست تثبيت Plugin أصليًا. GitHub العام لا يعني ظهور الإضافة في متجر ChatGPT العام. لا تعتمد على إنشاء Custom GPT جديد في الحسابات الشخصية.

[Plugins في ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt) · [Skills في ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) · [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

### 6. Codex CLI، Cursor وVS Code / GitHub Copilot — تثبيت Agent Skills

نفّذ القسم 2 أولًا. انسخ **مجلدات المهارات كاملة** من `dist/portable-skills/` (لا تنسخ SKILL.md وحده) إلى مجلد المهارات في مشروعك المستهدف:

| الوكيل | مسار المشروع |
|---|---|
| Codex CLI | `.agents/skills/` |
| Cursor | `.cursor/skills/` |
| VS Code / Copilot | `.github/skills/` |

مثال Codex داخل مجلد المستودع بعد البناء (استبدل المسار في الأمرين الآخرين حسب الوكيل):

```bash
mkdir -p .agents/skills
cp -R dist/portable-skills/. .agents/skills/
```

Windows PowerShell:

```powershell
New-Item -ItemType Directory -Force .agents/skills
Copy-Item dist/portable-skills/* .agents/skills/ -Recurse
```

إن كان مشروعك في مجلد آخر، انسخ المجلدات إليه بدل المستودع الحالي. راجع أي ملفات موجودة قبل الكتابة فوقها. أعد فتح جلسة الوكيل واطلب «استخدم mr-marketer-run». في Codex يمكنك اختيار المهارة من قائمة المهارات أو ذكرها باسمها (مثل `$mr-marketer-run` عندما يدعم العميل ذلك). في Cursor وCopilot استخدم قائمة المهارات إن ظهرت أو اذكرها في الطلب.

[Codex: مواقع Skills](https://developers.openai.com/api/reference/cli) · [Cursor Skills](https://cursor.com/changelog/2-4) · [VS Code Agent Skills](https://code.visualstudio.com/docs/agent-customization/agent-skills)

### 7. Gemini CLI

بعد تجهيز النسخ المحمولة:

```bash
gemini skills install ./dist/portable-skills/mr-marketer-run
gemini skills list
gemini
```

داخل الجلسة نفّذ `/skills list` للتأكد من اكتشافها، ثم اطلب «استخدم mr-marketer-run». لتثبيت كل وضع منفردًا، كرر أمر install مع مجلده. التثبيت الافتراضي للمستخدم؛ أضف `--scope workspace` إن أردت الاقتصار على مشروعك. لا تتجاوز طلب مراجعة/موافقة الأمان.

[Gemini CLI Agent Skills](https://geminicli.com/docs/cli/skills/)

### 8. وكلاء آخرون / Gemini Web / نماذج المحادثة

إذا كان الوكيل يدعم معيار [Agent Skills](https://agentskills.io/)، استخدم المجلدات الكاملة من `dist/portable-skills/` حسب موقع المهارات الذي يوثقه الوكيل. إذا لم يدعم Skills، أرفق `dist/mr-marketer-reference.md` في مشروع أو محادثة وأعطه تعليمات القسم 5. لا توجد صيغة Slash عالمية أو ضمان لاستيراد Plugin على كل وكيل.

### 9. اختبار سريع بعد التثبيت

- تأكد أن المنصة اكتشفت المهارة أو الإضافة.
- اطلب: «استخدم المنسق وحدد أسماء المهارات الـ12، ولا تكتب محتوى».
- اطلب كابشن دون تحديد منصة وهدف؛ يجب أن يطلب الناقص بدل كتابة الكابشن.
- اطلب تحليل 1000 ظهور و20 نقرة وإنفاق 10 دولارات؛ CTR = 2% وCPC = 0.50 دولار.
- تأكد أن كل وضع يقرأ النواة الصحيحة، ولا يخلط العلامات أو يدّعي النشر/الإنفاق.
- راجع `tests/acceptance.md` للمزيد. النتائج المتوقعة ليست نتائج اختبارات حية.

**ملاحظة:** لا يوجد ترخيص استخدام محدد حتى الآن؛ علنية المستودع لا تعني منح ترخيص مفتوح المصدر. لا توجد خدمة تسويق خارجية أو نشر أو إنفاق تلقائي ضمن الحزمة.

## الأوامر
- `/mr-marketer:strategy` — الاستراتيجي التسويقي
- `/mr-marketer:critical` — الناقد والمحلل
- `/mr-marketer:brainstorm` — العصف الذهني
- `/mr-marketer:copywriter` — مهندس الخطاب والمحتوى
- `/mr-marketer:creative` — المدير الإبداعي
- `/mr-marketer:brand` — استراتيجي العلامة التجارية
- `/mr-marketer:media-buyer` — متخصص الإعلانات الممولة
- `/mr-marketer:analytics` — محلل البيانات التسويقية
- `/mr-marketer:growth` — مهندس النمو
- `/mr-marketer:business` — المستشار التجاري
- `/mr-marketer:seo` — متخصص SEO وGEO
- `/mr-marketer:run` — المنسق المركزي

مثال: `/mr-marketer:run راجع خطة دورة تدريبية ولا تنتج نصوصًا بعد` أو `/mr-marketer:analytics حلل هذه النتائج وفق الهدف المحدد`.

## تنظيم الملفات
- core/constitution.md: قواعد التشغيل والسلطة وعزل العلامات.
- core/knowledge.md: أطر ومراجع وخبرات مسترجعة.
- core/conflicts.md: حسم التعارضات.
- core/metrics.md: قاموس القياس.
- core/sources.md: سجل المصدر والتغطية والحدود.
- skills/*/SKILL.md: اختصاص ومدخلات ومنهج ومخرجات وQA.
- tests/acceptance.md: حالات اختبار سلوكية مقترحة؛ ليست نتائج تشغيل فعلي.

## صيانة المعرفة
لكل تحديث: أضف مصدرًا وتاريخًا ودرجة ثقة، افصل قاعدة عامة عن قرار محلي، راجع التعارضات، اعرض التغيير على المستخدم ثم حدّث الإصدار. لا تدّع حذف/اعتماد/حفظ دائم دون إجراء متحقق. لا تغير قواعد المستخدم تلقائيًا.

مرجع الهيكل: https://code.claude.com/docs/en/plugins و https://code.claude.com/docs/en/skills (3 ديسمبر 2026).

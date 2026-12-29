# مشكاة وسراج — نسخ وجليل حرّان

> ⚠️ **تحذير تجريبي — Experimental warning (2026-12-29):** هذه الخطوط تجريبية إجرائية، حكم خبراء متخصصون أنها **غير صالحة الآن لأي استعمال إنتاجي** (لا متن ولا واجهة ولا عنوان ولا نص قرآني)، ودرجات العينات المفحوصة 0.5–3/10. لا تستعملها إلا للتجريب والتطوير حتى تجتاز بوابات قراءة عمياء ≥95% و7.5/10 عند كل متخصص (و8.5/10 قبل أي وصف قرآني). المتن على Noto Naskh والمشكول على Amiri/Scheherazade.
> These are experimental procedural fonts, judged **not fit for production use** yet (not body, UI, headings, or Qur'anic text). Use only for experimentation/development until they pass blind-reading ≥95% and 7.5/10 from every specialist (8.5/10 before any Qur'anic description).


<!-- downloads:start -->
## ⬇️ التحميل | Download

- [⬇️ `mishkat-naskh-jalil-fonts-v0.1.0.zip`](https://github.com/owlsfiles-ai/mishkat-naskh-jalil-fonts/releases/download/v0.1.0/mishkat-naskh-jalil-fonts-v0.1.0.zip)
- [صفحة الإصدارات | Releases](https://github.com/owlsfiles-ai/mishkat-naskh-jalil-fonts/releases)
<!-- downloads:end -->

اثنا عشر خطًا عربيًا حرًّا برخصة SIL OFL 1.1، في خطّين بصريين مختلفين
ظاهرًا، وست فئات توازي وظائف مجموعات خطوط المصاحف المعروفة (نسخ عادي،
نسخ سميك، نسخ منقط للتتبع، نسخ مفرّغ، جليل للعرض الكبير، جليل منقط)
**دون نسخ أي خط ملكي أو اسمه أو رسومه**، وبأسماء بديلة مستقلة لا تنتحل
أحدًا.

![عينة الخطوط الاثني عشر](specimen/specimen.png)

## الخطّان والفئات

| الفئة | مشكاة (من Amiri الحر) | سراج (من Scheherazade New الحر) |
|---|---|---|
| نسخ عادي | `MishkatNaskh-Regular` | `SirajNaskh-Regular` |
| نسخ سميك | `MishkatNaskh-Bold` | `SirajNaskh-Bold` |
| نسخ منقط (تتبع) | `MishkatNaskh-Dotted` | `SirajNaskh-Dotted` |
| نسخ مفرّغ (مجوف) | `MishkatNaskh-Outline` | `SirajNaskh-Outline` |
| جليل (عرض كبير) | `MishkatJalil-Regular` | `SirajJalil-Regular` |
| جليل منقط | `MishkatJalil-Dotted` | `SirajJalil-Dotted` |

كل خط بصيغتي `ttf` و`woff2` في مجلد `fonts/`، وعينة ويب قابلة للتحرير
في `specimen/index.html`.

- **مشكاة**: تباين كلاسيكي حاد وصواعد أطول؛ للنصوص المشكولة والعناوين.
- **سراج**: جسم أكبر وتشكيل أوضح عند الأحجام المتوسطة؛ للقراءة والتعليم.
- **المنقط**: نقاط مأخوذة على حدود الحرف نفسه لتتبعها بالقلم في تعليم
  الكتابة، لا خط وسطي (centerline).
- **المفرّغ**: إطار مجوف محسوب بهندسة الإزاحة (الشكل ناقص تآكله)؛
  للتلوين واللوحات والعرض الكبير.
- **الجليل**: إعادة تناسب قوية (صواعد أطول ×1.34/×1.28، أحواض أعمق،
  تضييق وميل خفيف) للافتات والعناوين الكبيرة.

![المنقط والمفرغ](specimen/dotted-outline.png)
![الجليل](specimen/jalil.png)

## ما أُنجز

- اشتقاق حر موثق المصدر: أصول OFL من google/fonts ببصمات SHA-256
  مثبتة في `src/fontcore.py`، وإعادة تناسب غير خطية مع تحويل مراسي
  GPOS/GDEF بالدالة نفسها وتفكيك الرسوم المركبة قبل التحويل، فبقي
  اتصال الحروف ومواضع التشكيل سليمين.
- المنقط والمفرّغ والجليل المنقط مقلّصة التغطية عمدًا (عربية وقرآنية
  ولاتينية أساسية، ميزات اتصال وتشكيل دون مجموعات الرباطات) حتى تبقى
  الملفات خفيفة وحروف التتبع منفصلة؛ العادي والسميك والجليل بكامل
  تغطية أصلَيهما تقريبًا.
- تشكيل كامل وعلامات قرآنية (U+06D6–U+06ED) ورباطات ﷲ ﷺ ﷽ في العادي
  والسميك والجليل، وأشكال موضعية كاملة (init/medi/fina).

## الاستعمال على الويب

```css
@font-face { font-family: "Mishkat Naskh";
  src: url("fonts/MishkatNaskh-Regular.woff2") format("woff2"); }
@font-face { font-family: "Mishkat Naskh"; font-weight: 700;
  src: url("fonts/MishkatNaskh-Bold.woff2") format("woff2"); }
body { font-family: "Mishkat Naskh", serif; line-height: 2.0; }
```

## البناء والتحقق

```sh
pip install -r requirements.txt
python3 src/build_font.py   # ينزّل الأصول الحرة ويتحقق من بصماتها
python3 src/verify.py       # التغطية والأسماء والاتصال وسلامة التحويلات
python3 src/specimen.py     # العينات (يحتاج Pillow مع libraqm)
```

## الحدود بصدق — اقرأها قبل الاستعمال

- **ليست خطوط مجمع الملك فهد لطباعة المصحف الشريف، ولا منسوخة منها
  رسمًا أو ملفًا، ولا تابعة للمجمع ولا معتمدة منه**؛ الأسماء (مشكاة/
  سراج) بديلة مستقلة، والموازاة وظيفية فقط (عادي/سميك/منقط/مفرغ/جليل).
- **لا ادعاء ضبط مصحفي**: لا رسم عثماني محقق ولا علامات ضبط مصحف
  مضمونة؛ النص المشكول الذي تكتبه مسؤوليتك، وبعض العلامات النادرة قد
  لا تتطابق مع اصطلاحات المصاحف. لا تستعملها لطباعة مصحف أو تعليم
  الضبط دون مراجعة مختص واعتماد الجهة المختصة. خطوط الروايات العشرين
  كبدائل عرض في المستودع الشقيق
  [mishkat-riwayat-fonts](https://github.com/owlsfiles-ai/mishkat-riwayat-fonts).
- إصدار أول 0.1.0 بُني بوكيل ذكاء اصطناعي (owlsfiles-ai) بمراجعة بشرية؛
  يحتاج مراجعة خطاط ممارس قبل اعتماده في لوحات رسمية.
- الجليل إعادة تناسب لنسخ سميك، لا خط جليل كلاسيكي مرسوم بقلم خطاط:
  لا تراكيب حرة ولا زخارف ملء فراغ، ويصلح للعرض الكبير لا للنص.
- المنقط نقاط على **حدود** الحرف لا على مساره الوسطي، والتشكيل فيه
  منقط أيضًا؛ والمفرّغ يبقي الحروف والعلامات الأرقّ من حد التفريغ
  مصمتة (87 رسمًا في مشكاة و65 في سراج، غالبها تشكيل).
- التلميح (hinting) محذوف بعد تغيير الرسوم، فالأحجام الصغيرة جدًا أقل
  حدة؛ ارتفاع سطر منصوح `line-height: 2.0` للنسخ و`2.2` للجليل.
- ملفات TTF للعادي/السميك/الجليل كبيرة نسبيًا (نحو 1.6MB) لتفكيك
  الرسوم المركبة وحفظ الرباطات؛ للويب استعمل woff2 (نحو 200KB).

## الترخيص

SIL Open Font License 1.1 — انظر [OFL.txt](OFL.txt). حقوق الأصول
لأصحاب Amiri وScheherazade New (وأسماؤهما المحفوظة محترمة: لا تظهر في
أسماء هذه الخطوط)، والتعديلات لحمزة (owlsfiles-ai). يجوز الاستعمال
التجاري والتضمين والتعديل وإعادة التوزيع بشروط OFL، ولا يجوز بيع الخط
وحده.

هذه الخطوط مشتقة من أصول OFL، فتبقى OFL بشرط مصدرها؛ قاعدة GPL-3.0-or-later مع استثناء تضمين الخطوط تخص الخطوط الأصلية المرسومة من الصفر لا المشتقة.

---

**English summary:** Twelve free Arabic fonts under SIL OFL 1.1 in two
visibly different lines — *Mishkat* (derived from Amiri) and *Siraj*
(derived from Scheherazade New) — each as regular naskh, bold naskh,
dotted tracing naskh, hollow outline naskh, large jalil display and
dotted jalil, in TTF and woff2 with specimens. Original alternative
names; not King Fahd Complex fonts, not copied from, affiliated with
or approved by it, and no claim of mushaf ضبط is made. See the limits
above.

## الأرقام واللاتينية / Digits & Latin

- اللاتينية الأساسية (U+0020–U+007E) كاملة في كل خط، فالنص المختلط لا يتأثر.
- الأرقام الغربية 0123456789 والشرقية ٠١٢٣٤٥٦٧٨٩ والفارسية ۰۱۲۳۴۵۶۷۸۹ موجودة كلها.
- التبديل بينها بميزات OpenType: `ss20` شرقي، `ss21` فارسي، `ss22` غربي.
  مثال CSS: `font-feature-settings: "ss20" 1;`

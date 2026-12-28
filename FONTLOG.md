# FONTLOG — مشكاة وسراج النسخ والجليل

## 0.1.0 — 2026-12-28

- إصدار أول: 12 خطًا (مشكاة وسراج × عادي/سميك/منقط/مفرغ/جليل/جليل منقط)
  بصيغتي TTF وwoff2 مع عينات صور وويب.
- الأصول الحرة: Amiri وScheherazade New (OFL) من google/fonts ببصمات
  SHA-256 مثبتة في `src/fontcore.py`؛ لا رسم أو ملف من أي خط ملكي.
- التحويلات: إعادة تناسب غير خطية، تنقيط على حدود الحرف، تفريغ بهندسة
  الإزاحة (shapely)، وتقليص تغطية المنقط والمفرغ.
- الحدود موثقة في README: بدائل عرض ونص حرة، لا ادعاء ضبط مصحفي.

- 2026-12-28: Latin protection verified (Basic Latin complete); digit switching ss20 (Eastern), ss21 (Persian), ss22 (Western) added to every font; missing Persian digits aliased to Eastern glyphs where absent. See src/add_digit_switch.py.

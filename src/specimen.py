#!/usr/bin/env python3
"""Render specimen images + index.html (needs Pillow with libraqm)."""
import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
FONTS = os.path.join(ROOT, "fonts")
SPEC = os.path.join(ROOT, "specimen")
os.makedirs(SPEC, exist_ok=True)
PAPER, INK, GOLD, BG, FG = (250, 247, 238), (22, 42, 40), (160, 120, 30), (10, 42, 40), (245, 239, 220)
SAMPLE = "بِسْمِ اللَّهِ الرَّحْمَٰنِ الرَّحِيمِ"

# ps name, arabic label, sample size
LINES = [
    ("MishkatNaskh-Regular", "مشكاة النسخ — عادي", 92),
    ("MishkatNaskh-Bold", "مشكاة النسخ — سميك", 92),
    ("MishkatNaskh-Dotted", "مشكاة النسخ — منقط للتتبع", 104),
    ("MishkatNaskh-Outline", "مشكاة النسخ — مفرّغ", 104),
    ("MishkatJalil-Regular", "مشكاة الجليل — عرض كبير", 104),
    ("MishkatJalil-Dotted", "مشكاة الجليل — منقط", 104),
    ("SirajNaskh-Regular", "سراج النسخ — عادي", 72),
    ("SirajNaskh-Bold", "سراج النسخ — سميك", 72),
    ("SirajNaskh-Dotted", "سراج النسخ — منقط للتتبع", 82),
    ("SirajNaskh-Outline", "سراج النسخ — مفرّغ", 82),
    ("SirajJalil-Regular", "سراج الجليل — عرض كبير", 82),
    ("SirajJalil-Dotted", "سراج الجليل — منقط", 82),
]


def font(ps, size):
    return ImageFont.truetype(os.path.join(FONTS, ps + ".ttf"), size)


def label_font(size):
    return font("MishkatNaskh-Regular", size)


# --- main sheet: all twelve ---
img = Image.new("RGB", (1800, 150 + len(LINES) * 300), PAPER)
d = ImageDraw.Draw(img)
d.text((900, 80), "مشكاة وسراج — نسخ وجليل حرّان", font=label_font(72),
       fill=INK, anchor="mm", direction="rtl", language="ar")
y = 210
for ps, label, size in LINES:
    d.text((1720, y), label, font=label_font(40), fill=GOLD, anchor="rm",
           direction="rtl", language="ar")
    d.text((900, y + 105), SAMPLE, font=font(ps, size), fill=INK,
           anchor="mm", direction="rtl", language="ar")
    y += 300
img.save(os.path.join(SPEC, "specimen.png"))

# --- dotted / outline close-up ---
img = Image.new("RGB", (1800, 1480), PAPER)
d = ImageDraw.Draw(img)
rows = [("MishkatNaskh-Dotted", "منقط مشكاة", 170),
        ("MishkatNaskh-Outline", "مفرّغ مشكاة", 170),
        ("SirajNaskh-Dotted", "منقط سراج", 140),
        ("SirajNaskh-Outline", "مفرّغ سراج", 140)]
y = 170
for ps, label, size in rows:
    d.text((900, y), "ٱقْرَأْ بِٱسْمِ رَبِّكَ", font=font(ps, size), fill=INK,
           anchor="mm", direction="rtl", language="ar")
    d.text((900, y + 185), label, font=label_font(42), fill=GOLD,
           anchor="mm", direction="rtl", language="ar")
    y += 360
img.save(os.path.join(SPEC, "dotted-outline.png"))

# --- jalil banner ---
img = Image.new("RGB", (1800, 1000), BG)
d = ImageDraw.Draw(img)
d.text((900, 300), SAMPLE, font=font("MishkatJalil-Regular", 150), fill=FG,
       anchor="mm", direction="rtl", language="ar")
d.text((900, 640), SAMPLE, font=font("SirajJalil-Regular", 118), fill=FG,
       anchor="mm", direction="rtl", language="ar")
d.text((900, 880), "الجليل الحر — مشكاة فوق، سراج تحت", font=label_font(46),
       fill=GOLD, anchor="mm", direction="rtl", language="ar")
img.save(os.path.join(SPEC, "jalil.png"))

# --- web specimen ---
faces = "\n".join(
    f'@font-face{{font-family:"{ps}";src:url("../fonts/{ps}.woff2") format("woff2");}}'
    for ps, _, _ in LINES)
sections = "\n".join(
    f'<section><h2>{label}</h2><p class="s" style="font-family:\'{ps}\'" '
    f'contenteditable="true">{SAMPLE}</p></section>'
    for ps, label, _ in LINES)
html = f"""<!DOCTYPE html>
<html lang="ar" dir="rtl"><head><meta charset="utf-8">
<title>مشكاة وسراج — عينة خطوط النسخ والجليل الحرة</title>
<style>{faces}
body{{background:#faf7ee;color:#162a28;font-family:sans-serif;margin:2rem}}
.s{{font-size:3.2rem;line-height:2.1}}
h2{{color:#a0781e;font-size:1.1rem}}
.note{{background:#fff3cd;border:1px solid #a0781e;padding:1rem}}
</style></head><body>
<h1>مشكاة وسراج — نسخ وجليل حرّان (OFL)</h1>
<p class="note">بدائل عرض ونص حرة بأسماء مستقلة؛ ليست خطوط مجمع الملك فهد
ولا منسوخة منه ولا معتمدة منه، ولا ادعاء ضبط مصحفي فيها. انقر أي سطر
لتحريره وتجربة الخط.</p>
{sections}
</body></html>"""
open(os.path.join(SPEC, "index.html"), "w", encoding="utf-8").write(html)
print("ok")

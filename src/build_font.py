#!/usr/bin/env python3
"""Build Mishkat + Siraj Naskh/Jalil free alternatives (12 fonts).

Two visibly different design lines, each in six categories that
parallel the *functions* of well-known mushaf-adjacent font sets
(regular naskh, bold naskh, dotted/tracing naskh, hollow/outline
naskh, large jalil display, dotted jalil) -- without copying any
proprietary font, name or drawing:

  Mishkat (مشكاة) -- Amiri (OFL) re-proportioned, classical contrast.
  Siraj   (سراج)  -- Scheherazade New (OFL) re-proportioned, larger
                     body and clearer vocalisation.

These are display/text alternatives only.  They are NOT King Fahd
Complex fonts, are not affiliated with or approved by it, and make
no claim of mushaf ضبط (see README limits).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fontcore import (COPYRIGHTS, Warp, dotted, expand_and_warp, finish,
                      load, outline, subset_font)

REPO = "https://github.com/owlsfiles-ai/mishkat-naskh-jalil-fonts"
DISCLAIMER = ("Free OFL display/text alternative built by an AI agent "
              "(owlsfiles-ai) with human review. Not a King Fahd Complex "
              "font, not copied from it, not affiliated with or approved "
              "by it, and no claim of mushaf dabt/ضبط is made; do not use "
              "for printing a mushaf without specialist review. ")

# subset features for dotted/outline: joining + marks, no ligature sets
# (separate letters are preferable for tracing; keeps files lean)
TRACE_FEATURES = ["init", "medi", "fina", "isol", "ccmp", "locl",
                  "mark", "mkmk", "kern", "dist", "abvm", "blwm"]

LINES = [
    # key, family, family_ar, regular src, bold src, copyright key,
    # naskh warp, jalil warp
    ("Mishkat", "Mishkat Naskh", "مشكاة النسخ",
     "Amiri-Regular.ttf", "Amiri-Bold.ttf", "amiri",
     Warp(asc=1.06, desc=1.08, cond=0.99, lean=0.010, body=1.02),
     Warp(asc=1.34, desc=1.24, cond=0.94, lean=0.045, body=1.06)),
    ("Siraj", "Siraj Naskh", "سراج النسخ",
     "ScheherazadeNew-Regular.ttf", "ScheherazadeNew-Bold.ttf", "scheherazade",
     Warp(asc=1.02, desc=1.05, cond=1.00, lean=0.006, body=1.00),
     Warp(asc=1.28, desc=1.20, cond=0.96, lean=0.038, body=1.04)),
]


def build(line, *, src, warp, family, family_ar, style, ps, weight,
          transform=None, desc=""):
    key, _, _, _, _, ckey, _, _ = line
    font = load(src)
    if transform in ("dotted", "jalil-dotted", "outline"):
        subset_font(font, TRACE_FEATURES)
    expand_and_warp(font, warp)
    if transform == "dotted":
        stats = dotted(font, spacing=80, radius=15)
        print("  dotted:", stats)
    elif transform == "jalil-dotted":
        stats = dotted(font, spacing=88, radius=17)
        print("  jalil-dotted:", stats)
    elif transform == "outline":
        stats = outline(font, depth=30)
        print("  outline:", stats)
    copyright_ = (COPYRIGHTS[ckey] + " Copyright 2026 Hamza (owlsfiles-ai) "
                  f"for the {family} modifications.")
    finish(font, warp, family=family, family_ar=family_ar, style=style,
           ps=ps, weight=weight, copyright=copyright_,
           desc=DISCLAIMER + desc, repo_url=REPO)


def main():
    for line in LINES:
        key, family, family_ar, reg, bold, _, nwarp, jwarp = line
        jalil_ar = family_ar.replace("النسخ", "الجليل")
        jalil = family.replace("Naskh", "Jalil")
        build(line, src=reg, warp=nwarp, family=family, family_ar=family_ar,
              style="Regular", ps=f"{key}Naskh-Regular", weight=400,
              desc="Regular naskh for vocalised text and headings.")
        build(line, src=bold, warp=nwarp, family=family, family_ar=family_ar,
              style="Bold", ps=f"{key}Naskh-Bold", weight=700,
              desc="Bold naskh for headings and emphasis.")
        build(line, src=reg, warp=nwarp, family=family, family_ar=family_ar,
              style="Dotted", ps=f"{key}Naskh-Dotted", weight=400,
              transform="dotted",
              desc="Dotted (manqut) tracing naskh: dots sampled along "
                   "letter outlines for handwriting practice.")
        build(line, src=bold, warp=nwarp, family=family, family_ar=family_ar,
              style="Outline", ps=f"{key}Naskh-Outline", weight=400,
              transform="outline",
              desc="Hollow (mufarragh) outline naskh for large display, "
                   "colouring and tracing; very thin strokes and some "
                   "diacritics remain solid.")
        build(line, src=bold, warp=jwarp, family=jalil, family_ar=jalil_ar,
              style="Regular", ps=f"{key}Jalil-Regular", weight=700,
              desc="Jalil large-display style: tall ascenders, deep bowls; "
                   "for banners and titles, not body text and not "
                   "classical jalil calligraphy.")
        build(line, src=bold, warp=jwarp, family=jalil, family_ar=jalil_ar,
              style="Dotted", ps=f"{key}Jalil-Dotted", weight=400,
              transform="jalil-dotted",
              desc="Dotted jalil for tracing large display lettering.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Verify coverage, names, joining features and transform sanity."""
import os
import sys

from fontTools.ttLib import TTFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
REQUIRED = (list(range(0x0621, 0x064B)) + list(range(0x064B, 0x0660))
            + [0x0670, 0x0671, 0x0640] + list(range(0x06D6, 0x06EE))
            + list(range(0x0660, 0x066A)) + list(range(0x06F0, 0x06FA))
            + [0xFDFA, 0xFDF2, 0xFDFD])
NAMES = ["MishkatNaskh-Regular", "MishkatNaskh-Bold", "MishkatNaskh-Dotted",
         "MishkatNaskh-Outline", "MishkatJalil-Regular", "MishkatJalil-Dotted",
         "SirajNaskh-Regular", "SirajNaskh-Bold", "SirajNaskh-Dotted",
         "SirajNaskh-Outline", "SirajJalil-Regular", "SirajJalil-Dotted"]
BANNED = ("kfgqpc", "king fahd", "uthmanic", "scheherazade", "amiri")
ok = True
for ps in NAMES:
    for ext in ("ttf", "woff2"):
        path = os.path.join(ROOT, "fonts", f"{ps}.{ext}")
        f = TTFont(path)
        cmap = f.getBestCmap()
        missing = [c for c in REQUIRED if c not in cmap]
        feats = [r.FeatureTag for r in f["GSUB"].table.FeatureList.FeatureRecord]
        family = f["name"].getDebugName(1) or ""
        full = f["name"].getDebugName(4) or ""
        banned = [b for b in BANNED if b in (family + full + ps).lower()]
        # dotted fonts: ba glyph must be many small contours
        extra = ""
        if "Dotted" in ps:
            gl = f["glyf"][cmap[0x0628]]
            extra = f" ba_contours={gl.numberOfContours}"
            if gl.numberOfContours < 10:
                ok = False
        if "Outline" in ps:
            gl = f["glyf"][cmap[0x0639]]  # ayn: hollow => extra ring(s)
            extra = f" ayn_contours={gl.numberOfContours}"
            if gl.numberOfContours < 3:
                ok = False
        print(f"{ps}.{ext}: family={family!r} glyphs={f['maxp'].numGlyphs} "
              f"cmap={len(cmap)} missing={[hex(c) for c in missing]} "
              f"init/medi/fina={'init' in feats}/{'medi' in feats}/{'fina' in feats} "
              f"banned={banned}{extra} size={os.path.getsize(path)}")
        if missing or "init" not in feats or banned:
            ok = False
print("OK" if ok else "FAILED")
sys.exit(0 if ok else 1)

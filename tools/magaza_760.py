#!/usr/bin/env python3
"""Bir kerelik: Magaza ve Showroom kapak gorselinin 760 px surumunu uretir.

Mobil olcumde (1,75x ekran) image-set 640/1200 arasindan 1200'u (104 KB) seciyor;
2 Aralik olcumunde LCP 3,2 sn. Cati GES'te (#80) ayni duzeltme LCP'yi 1,4 sn'ye indirdi.
Kaynak: h/g084.jpg (yoksa optimized/h-g084-1200.webp). Mevcut dosyalar silinmez.
"""
import os
import sys
from pathlib import Path

from PIL import Image

KOK = Path(__file__).resolve().parent.parent
HEDEF = KOK / "optimized" / "h-g084-760.webp"
KAYNAK = KOK / "h" / "g084.jpg"
if not KAYNAK.exists():
    KAYNAK = KOK / "optimized" / "h-g084-1200.webp"

im = Image.open(KAYNAK).convert("RGB")
w, h = im.size
yeni = im.resize((760, round(h * 760 / w)), Image.LANCZOS)
yeni.save(HEDEF, "WEBP", quality=74, method=6)

kb = HEDEF.stat().st_size / 1024
ref = (KOK / "optimized" / "h-g084-1200.webp").stat().st_size / 1024
ozet = [
    "## Magaza ve Showroom 760 px kapak",
    "",
    f"- Kaynak: {KAYNAK.relative_to(KOK)} ({w}x{h})",
    f"- Uretilen: {HEDEF.relative_to(KOK)} ({yeni.size[0]}x{yeni.size[1]}, {kb:.0f} KB)",
    f"- Karsilastirma: 1200 px surum {ref:.0f} KB",
]
print("\n".join(ozet))
if os.environ.get("GITHUB_STEP_SUMMARY"):
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
        f.write("\n".join(ozet) + "\n")
if not (20 <= kb < ref):
    sys.exit("Beklenmeyen dosya boyutu; commit yapilmaz.")

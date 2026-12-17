# -*- coding: utf-8 -*-
"""Download first-choice Pexels photos, crop to slot ratios, save web assets.

Slot geometry (2x):
  collage-a 1200x1500 (4:5)   collage-b 1200x1200 (1:1)
  quote/story/why 1200x900 (4:3)
"""
import io, pathlib, urllib.request
from PIL import Image, ImageOps

Image.MAX_IMAGE_PIXELS = None
HDR = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                     "(KHTML, like Gecko) Chrome/131.0 Safari/537.36"}
OUT = pathlib.Path(r"C:\Users\zyh\Documents\deepseek-harness\default-workspace\clw-site\img\brands")

SLOTS = {"collage-a": (4, 5), "collage-b": (1, 1), "quote": (4, 3), "story": (4, 3), "why": (4, 3)}

# brand -> slot -> pexels id  (first choice, de-duplicated per page)
PLAN = {
    "sabre":     {"collage-a": 13537756, "collage-b": 940302, "quote": 17001777, "story": 940302, "why": 17001777},
    "studiom":   {"collage-a": 39692092, "collage-b": 38090638, "quote": 32027903, "story": 39692092, "why": 38090638},
    "moutet":    {"collage-a": 35686025, "collage-b": 37939224, "quote": 28382914, "story": 34595683, "why": 34298802},
    "opinel":    {"collage-a": 34716522, "collage-b": 20640102, "quote": 35114496, "story": 34716522, "why": 20640102},
    "filt":      {"collage-a": 7500306,  "collage-b": 18152321, "quote": 7055094,  "story": 35417852, "why": 3683210},
    "lagaline":  {"collage-a": 11889261, "collage-b": 32183445, "quote": 9005987,  "story": 37984764, "why": 37536653},
    "roger":     {"collage-a": 35353565, "collage-b": 6693560,  "quote": 31676097, "story": 35353565, "why": 6693560},
    "pillivuyt": {"collage-a": 6611480,  "collage-b": 291767,   "quote": 291767,   "story": None,     "why": 6611480},
    "cuivre":    {"collage-a": 35149435, "collage-b": 5038916,  "quote": 10397050, "story": 35149435, "why": 5038916},
}

FOCUS = {"collage-a": 0.45, "collage-b": 0.5, "quote": 0.45, "story": 0.45, "why": 0.45}


def fetch(pid, want_w):
    url = (f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg"
           f"?auto=compress&cs=tinysrgb&w={want_w}")
    req = urllib.request.Request(url, headers=HDR)
    return Image.open(io.BytesIO(urllib.request.urlopen(req, timeout=40).read())).convert("RGB")


def crop(im, ratio, focus):
    w, h = im.size
    if w / h > ratio:
        nw = int(h * ratio)
        x = int((w - nw) * focus)
        return im.crop((x, 0, x + nw, h))
    nh = int(w / ratio)
    y = int((h - nh) * focus)
    return im.crop((0, y, w, y + nh))


report = []
for brand, slots in PLAN.items():
    for slot, pid in slots.items():
        dest = OUT / f"{brand}-{slot}.jpg"
        if pid is None:
            report.append((brand, slot, "占位", 0))
            continue
        tw, th = SLOTS[slot]
        width = 1200
        height = int(width * th / tw)
        src = fetch(pid, 2200)
        src = crop(src, tw / th, FOCUS[slot])
        src = ImageOps.fit(src, (width, height), Image.LANCZOS)
        src.save(dest, "JPEG", quality=84, optimize=True, progressive=True)
        report.append((brand, slot, f"{width}x{height}", dest.stat().st_size // 1024))

for r in report:
    print(f"{r[0]:10} {r[1]:10} {r[2]:10} {r[3]}KB")
print("files:", len(report))

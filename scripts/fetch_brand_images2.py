# -*- coding: utf-8 -*-
"""Second pass: tableware-first imagery (drop food-dominant shots)."""
import io, pathlib, urllib.request
from PIL import Image, ImageOps

Image.MAX_IMAGE_PIXELS = None
HDR = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                     "(KHTML, like Gecko) Chrome/131.0 Safari/537.36"}
BR = pathlib.Path(r"C:\Users\zyh\Documents\deepseek-harness\default-workspace\clw-site\img\brands")

PLAN = {
    "sabre":     {"collage-a": 9388529,  "collage-b": 29517878, "quote": 17001777, "story": 9388529,  "why": 29517878},
    "studiom":   {"collage-a": 7674560,  "collage-b": 12494099, "quote": 5825574,  "story": 5566964,  "why": 40028431},
    "moutet":    {"collage-a": 30618181, "collage-b": 25524045, "quote": 34298802, "story": 34111880, "why": 30618181},
    "opinel":    {"collage-a": 34716522, "collage-b": 20640102, "quote": 35114496, "story": 34716522, "why": 20640102},
    "filt":      {"collage-a": 7500306,  "collage-b": 18152321, "quote": 7055094,  "story": 35417852, "why": 3683210},
    "lagaline":  {"collage-a": 32183445, "collage-b": 11889261, "quote": 37984764, "story": 32183445, "why": 11889261},
    "roger":     {"collage-a": 35353565, "collage-b": 6693560,  "quote": 31676097, "story": 35353565, "why": 6693560},
    "pillivuyt": {"collage-a": 18977895, "collage-b": 291767,   "quote": 6611480,  "story": 18977895, "why": 291767},
    "cuivre":    {"collage-a": 38009630, "collage-b": 10397050, "quote": 5038916,  "story": 35149435, "why": 38009630},
}

# brand-owned images that showed food -> replace with tableware-only
EXTRA = [
    ("studiom-hero.jpg", 7674560, 2400, 12 / 5),
    ("studiom-3.jpg",    40028431, 1200, 3 / 2),
]

SLOTS = {"collage-a": (4, 5), "collage-b": (1, 1), "quote": (4, 3), "story": (4, 3), "why": (4, 3)}


def fetch(pid, w):
    u = f"https://images.pexels.com/photos/{pid}/pexels-photo-{pid}.jpeg?auto=compress&cs=tinysrgb&w={w}"
    return Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u, headers=HDR), timeout=40).read())).convert("RGB")


def crop(im, ratio, focus=0.45):
    w, h = im.size
    if w / h > ratio:
        nw = int(h * ratio); x = int((w - nw) * 0.5)
        return im.crop((x, 0, x + nw, h))
    nh = int(w / ratio); y = int((h - nh) * focus)
    return im.crop((0, y, w, y + nh))


rows = []
for brand, slots in PLAN.items():
    for slot, pid in slots.items():
        tw, th = SLOTS[slot]
        im = fetch(pid, 2200)
        im = ImageOps.fit(crop(im, tw / th), (1200, int(1200 * th / tw)), Image.LANCZOS)
        dest = BR / f"{brand}-{slot}.jpg"
        im.save(dest, "JPEG", quality=84, optimize=True, progressive=True)
        rows.append((brand, slot, pid, dest.stat().st_size // 1024))

for name, pid, width, ratio in EXTRA:
    im = fetch(pid, 2600)
    im = ImageOps.fit(crop(im, ratio), (width, int(width / ratio)), Image.LANCZOS)
    dest = BR / name
    im.save(dest, "JPEG", quality=84, optimize=True, progressive=True)
    rows.append(("extra", name, pid, dest.stat().st_size // 1024))

for r in rows:
    print(f"{r[0]:10} {r[1]:14} {r[2]:9} {r[3]}KB")
print("total", len(rows))

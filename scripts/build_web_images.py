# -*- coding: utf-8 -*-
"""Generate web-ready derivatives from the selected originals (originals stay untouched)."""
import json, pathlib
from PIL import Image, ImageOps
Image.MAX_IMAGE_PIXELS = None

BASE = pathlib.Path(r"C:\Users\zyh\Documents\deepseek-harness\default-workspace")
SEL = json.loads((BASE / "deliverables" / "CLW选图清单.json").read_text(encoding="utf-8"))["brands"]
IMG = BASE / "clw-site" / "img"
BR = IMG / "brands"
BR.mkdir(parents=True, exist_ok=True)


def crop_to(im, ratio):
    w, h = im.size
    cur = w / h
    if cur > ratio:                      # too wide -> crop sides
        nw = int(h * ratio)
        x = (w - nw) // 2
        im = im.crop((x, 0, x + nw, h))
    else:                                # too tall -> crop top/bottom, keep upper 45%
        nh = int(w / ratio)
        y = int((h - nh) * 0.4)
        im = im.crop((0, y, w, y + nh))
    return im


def export(src, dest, width, ratio, quality=82):
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im).convert("RGB")
        im = crop_to(im, ratio)
        h = int(width / ratio)
        im = im.resize((width, h), Image.LANCZOS)
        im.save(dest, "JPEG", quality=quality, optimize=True, progressive=True)
        return im.size, dest.stat().st_size // 1024


report = []
for brand, rows in SEL.items():
    by_pos = {}
    for r in rows:
        by_pos.setdefault(r["position"], []).append(r)

    hero = (by_pos.get("首屏横幅") or by_pos.get("品牌故事") or rows)[0]
    cards = by_pos.get("产品卡片", [])
    rest = [r for r in rows if r is not hero and r not in cards]

    # card cover 3:2
    cover = (cards or [hero])[0]
    size, kb = export(cover["path"], BR / f"{brand}.jpg", 1400, 3 / 2)
    report.append((brand, "cover", cover["title"], size, kb))

    # detail hero 12:5
    size, kb = export(hero["path"], BR / f"{brand}-hero.jpg", 2400, 12 / 5)
    report.append((brand, "hero", hero["title"], size, kb))

    # gallery: three images, 3:2
    pool = [c for c in cards if c is not cover] + rest
    for i, r in enumerate(pool[:3], start=2):
        size, kb = export(r["path"], BR / f"{brand}-{i}.jpg", 1200, 3 / 2)
        report.append((brand, f"g{i}", r["title"], size, kb))

# homepage hero: a wide Sabre still
sabre_hero = [r for r in SEL["sabre"] if r["position"] == "首屏横幅"][0]
size, kb = export(sabre_hero["path"], IMG / "hero.jpg", 2200, 2 / 1)
report.append(("home", "hero", sabre_hero["title"], size, kb))

for row in report:
    print(f"{row[0]:10} {row[1]:6} {row[2][:24]:26} {row[3][0]}x{row[3][1]} {row[4]}KB")
print("files:", len(report))

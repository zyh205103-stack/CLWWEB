# -*- coding: utf-8 -*-
"""Scan the brand library and fill the 45 brand-page slots with the brand's OWN photos."""
import pathlib, re
from PIL import Image, ImageOps

Image.MAX_IMAGE_PIXELS = None
ROOT = pathlib.Path(r"Z:\Home\1HOME-品牌图片分类")
BR = pathlib.Path(r"C:\Users\zyh\Documents\deepseek-harness\default-workspace\clw-site\img\brands")

DIRS = {
    "sabre": ROOT / "1-法国｜sabre2021",
    "studiom": ROOT / "2-日本｜Studio M",
    "moutet": ROOT / "2-法国｜Moutet餐布2025",
    "opinel": ROOT / "2-法国｜opinel2023",
    "filt": ROOT / "2-法国｜Filt网兜2025",
    "lagaline": ROOT / "2-法国｜La Galine筷架2025",
    "roger": ROOT / "2-法国｜Roger Orfevre2025",
    "pillivuyt": ROOT / "非核心品牌" / "法国｜Pillivuyt2024",
    "cuivre": ROOT / "非核心品牌" / "法国｜铜锅baumalu2023",
}
BAD = re.compile(r"(详情|主图|切片|长图|海报|证书|质检|授权|发票|水印|缩略图|copy|未标题|参数|价签|促销|logo)", re.I)
SLOTS = [("collage-a", 4, 5), ("collage-b", 1, 1), ("quote", 4, 3), ("story", 4, 3), ("why", 4, 3)]


def crop(im, ratio, focus=0.45):
    w, h = im.size
    if w / h > ratio:
        nw = int(h * ratio); x = int((w - nw) * 0.5)
        return im.crop((x, 0, x + nw, h))
    nh = int(w / ratio); y = int((h - nh) * focus)
    return im.crop((0, y, w, y + nh))


report = {}
for brand, d in DIRS.items():
    cands = []
    for p in d.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in {".jpg", ".jpeg", ".png", ".webp"}:
            continue
        if BAD.search(p.name):
            continue
        try:
            if p.stat().st_size < 250_000:
                continue
            with Image.open(p) as im:
                w, h = im.size
        except Exception:
            continue
        if w < 1300:
            continue
        cands.append({"path": str(p), "w": w, "h": h, "area": w * h})

    portrait = sorted([c for c in cands if c["h"] > c["w"] * 1.15], key=lambda c: -c["area"])
    square = sorted([c for c in cands if 0.87 <= c["w"] / c["h"] <= 1.15], key=lambda c: -c["area"])
    land = sorted([c for c in cands if c["w"] > c["h"] * 1.15], key=lambda c: -c["area"])

    order, seen = [], set()
    for group in (portrait, square, land, sorted(cands, key=lambda c: -c["area"])):
        for c in group:
            if c["path"] not in seen:
                order.append(c); seen.add(c["path"])

    report[brand] = []
    for (slot, tw, th), rec in zip(SLOTS, order[:5]):
        with Image.open(rec["path"]) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            im = crop(im, tw / th)
            im = ImageOps.fit(im, (1200, int(1200 * th / tw)), Image.LANCZOS)
            dest = BR / f"{brand}-{slot}.jpg"
            im.save(dest, "JPEG", quality=84, optimize=True, progressive=True)
        report[brand].append((slot, pathlib.Path(rec["path"]).name, rec["w"], rec["h"]))

for brand, rows in report.items():
    print(f"\n{brand}")
    for slot, name, w, h in rows:
        print(f"  {slot:10} {name[:50]:52} {w}x{h}")

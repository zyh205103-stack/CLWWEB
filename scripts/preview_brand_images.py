# -*- coding: utf-8 -*-
"""Render a temporary preview of the brand pages with the proposed library photos."""
import json, pathlib, re
from PIL import Image, ImageOps

Image.MAX_IMAGE_PIXELS = None
BASE = pathlib.Path(r"C:\Users\zyh\Documents\deepseek-harness\default-workspace\clw-site")
BR = BASE / "img" / "brands"
plan = json.loads((BASE / "plan_files.json").read_text(encoding="utf-8"))

SLOTS = [("collage-a", 4, 5), ("collage-b", 1, 1), ("quote", 4, 3), ("story", 4, 3), ("why", 4, 3)]


def crop(im, ratio, focus=0.45):
    w, h = im.size
    if w / h > ratio:
        nw = int(h * ratio); x = int((w - nw) * 0.5)
        return im.crop((x, 0, x + nw, h))
    nh = int(w / ratio); y = int((h - nh) * focus)
    return im.crop((0, y, w, y + nh))


made = {}
for brand, picks in plan.items():
    made[brand] = []
    for (slot, tw, th), rec in zip(SLOTS, picks):
        with Image.open(rec["path"]) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")
            im = crop(im, tw / th)
            im = ImageOps.fit(im, (1200, int(1200 * th / tw)), Image.LANCZOS)
            dest = BR / f"{brand}-{slot}.jpg"
            im.save(dest, "JPEG", quality=84, optimize=True, progressive=True)
        made[brand].append(dest.name)
    print(brand, made[brand])

# patch the generated brand html (temporary)
for brand in plan:
    f = BASE / f"brand-{brand}.html"
    if not f.exists():
        continue
    s = f.read_text(encoding="utf-8")
    s = s.replace('<figure class="brand-collage-a media-blank"><span>场景图待定</span></figure>',
                  f'<figure class="brand-collage-a"><img src="./img/brands/{brand}-collage-a.jpg" alt="" loading="lazy" /></figure>')
    s = s.replace('<figure class="brand-collage-b media-blank"><span>细节图待定</span></figure>',
                  f'<figure class="brand-collage-b"><img src="./img/brands/{brand}-collage-b.jpg" alt="" loading="lazy" /></figure>')
    s = s.replace('<figure class="media-blank"><span>人物/场景图待定</span></figure>',
                  f'<figure><img src="./img/brands/{brand}-quote.jpg" alt="" loading="lazy" /></figure>')
    s = s.replace('<figure class="media-blank"><span>工坊/历史图待定</span></figure>',
                  f'<figure><img src="./img/brands/{brand}-story.jpg" alt="" loading="lazy" /></figure>')
    s = s.replace('<figure class="media-blank"><span>图片待定</span></figure>',
                  f'<figure><img src="./img/brands/{brand}-why.jpg" alt="" loading="lazy" /></figure>')
    f.write_text(s, encoding="utf-8")

print("preview html patched (temporary)")

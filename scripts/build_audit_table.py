# -*- coding: utf-8 -*-
"""Rebuild the product-image audit table using ONLY the brand's own library photos."""
import json, pathlib
from PIL import Image

Image.MAX_IMAGE_PIXELS = None
ROOT = pathlib.Path(r"Z:\Home\1HOME-品牌图片分类")
BASE = pathlib.Path(r"C:\Users\zyh\Documents\deepseek-harness\default-workspace")

BRANDS = {
    "sabre":     ("Bistrot 小酒馆系列 · 刀叉勺", ROOT / "1-法国｜sabre2021"),
    "studiom":   ("Early Bird 早鸟系列 · 食器",  ROOT / "2-日本｜Studio M"),
    "moutet":    ("茶巾 / 鸡尾酒垫 · 桌布",      ROOT / "2-法国｜Moutet餐布2025"),
    "opinel":    ("户外折叠 8 号刀 · 餐厨刀",    ROOT / "2-法国｜opinel2023"),
    "filt":      ("编织渔网包 · 棉线网兜",       ROOT / "2-法国｜Filt网兜2025"),
    "lagaline":  ("彩色蘑菇筷架 · 筷枕",         ROOT / "2-法国｜La Galine筷架2025"),
    "roger":     ("不锈钢面包篮 · 厨房用具",     ROOT / "2-法国｜Roger Orfevre2025"),
    "pillivuyt": ("百褶系列 · 白瓷食器",         ROOT / "非核心品牌" / "法国｜Pillivuyt2024"),
    "cuivre":    ("法国铜锅 · 铜制锅具",         ROOT / "非核心品牌" / "法国｜铜锅baumalu2023"),
}
PREFER = ("官方", "厂家", "official", "官图")
EXT = {".jpg", ".jpeg", ".png", ".webp"}
SLOTS = ["拼贴A 4:5", "拼贴B 1:1", "引言旁 4:3", "品牌故事 4:3", "为什么代理 4:3"]

plan, notes = {}, {}
for brand, (series, root) in BRANDS.items():
    official, own = [], []
    for f in root.rglob("*"):
        if not f.is_file() or f.suffix.lower() not in EXT:
            continue
        rel = str(f.relative_to(root))
        low = rel.lower()
        if any(k in rel for k in ("详情", "主图", "证书", "授权", "水印", "缩略")):
            continue
        if any(k in low for k in ("salade", "grill", "tarte", "pomme", "cafe", "dessert", "food",
                                  "recette", "gateau", "pain", "fromage", "fruit", "legume", "noel",
                                  "xmas", "plat", "cuisine", "soupe", "viande", "poisson")):
            continue
        try:
            if f.stat().st_size < 200_000:
                continue
            with Image.open(f) as im:
                w, h = im.size
        except Exception:
            continue
        if w < 1000:
            continue
        rec = {"path": str(f), "w": w, "h": h, "area": w * h}
        (official if any(k in rel for k in PREFER) else own).append(rec)

    pool = official or own
    if not pool:
        pool = own
    portrait = sorted([c for c in pool if c["h"] > c["w"] * 1.2], key=lambda c: -c["area"])
    other = sorted([c for c in pool if c["h"] <= c["w"] * 1.2], key=lambda c: -c["area"])
    order, seen = [], set()
    for group in (portrait, other, sorted(pool, key=lambda c: -c["area"])):
        for c in group:
            if c["path"] not in seen:
                order.append(c); seen.add(c["path"])

    picks = order[:5]
    plan[brand] = picks
    notes[brand] = "本地已有" if picks else "缺失"
    print(f"{brand:10} pool={len(pool):5} picks={len(picks)}  max={picks[0]['w']}x{picks[0]['h']}" if picks else f"{brand}: 无可用")

lines = ["# CLW 官网 · 产品图匹配核对表", "",
         "**规则**：所有产品展示位只用对应品牌的真实产品图；本地素材优先；不使用任何图库相似图。", "",
         "**本地素材根目录**：`Z:\\Home\\1HOME-品牌图片分类`", "",
         "| 品牌 | 系列 / 型号 | 页面模块 | 来源 | 候选张数 |", "|---|---|---|---|---|"]
for brand, (series, _) in BRANDS.items():
    lines.append(f"| {brand} | {series} | 品牌详情页 · 5 个配图位 | **{notes[brand]}** | {len(plan[brand])} |")
lines.append("")

for brand, picks in plan.items():
    series = BRANDS[brand][0]
    lines += [f"## {brand} · {series}", ""]
    if not picks:
        lines += ["**【缺失-需人工提供】**：本地素材未找到可用图。", ""]
        continue
    lines += ["| # | 版位 | 文件 | 尺寸 |", "|---|---|---|---|"]
    for i, p in enumerate(picks):
        lines.append(f"| {i+1} | {SLOTS[i]} | `{p['path']}` | {p['w']}×{p['h']} |")
    lines.append("")

lines += ["## 缺口", "",
          "- 9 个品牌的**礼盒 / 包装图**：本地素材中没有，礼盒位暂不启用。",
          "- **工坊 / 历史照片**：仅 Opinel、Moutet 有可用素材，其余 7 个品牌该位保留占位。",
          "- 若某个品牌需要「指定型号」的图（例如只想要 Bistrot 小酒馆、只想要 Early Bird），",
          "  请告知，我在对应系列文件夹内重新挑选。", "",
          "## 下一步", "",
          "1. 你核对上表，确认文件是否正确（尤其型号是否对得上）；",
          "2. 确认后我按 4:5 / 1:1 / 4:3 裁切并写入页面；",
          "3. 任何一行不满意，直接指出编号，我换同品牌的另一张。"]

out = BASE / "deliverables" / "CLW产品图匹配核对表.md"
out.write_text("\n".join(lines), encoding="utf-8")
(BASE / "clw-site" / "plan_files.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print("\nsaved:", out)

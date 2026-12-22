#!/usr/bin/env python3
"""叠框看列（汉书01线，叠框一律 W−x）：p1_cols_view.py <包根> <输出前缀> <册:页:列> …
每列裁条带（含框外各 40px），画 cell_shrink 字框（红=char，绿=夹注，列内序号标蓝），缩到高 900，8 列一张。"""
import json, sys
from PIL import Image, ImageDraw
root, pre, cols = sys.argv[1], sys.argv[2], sys.argv[3:]
tiles = []; cache = {}
for spec in cols:
    v, p, c = spec.split(":"); p, c = int(p), int(c)
    if (v, p) not in cache:
        cache[(v, p)] = (Image.open(f"data_full/{v}/{p}.png").convert("L").convert("RGB"),
                         json.load(open(f"{root}/{v}/cell_shrink/p{p:04d}.json"))["char_index"])
    im, ci = cache[(v, p)]; W, H = im.size; im = im.copy(); dr = ImageDraw.Draw(im)
    col = [x for x in ci["columns"] if x.get("col") == c]
    if not col: print("无列", spec); continue
    ch = col[0]["chars"]; xs0 = min(W - x["bbox_page"][2] for x in ch); xs1 = max(W - x["bbox_page"][0] for x in ch)
    ys0 = min(x["bbox_page"][1] for x in ch); ys1 = max(x["bbox_page"][3] for x in ch)
    for x in ch:
        b = x["bbox_page"]; jz = str(x["id"]).rstrip("0123456789")[-1:] in ("a", "b") or "jiazhu" in str(x.get("cell_type", ""))
        dr.rectangle([W - b[2], b[1], W - b[0], b[3]], outline=(0, 150, 0) if jz else (255, 0, 0), width=3)
        dr.text((W - b[2] + 3, b[1] + 3), str(x["id"]).split(":")[3], fill=(0, 0, 255))
    t = im.crop((max(0, int(xs0 - 40)), max(0, int(ys0 - 30)), min(W, int(xs1 + 40)), min(H, int(ys1 + 30))))
    t = t.resize((max(1, int(t.width * 900 / t.height)), 900)); ImageDraw.Draw(t).text((2, 2), spec, fill=(255, 0, 255)); tiles.append(t)
for i in range(0, len(tiles), 8):
    g = tiles[i:i + 8]; w = sum(t.width + 6 for t in g); sh = Image.new("RGB", (w, 900), "white"); x = 0
    for t in g: sh.paste(t, (x, 0)); x += t.width + 6
    sh.save(f"{pre}{i // 8:02d}.jpg", quality=70); print(f"{pre}{i // 8:02d}.jpg", sh.size)

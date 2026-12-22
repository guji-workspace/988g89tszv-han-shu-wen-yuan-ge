#!/usr/bin/env python3
"""列首被削对照图（汉书01线，12-22）。用法 p1_cend_view.py <册> <工作区products/册> <页:列,页:列…> <out.png> [旧 column_end 目录]
每个例子裁列顶 ~520px，红线＝旧包 trim_top 位置（列顶＋px），绿线＝新包（px 0 则贴列顶）。"""
import sys, json, yaml
from pathlib import Path
from PIL import Image, ImageDraw
v, prod, spec, out = sys.argv[1:5]
oldce = sys.argv[5] if len(sys.argv) > 5 else None
cfg = yaml.safe_load(open(Path.home() / f'.guji-data/main/988g89tszv/books/{v}.yaml'))
tiles = []
for s in spec.split(','):
    p, c = map(int, s.split(':'))
    im = Image.open(Path('.') / cfg['raw_dir'] / cfg.get('raw_pattern', '{page}.png').format(page=p)).convert('RGB'); W = im.width
    b = json.load(open(f'{prod}/border_detect/p{p:04d}.json'))['borders']
    xs = [W - x['x_at_top'] for x in b['verticals']]
    x1, x0 = xs[c - 1], xs[c]  # 列 c 在第 c-1 与第 c 条线之间（右上原点），W−x 后 x1 在右
    if x0 > x1: x0, x1 = x1, x0
    top = b['top']['y_at_right'] + b['top']['slope'] * 0 if False else b['top']['y_at_right']
    def ce(root):
        d = json.load(open(f'{root}/p{p:04d}.json'))['column_ends']['columns']
        k = [t for t in d if t['col'] == c][0]
        return k['trim_top']
    new = ce(f'{prod}/column_end'); old = ce(oldce) if oldce else None
    y0 = max(0, int(top) - 60); crop = im.crop((int(x0) - 30, y0, int(x1) + 30, y0 + 560))
    d = ImageDraw.Draw(crop)
    def px(t): return sum(e.get('px', 0) for e in t) if isinstance(t, list) else (t or {}).get('px', 0)
    d.line([(0, int(top) - y0 + px(old)), (crop.width, int(top) - y0 + px(old))], fill=(255, 0, 0), width=3)
    d.line([(0, int(top) - y0 + px(new)), (crop.width, int(top) - y0 + px(new))], fill=(0, 160, 0), width=3)
    d.text((4, 4), f'{v}:{p}:{c} 旧{px(old)} 新{px(new)}', fill=(0, 0, 255))
    tiles.append(crop)
w = sum(t.width for t in tiles); h = max(t.height for t in tiles)
m = Image.new('RGB', (w, h), 'white'); x = 0
for t in tiles: m.paste(t, (x, 0)); x += t.width
m.save(out); print(m.size)

#!/usr/bin/env python3
"""hs_colview.py <包根> <册:页:列> … → /home/user/ov01/colview.png  多册列并排叠框（W−x），格序号标在框旁"""
import json, sys
from PIL import Image, ImageDraw
root = sys.argv[1]; tiles = []
for sp in sys.argv[2:]:
    v, p, c = sp.split(':'); p = int(p); c = int(c)
    d = json.load(open(f'{root}/{v}/row_segment/p{p:04d}.json'))['cells']
    im = Image.open(f'data_full/{v}/{p}.png').convert('RGB'); W = im.size[0]
    cs = [x for x in d['columns'] if x['col'] == c][0]['cells']
    xs = [W - q[0] for x in cs for q in x['quad_page']]; ys = [q[1] for x in cs for q in x['quad_page']]
    x0, x1, y0, y1 = int(min(xs)) - 12, int(max(xs)) + 12, max(0, int(min(ys)) - 12), int(max(ys)) + 12
    t = im.crop((x0, y0, x1, y1)); dr = ImageDraw.Draw(t)
    for i, x in enumerate(cs):
        pts = [(W - q[0] - x0, q[1] - y0) for q in x['quad_page']]
        dr.polygon(pts, outline=(220, 0, 0) if i % 2 == 0 else (0, 120, 0), width=2)
        dr.text((pts[0][0] + 2, pts[0][1] + 2), str(i + 1), fill=(0, 0, 255))
    s = min(1.0, 800 / t.height); t = t.resize((max(1, int(t.width * s)), int(t.height * s)))
    tl = Image.new('RGB', (t.width, t.height + 14), 'white'); tl.paste(t, (0, 14)); ImageDraw.Draw(tl).text((2, 1), sp, fill=(0, 0, 0)); tiles.append(tl)
H = max(t.height for t in tiles); M = Image.new('RGB', (sum(t.width + 6 for t in tiles), H), 'white'); x = 0
for t in tiles: M.paste(t, (x, 0)); x += t.width + 6
M.save('/home/user/ov01/colview.png'); print(M.size)

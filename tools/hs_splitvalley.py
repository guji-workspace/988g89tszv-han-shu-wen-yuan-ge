#!/usr/bin/env python3
"""hs_splitvalley.py <包根> <册:页:列:格> …  并格（TALL）单元的拆点建议：在格内 25–75% 找墨量最低的行，给出柱内局部 y（seg pin --split N@y）"""
import json, sys
import numpy as np
from PIL import Image
root = sys.argv[1]
for sp in sys.argv[2:]:
    v, p, c, s = sp.split(':'); p = int(p); c = int(c); s = int(s)
    d = json.load(open(f'{root}/{v}/row_segment/p{p:04d}.json'))['cells']
    col = [x for x in d['columns'] if x['col'] == c][0]
    cell = [x for x in col['cells'] if x['slot'] == s and x['sub'] is None][0]
    q = cell['quad_page']; im = np.array(Image.open(f'data_full/{v}/{p}.png').convert('L')); W = im.shape[1]
    off = min(y for _, y in q) - cell['y0']
    x0, x1 = int(W - max(x for x, _ in q)), int(W - min(x for x, _ in q))
    y0, y1 = int(cell['y0'] + off), int(cell['y1'] + off)
    ink = (im[y0:y1, x0:x1] < 128).sum(1).astype(float)
    k = np.ones(9) / 9; sm = np.convolve(ink, k, 'same')
    n = len(sm); lo, hi = int(n * .25), int(n * .75)
    j = lo + int(np.argmin(sm[lo:hi]))
    print(f'{v}:{p}:{c}:{s} 格 y {cell["y0"]:.0f}-{cell["y1"]:.0f} 建议 --split {s}@{cell["y0"] + j:.0f}  (谷值 {sm[j]:.0f} / 中位 {np.median(sm):.0f})')

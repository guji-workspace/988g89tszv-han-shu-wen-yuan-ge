#!/usr/bin/env python3
"""hs_p2merge_scan.py <包根> <册…>  页2（可加 --page N）各列里「格内墨有深谷、谷两侧都有字」的疑似并格 → 册 页 列 格 高 谷y 谷两侧墨"""
import json, sys
import numpy as np
from PIL import Image
args = sys.argv[1:]; page = 2
if args and args[0] == '--page': page = int(args[1]); args = args[2:]
root = args[0]
for v in args[1:]:
    try: d = json.load(open(f'{root}/{v}/row_segment/p{page:04d}.json'))['cells']
    except Exception: continue
    im = np.array(Image.open(f'data_full/{v}/{page}.png').convert('L')); W = im.shape[1]
    for col in d['columns']:
        cs = [c for c in col['cells'] if c['sub'] is None and c['kind'] == 'char']
        if len(cs) < 4: continue
        hs = sorted(c['y1'] - c['y0'] for c in cs); med = hs[len(hs)//2]
        for c in cs:
            h = c['y1'] - c['y0']
            if h < 1.3 * med or h < 120: continue
            q = c['quad_page']; off = min(y for _, y in q) - c['y0']
            x0 = int(W - max(x for x, _ in q)); x1 = int(W - min(x for x, _ in q))
            ink = (im[int(c['y0'] + off):int(c['y1'] + off), x0:x1] < 128).sum(1).astype(float)
            sm = np.convolve(ink, np.ones(9) / 9, 'same'); n = len(sm)
            lo, hi = int(n * .25), int(n * .75); j = lo + int(np.argmin(sm[lo:hi]))
            up, dn = sm[:j].max(), sm[j:].max()
            if sm[j] < 0.2 * min(up, dn) and min(up, dn) > 60:
                print(f"{v}:{page}:{col['col']}:{c['slot']} 高{h:.0f}(中位{med:.0f}) 谷@{c['y0']+j:.0f} 谷{sm[j]:.0f} 上{up:.0f} 下{dn:.0f}")

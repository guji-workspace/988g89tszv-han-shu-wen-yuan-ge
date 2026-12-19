#!/usr/bin/env python3
"""汉书02线：页首首格/页末末格 框外有字墨（框截字头/字底）候选扫描。几何，不判字。
用法：edge_cell_scan.py <册> [--out x.tsv]  读 products/<册>/row_segment、data_full/<册>/<页>.png；叠框 W−x。
判据：每列首格（最上）/末格（最下，正文大字或夹注）框外紧邻 0.2×格高 的带里，与格同 x 范围，二值墨占比 ≥ THR 且该带内不被别的格框盖住。"""
import json, sys, glob, os
import numpy as np
from PIL import Image
v = sys.argv[1]; out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else f'/tmp/edge_{v}.tsv'
THR = float(os.environ.get('EDGE_THR', '0.12'))
base = '/home/user/988g89tszv-han-shu-wen-yuan-ge'
rows = []
def otsu(g):
    h = np.bincount(g.ravel(), minlength=256).astype(float); tot = g.size; sa = (np.arange(256) * h).sum(); wb = 0; sb = 0; best = (0, 128)
    for t in range(256):
        wb += h[t]
        if wb == 0: continue
        wf = tot - wb
        if wf == 0: break
        sb += t * h[t]; mb = sb / wb; mf = (sa - sb) / wf; vv = wb * wf * (mb - mf) ** 2
        if vv > best[0]: best = (vv, t)
    return best[1]
for f in sorted(glob.glob(f'{base}/products/{v}/row_segment/p*.json')):
    p = int(os.path.basename(f)[1:5])
    try: cols = json.load(open(f))['cells']['columns']
    except Exception: continue
    img = f'{base}/data_full/{v}/{p}.png'
    if not os.path.exists(img): continue
    g = np.asarray(Image.open(img).convert('L')); H, W = g.shape; ink = g <= otsu(g)
    for ci, c in enumerate(cols, 1):
        cs = [x for x in c['cells'] if x.get('kind') in ('char', 'jiazhu_a', 'jiazhu_b')]
        if len(cs) < 3: continue
        def box(x):
            q = x['quad_page']; xs = [W - a for a, b in q]; ys = [b for a, b in q]; return min(xs), min(ys), max(xs), max(ys)
        bx = [(box(x), x) for x in cs]
        top = min(bx, key=lambda t: t[0][1]); bot = max(bx, key=lambda t: t[0][3])
        for tag, (b, x) in (('first', top), ('last', bot)):
            x0, y0, x1, y1 = [int(round(t)) for t in b]; h = y1 - y0; w = x1 - x0
            if h < 20 or w < 20: continue
            d = int(0.25 * h)
            if tag == 'first': ya, yb = max(0, y0 - d), y0
            else: ya, yb = y1, min(H, y1 + d)
            if yb - ya < 6: continue
            band = ink[ya:yb, x0 + int(0.15 * w): x1 - int(0.15 * w)]
            if band.size:
                keep = band.mean(axis=1) < 0.6
                band = band[keep] if keep.any() else band[:0]
            r = band.mean() if band.size else 0
            # 连续性：框内紧贴边 4px 与框外紧贴边 6px 在同一 x 上都有墨（笔画穿过框边）
            xa, xb = x0 + int(0.1 * w), x1 - int(0.1 * w)
            if tag == 'first': inn = ink[y0:y0 + 4, xa:xb]; outn = ink[max(0, y0 - 6):y0, xa:xb]
            else: inn = ink[y1 - 4:y1, xa:xb]; outn = ink[y1:min(H, y1 + 6), xa:xb]
            if inn.size == 0 or outn.size == 0: continue
            cont = float((inn.any(axis=0) & outn.any(axis=0)).mean())
            if cont < 0.10: continue
            if band.size < 0.5 * (yb - ya) * max(1, (x1 - x0 - int(0.3 * w))): continue
            if r >= THR:
                rows.append((v, p, ci, tag, x.get('pos'), '%s%s' % (x.get('slot'), x.get('sub') or ''), round(float(r), 2)))
open(out, 'w').write('vol\tpage\tcol\twhich\tpos\tslot\tink\n' + '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n')
print(v, len(rows), 'candidates')

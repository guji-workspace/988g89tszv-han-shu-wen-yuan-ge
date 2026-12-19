#!/usr/bin/env python3
"""汉书02线 T4 杂墨成格扫描（几何，不判字）：版框线/污渍被当成字格。
用法：t4_scan.py <册> [--out x.tsv]   读 products/<册>/row_segment、data_full/<册>/<页>.png；叠框 W−x。
两类信号（都只对 kind=char 的正文格）：
 L 框线格：框内墨 ≥80% 集中在 ≤max(8, 12%格高) 行的一条带，且该带横向覆盖 ≥80% 格宽，且格是该列首/末格或落在页顶/页底 300px 内。
 S 孤立杂墨格：该格与前一个字格（或 blank 格）间隔 ≥1.5 个 period（正文已断，产物里 blank 不一定成格），或前面连着 ≥2 个 blank，且框内墨量 < SMALL×本列字格中位墨量（缺省 0.35）。
输出 vol,page,col,slot,pos,type,detail。"""
import json, sys, glob, os
import numpy as np
from PIL import Image
v = sys.argv[1]; out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else f'/tmp/t4_{v}.tsv'
SMALL = float(os.environ.get('T4_SMALL', '0.35'))
base = '/home/user/988g89tszv-han-shu-wen-yuan-ge'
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
rows = []
for f in sorted(glob.glob(f'{base}/products/{v}/row_segment/p*.json')):
    p = int(os.path.basename(f)[1:5])
    try: cols = json.load(open(f))['cells']['columns']
    except Exception: continue
    img = f'{base}/data_full/{v}/{p}.png'
    if not os.path.exists(img): continue
    g = np.asarray(Image.open(img).convert('L')); H, W = g.shape; ink = g <= otsu(g)
    for ci, c in enumerate(cols, 1):
        cells = [x for x in c['cells'] if x.get('sub') is None]
        info = []
        for x in cells:
            q = x['quad_page']; xs = [W - a for a, b in q]; ys = [b for a, b in q]
            x0, y0, x1, y1 = int(min(xs)), int(min(ys)), int(max(xs)), int(max(ys))
            x0 = max(0, x0); y0 = max(0, y0); x1 = min(W, x1); y1 = min(H, y1)
            area = ink[y0:y1, x0:x1] if (y1 > y0 and x1 > x0) else ink[:0, :0]
            info.append((x, (x0, y0, x1, y1), int(area.sum()), area))
        chars = [t for t in info if t[0]['kind'] == 'char']
        if not chars: continue
        med = float(np.median([t[2] for t in chars])) or 1.0
        for i, (x, (x0, y0, x1, y1), s, area) in enumerate(info):
            if x['kind'] != 'char' or area.size == 0 or s == 0: continue
            h, w = y1 - y0, x1 - x0
            # S：前 ≥2 个 blank
            prev = [t[0]['kind'] for t in info[max(0, i - 2):i]]
            per = c.get('period') or 111.0
            gap = (y0 - info[i - 1][1][3]) if i > 0 else 0
            brk = (len(prev) == 2 and all(k == 'blank' for k in prev)) or (i > 0 and gap >= 1.5 * per)
            if brk and s < SMALL * med:
                rows.append((v, p, ci, x['slot'], x.get('pos'), 'S', f'ink={s} med={int(med)}'))
                continue
            # L：框线格
            rp = area.sum(axis=1); band = max(8, int(0.12 * h))
            if h < band + 2: band = max(2, h)
            cs = np.convolve(rp, np.ones(band), 'valid'); j = int(cs.argmax())
            conc = cs[j] / s
            cov = float(area[j:j + band].any(axis=0).mean())
            edge = (i == 0 or i == len(info) - 1 or y0 < 300 or y1 > H - 300)
            if conc >= 0.8 and cov >= 0.8 and edge:
                rows.append((v, p, ci, x['slot'], x.get('pos'), 'L', f'conc={conc:.2f} cov={cov:.2f} h={h}'))
open(out, 'w').write('vol\tpage\tcol\tslot\tpos\ttype\tdetail\n' + '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n')
print(v, len(rows), 'candidates', sum(1 for r in rows if r[5] == 'S'), 'S', sum(1 for r in rows if r[5] == 'L'), 'L')

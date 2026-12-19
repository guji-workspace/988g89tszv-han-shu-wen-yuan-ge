#!/usr/bin/env python3
"""T3-R2 夹注一槽里只有一个字、居中跨过 a/b 中线（被切成 a/b 两个半格）的几何判据（汉书01线，2026-12-19，不判字）。
用法：jz_single_scan.py <册> [--pages 1,2] [--out X.tsv]   读 products/<册>/row_segment 与 data_full/<册>/<页>.png（叠框一律 W−x）
判据：同一槽 pos 有 jiazhu_a 与 jiazhu_b 两格（y 区间重叠≥60%）；合并框内墨按横向投影成簇（缝<4% 宽并起）；
只有 1 个主簇（≥85% 墨），簇宽 0.30–0.85 倍合并框宽，簇心离中线 ≤0.15 倍框宽，簇左右两侧各过中线 ≥0.08 倍框宽，簇高 ≥0.40 倍框高。
默认再筛：ridge≥0.30（分界线处墨连续）、hh≥0.90、cw≤0.85（cw≈0.95 是两个相邻小字被并成一簇，不是单字，汉书册01 实测 28 条里 26 条是这种误报）。
只出候选：两侧邻槽有正常 a/b 的才算（夹注段里的槽），须看叠框图再钉（`seg pin --whole`）。"""
import json, os, sys, glob, argparse
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
import jz_boundary_scan as S

def scan_page(ws, vol, page):
    d = json.load(open(f'{ws}/products/{vol}/row_segment/p{page:04d}.json'))['cells']
    im = Image.open(f'{ws}/data_full/{vol}/{page}.png'); W = im.size[0]
    ink = S.binar(im); hits = []
    for col in d['columns']:
        cs = col['cells']
        pos_a = {c['pos']: c for c in cs if c['kind'] == 'jiazhu_a'}
        pos_b = {c['pos']: c for c in cs if c['kind'] == 'jiazhu_b'}
        # a/b 按槽 slot 配对
        by = {}
        for c in cs:
            if c['kind'] in ('jiazhu_a', 'jiazhu_b'):
                by.setdefault(c['slot'], {})[c['kind']] = c
        for slot, p in by.items():
            if len(p) != 2: continue
            last = (slot + 1) not in by
            a, b = p['jiazhu_a'], p['jiazhu_b']
            ax0, ay0, ax1, ay1 = S.cell_box(a, W); bx0, by0, bx1, by1 = S.cell_box(b, W)
            ov = min(ay1, by1) - max(ay0, by0)
            if ov < 0.6 * min(ay1 - ay0, by1 - by0): continue
            x0, x1 = min(ax0, bx0), max(ax1, bx1); y0, y1 = min(ay0, by0), max(ay1, by1)
            sub = ink[int(y0):int(y1), int(x0):int(x1)]
            h, w = sub.shape
            if h < 20 or w < 40: continue
            m = int(w * 0.03); sub = sub[:, m:w - m]; w2 = sub.shape[1]
            colp = sub.sum(axis=0)
            if colp.sum() == 0: continue
            bd = int(round(max(ax0, bx0) - x0)) - m          # a/b 分界（b 盒右缘＝a 盒左缘）在 sub 里的 x
            if not (0.1 * w2 < bd < 0.9 * w2): continue
            cl = S.clusters(colp, max(2, int(w * 0.025)))
            cl = [c for c in cl if colp[c[0]:c[1] + 1].sum() >= 0.05 * colp.sum()]
            if len(cl) != 1: continue
            for c0, c1 in cl:
                if not (c0 <= bd - 0.04 * w and c1 >= bd + 0.04 * w): continue
                # 分界线上真有连着的墨：分界 ±2px 的列里，簇的有墨行占簇有墨行的比例
                rows_all = np.nonzero(sub[:, c0:c1 + 1].sum(axis=1) > 0)[0]
                if not len(rows_all): continue
                line = sub[:, max(0, bd - 2):bd + 3].sum(axis=1) > 0
                cross = line[rows_all].mean()
                ridge = float(colp[max(0, bd - 2):bd + 3].mean() / max(1.0, colp[c0:c1 + 1].mean()))
                hh = (rows_all.max() - rows_all.min() + 1) / h
                if hh >= 0.40 and (c1 - c0 + 1) >= 0.25 * w:
                    hits.append(dict(vol=vol, page=page, col=col['col'], slot=slot, cw=round((c1 - c0 + 1) / w, 2),
                                     off=round(((c0 + c1) / 2 - bd) / w, 2), hh=round(hh, 2), cross=round(float(cross), 2), ridge=round(ridge, 2),
                                     pos_a=a['pos'], pos_b=b['pos'], last=int(last)))
    return hits

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('vol'); ap.add_argument('--pages'); ap.add_argument('--ws', default=os.environ.get('GUJI_WORKSPACE', '.')); ap.add_argument('--out'); ap.add_argument('--ridge', type=float, default=0.30); ap.add_argument('--hh', type=float, default=0.90); ap.add_argument('--all', action='store_true'); ap.add_argument('--cwmax', type=float, default=0.85)
    a = ap.parse_args()
    pages = ([int(x) for x in a.pages.split(',')] if a.pages else
             sorted(int(os.path.basename(f)[1:5]) for f in glob.glob(f'{a.ws}/products/{a.vol}/row_segment/p*.json')))
    allh = []
    for p in pages:
        try: allh += scan_page(a.ws, a.vol, p)
        except FileNotFoundError: continue
    if not a.all: allh = [h for h in allh if h['ridge'] >= a.ridge and h['hh'] >= a.hh and h['cw'] <= a.cwmax]
    keys = ['vol', 'page', 'col', 'slot', 'pos_a', 'pos_b', 'cw', 'off', 'hh', 'cross', 'ridge', 'last']
    lines = ['\t'.join(keys)] + ['\t'.join(str(h[k]) for k in keys) for h in allh]
    if a.out:
        os.makedirs(os.path.dirname(a.out), exist_ok=True); open(a.out, 'w').write('\n'.join(lines) + '\n')
    print(f'{a.vol}: {len(allh)} hits / {len(pages)} pages')

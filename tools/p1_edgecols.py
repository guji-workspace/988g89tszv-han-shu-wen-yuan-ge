#!/usr/bin/env python3
"""边缘半列漏切扫描（汉书01线 12-22，仿三国志线判法）：用法 p1_edgecols.py <册> <包目录/册> → tsv 行
对每个正文页（border_detect line_index 有 ≥6 列）：最外竖线之外、页边之内的两条边带（右带宽=min x0、左带宽=W−max x1，u 坐标右原点，图 x=W−u）
去掉框线（长竖线）后数字形块（面积≥200、高 30–260、宽 25–220）；同时记首列/末列格数、其余列格数中位。
输出 册 页 侧(R首列侧/L末列侧) 边带宽 墨占比 字形块 该侧最外列格数 其余列中位格数。"""
import sys, json, glob, os, statistics
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
v, root = sys.argv[1:3]
BOOK = '/home/user/988g89tszv-han-shu-wen-yuan-ge'
def otsu(g):
    h = np.bincount(g.ravel(), minlength=256).astype(float); tot = h.sum(); sa = (np.arange(256) * h).sum(); sb = wb = 0; best = (0, 0)
    for t in range(256):
        wb += h[t]
        if wb == 0: continue
        wf = tot - wb
        if wf == 0: break
        sb += t * h[t]; mb = sb / wb; mf = (sa - sb) / wf; vv = wb * wf * (mb - mf) ** 2
        if vv > best[0]: best = (vv, t)
    return best[1]
def strip_stats(ink, xa, xb):
    s = ink[:, xa:xb].copy()
    if s.shape[1] < 20: return 0, 0.0, 0
    H = s.shape[0]; y0, y1 = int(H * 0.06), int(H * 0.94)
    colr = s[y0:y1].mean(axis=0)
    s[:, colr > 0.5] = False                       # 去框线（长竖线）
    s[:y0] = False; s[y1:] = False
    ratio = float(s.mean())
    lab, n = ndi.label(s, structure=np.ones((3, 3)))
    blocks = 0
    for i, sl in enumerate(ndi.find_objects(lab), 1):
        h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start
        if 30 <= h <= 260 and 25 <= w <= 220 and (lab[sl] == i).sum() >= 200: blocks += 1
    return xb - xa, ratio, blocks
for f in sorted(glob.glob(f'{root}/border_detect/p*.json')):
    p = int(os.path.basename(f)[1:5])
    try: li = json.load(open(f))['line_index']
    except Exception: continue
    lines = [l for l in li.get('lines', []) if l.get('kind') == 'body']
    if len(lines) < 6: continue
    try: rs = json.load(open(f'{root}/row_segment/p{p:04d}.json'))['cells']['columns']
    except Exception: continue
    cnt = {c['col']: len(c['cells']) for c in rs}
    img = f'{BOOK}/data_full/{v}/{p}.png'
    if not os.path.exists(img): continue
    g = np.asarray(Image.open(img).convert('L')); H, W = g.shape; ink = g <= otsu(g)
    umin = min(l['x0'] for l in lines); umax = max(l['x1'] for l in lines)
    first = min(l['col'] for l in lines); last = max(l['col'] for l in lines)
    others = [cnt.get(c, 0) for c in range(first, last + 1)]
    med = statistics.median(others)
    for side, (xa, xb), col in (('R', (int(W - umin), W), first), ('L', (0, int(W - umax)), last)):
        wd, ratio, blocks = strip_stats(ink, xa, xb)
        print(f'{v}\t{p}\t{side}\t{wd}\t{ratio:.4f}\t{blocks}\t{cnt.get(col, 0)}\t{med}', flush=True)

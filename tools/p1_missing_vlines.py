#!/usr/bin/env python3
"""找「图上有长竖线、border_detect 没探到」的页（整列并窗漏切的一类，如 23:6 漏 x=289）。
用法：p1_missing_vlines.py <册> <产物根(含 border_detect/)> <原图目录> [页...]
右上原点 x；只看页高 34%–66% 内连续≥80% 的暗竖线，排除粗框（宽>12px）与页缘 150px 内。
输出：页、探到的线数、缺的线 x（离任何探到的线 >25px）。汉书01线 12-22。"""
import json, glob, os, sys
from PIL import Image
import numpy as np
vol, root, imgdir = sys.argv[1:4]
only = {int(a) for a in sys.argv[4:]}
for f in sorted(glob.glob(f'{root}/border_detect/p*.json')):
    pg = int(f.split('/p')[-1][:4])
    if only and pg not in only: continue
    img = f'{imgdir}/{pg}.png'
    if not os.path.exists(img): continue
    vs = sorted(round(v['x_at_top']) for v in json.load(open(f))['borders']['verticals'])
    im = np.array(Image.open(img).convert('L')); H, W = im.shape
    y0, y1 = int(H*.34), int(H*.66); dark = im[y0:y1] < 100
    runs = np.zeros(W, int); cur = np.zeros(W, int)
    for row in dark:
        cur = np.where(row, cur+1, 0); runs = np.maximum(runs, cur)
    xs = [x for x in range(W) if runs[x] > .8*(y1-y0)]
    gr = []
    for x in xs:
        if gr and x-gr[-1][-1] <= 3: gr[-1].append(x)
        else: gr.append([x])
    lines = [W-(g[0]+g[-1])//2 for g in gr if g[-1]-g[0] < 12]
    miss = [l for l in lines if vs and min(abs(l-v) for v in vs) > 25 and 150 < l < W-150]
    if miss: print(vol, pg, len(vs), miss)

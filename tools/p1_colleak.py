#!/usr/bin/env python3
"""整列漏切扫描：book-text 的 NN.char.json／NN.cord.json 里，正文页(别的列有格)中 0 格的列，量该列框内原图墨占比，列出墨多的（汉书01线 12-22，27:43:8 整列 7 字无格的发现）。
用法：p1_colleak.py <册…> [--min-ink 0.05]；需在书仓目录跑（读 data_full/<册>/<页>.png）。"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image
D = Path('/home/user/book-text/Book/s/z/v/988g89tszv/default')
args = [a for a in sys.argv[1:] if not a.startswith('--')]
mi = float(sys.argv[sys.argv.index('--min-ink') + 1]) if '--min-ink' in sys.argv else 0.05
if '--min-ink' in sys.argv: args = [a for a in args if a != sys.argv[sys.argv.index('--min-ink') + 1]]
for v in args:
    if not (D / f'{int(v):02d}.cord.json').exists(): continue
    ch = json.load(open(D / f'{int(v):02d}.char.json')); co = json.load(open(D / f'{int(v):02d}.cord.json'))
    cp = {p['page']: p for p in co['pages']}
    for p in ch['pages']:
        cols = {c['col']: len(c['cells']) for c in p['columns']}
        if sum(cols.values()) < 60: continue          # 只看有正文的页
        zero = [k for k, n in cols.items() if n == 0]
        if not zero or p['page'] not in cp: continue
        boxes = {c['col']: c['box'] for c in cp[p['page']].get('columns', [])}
        im = None
        for k in zero:
            if k not in boxes: continue
            x, y, w, h = boxes[k]
            if im is None:
                f = Path(f'data_full/{int(v):02d}/{p["page"]}.png')
                if not f.exists(): break
                im = np.array(Image.open(f).convert('L'))
            sub = im[int(y + h * .06):int(y + h * .94), int(x + w * .15):int(x + w * .85)] < 110
            ink = float(sub.mean()) if sub.size else 0
            if ink >= mi: print(f'{int(v):02d}:{p["page"]}:{k} ink={ink:.3f} 页格数={sum(cols.values())}')

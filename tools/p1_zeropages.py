#!/usr/bin/env python3
"""汉书01线 12-22：各册包里「所有列 0 格」的页，分表格页(横线≥2)/普通页，墨量；用法 p1_zeropages.py <册> <包目录/册> → 打 tsv 行
（运行时 python，PYTHONPATH=/home/user/guji-manager）。"""
import sys, json, glob, os
from pathlib import Path
sys.path.insert(0, '/home/user/guji-manager')
from guji_manager import page_leak as PL
v, root = sys.argv[1:3]
ypath = Path.home() / f'.guji-data/main/988g89tszv/books/{v}.yaml'
get = PL.raw_image_fn('/home/user/988g89tszv-han-shu-wen-yuan-ge', ypath)
pt = PL.page_types(Path(root))
for f in sorted(glob.glob(f'{root}/row_segment/p*.json')):
    p = int(os.path.basename(f)[1:5])
    try: cols = json.load(open(f))['cells']['columns']
    except Exception: continue
    n = sum(len(c['cells']) for c in cols)
    if n: continue
    im = get(p)
    ink, hl = PL.page_ink(im) if im is not None else (None, None)
    print(f'{v}\t{p}\t{len(cols)}\t{pt.get(p, "")}\t{ink if ink is None else round(ink,3)}\t{hl}', flush=True)

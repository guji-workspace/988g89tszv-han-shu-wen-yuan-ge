#!/usr/bin/env python3
"""column_end 新旧对照（汉书01线，12-22）。用法 p1_cend_cmp.py <旧 column_end 目录> <新 column_end 目录> [--show N]
逐页逐列比 column_ends.columns 的内容，数不同的列；按 trim_top／trim_bottom 变化分类，列出前 N 条。"""
import json, glob, os, sys
old, new = sys.argv[1:3]
show = int(sys.argv[sys.argv.index('--show') + 1]) if '--show' in sys.argv else 15
n = diff = 0; rows = []
for f in sorted(glob.glob(old + '/p*.json')):
    g = os.path.join(new, os.path.basename(f))
    if not os.path.exists(g): continue
    p = int(os.path.basename(f)[1:5])
    A = {c['col']: c for c in json.load(open(f))['column_ends']['columns']}
    B = {c['col']: c for c in json.load(open(g))['column_ends']['columns']}
    for k in sorted(set(A) | set(B)):
        n += 1
        if A.get(k) != B.get(k):
            diff += 1
            a, b = A.get(k) or {}, B.get(k) or {}
            kinds = [t for t in ('trim_top', 'trim_bottom', 'frame_residue_top', 'frame_residue_bottom', 'triage') if a.get(t) != b.get(t)]
            rows.append((p, k, kinds, {t: (a.get(t), b.get(t)) for t in kinds}))
print(f'列 {n}，不同 {diff}')
from collections import Counter
print(Counter(tuple(r[2]) for r in rows))
for r in rows[:show]: print(f'{r[0]}:{r[1]}', r[2], json.dumps(r[3], ensure_ascii=False)[:300])

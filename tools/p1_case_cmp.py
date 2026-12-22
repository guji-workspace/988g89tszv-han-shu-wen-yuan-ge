#!/usr/bin/env python3
"""用例页前后对照（汉书01线，12-22）。用法 p1_case_cmp.py <旧产物根/册> <新产物根/册> <页,页…>
逐页打：竖线 x_at_top 旧→新、每列格数（row_segment.cells.columns，kind char/jiazhu）旧→新。"""
import sys, json
old, new, pages = sys.argv[1:4]
def vl(root, p):
    try: return [round(v['x_at_top']) for v in json.load(open(f'{root}/border_detect/p{p:04d}.json'))['borders']['verticals']]
    except Exception: return None
def cc(root, p):
    try: cols = json.load(open(f'{root}/row_segment/p{p:04d}.json'))['cells']['columns']
    except Exception: return None
    return [len([c for c in col.get('cells', []) if c.get('kind') in ('char', 'jiazhu_a', 'jiazhu_b')]) for col in cols]
for p in [int(x) for x in pages.split(',')]:
    a, b = cc(old, p), cc(new, p)
    print(f'p{p}\t竖线 {vl(old,p)} → {vl(new,p)}\n\t格数/列 {a} → {b}\t总 {sum(a) if a else None} → {sum(b) if b else None}')

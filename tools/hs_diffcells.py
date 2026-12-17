#!/usr/bin/env python3
"""python3 hs_diffcells.py <册> <基线包根> <待落包根> ：列出放行↔未放行翻转格与 cell_shrink 框位移格（id、字、channel）"""
import json, glob, sys
vol, base, new = sys.argv[1:4]
def decide(root):
    r = {}
    for fn in glob.glob(f'{root}/{vol}/char_decide/p*.json'):
        for c in json.load(open(fn))['char_decide']['columns']:
            for x in c.get('chars', []): r[x['id']] = x
    return r
def boxes(root):
    r = {}
    for fn in glob.glob(f'{root}/{vol}/cell_shrink/p*.json'):
        try: j = json.load(open(fn))['char_index']
        except Exception: continue
        for c in j['columns']:
            for x in c['chars']: r[x['id']] = x['bbox_col']
    return r
b, n = decide(base), decide(new)
for k in sorted(b):
    if k in n and b[k]['admit'] != n[k]['admit']:
        print('放行→待审' if b[k]['admit'] else '待审→放行', k, b[k]['char'], '→', n[k]['char'], b[k]['channel'], '→', n[k]['channel'])
    elif k in n and b[k]['admit'] and n[k]['admit'] and b[k]['char'] != n[k]['char']:
        print('放行字变', k, b[k]['char'], '→', n[k]['char'])
bb, nb = boxes(base), boxes(new)
sh = [k for k in bb if k in nb and max(abs(u-v) for u, v in zip(bb[k], nb[k])) > 4]
print('框位移', len(sh), sh[:20])
print('新增/消失格', len(set(nb)-set(bb)), len(set(bb)-set(nb)))

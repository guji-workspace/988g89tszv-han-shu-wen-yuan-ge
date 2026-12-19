#!/usr/bin/env python3
"""汉书02线：新旧包逐格字/放行差。用法 pack_diff_chars.py <旧包根> <新包根> <页,页…>"""
import json,sys
old,new=sys.argv[1],sys.argv[2]; pages=[int(x) for x in sys.argv[3].split(',')]
def load(root,p):
    try: d=json.load(open(f'{root}/char_decide/p{p:04d}.json'))['char_decide']
    except Exception: return {}
    return {ch['id']:(ch['char'],ch['admit']) for c in d['columns'] for ch in c['chars']}
for p in pages:
    a=load(old,p);b=load(new,p)
    for k in sorted(set(a)|set(b)):
        if a.get(k)!=b.get(k): print(p,k,a.get(k),b.get(k))

#!/usr/bin/env python3
"""python3 tools/hs_cddiff.py <册> <页,页..> <main包根> <新包根>  逐格 char_decide 差异（char/admit/channel）"""
import json,sys
v,pages,A,B=sys.argv[1:5]
def load(root,p):
    d=json.load(open(f'{root}/char_decide/p{int(p):04d}.json'))
    return {c['id']:c for col in d['char_decide']['columns'] for c in col['chars']}
for p in pages.split(','):
    a,b=load(A,p),load(B,p)
    for i in sorted(set(a)|set(b)):
        x,y=a.get(i),b.get(i)
        k=lambda c:(c.get('char'),c.get('admit'),c.get('channel'),(c.get('evidence') or {}).get('verdict')) if c else None
        if k(x)!=k(y): print(i,k(x),'->',k(y), (y or {}).get('pending_reason') or '')

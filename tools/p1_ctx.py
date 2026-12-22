#!/usr/bin/env python3
"""用法 p1_ctx.py <包根/册> <格号…>：打出该格所在列前后文字（char_decide 的放行字，待判格标【】）。"""
import json,sys
root=sys.argv[1]
for cid in sys.argv[2:]:
    v,p,c,_=cid.split(':',3)
    d=json.load(open(f'{root}/char_decide/p{int(p):04d}.json'))['char_decide']
    s=''
    for col in d['columns']:
        for ch in col['chars']:
            t=ch['char'] if ch.get('admit') else '？'
            s+=('【%s】'%t) if ch['id']==cid else t
        s+='｜'
    i=s.index('【'); print(cid, s[max(0,i-25):i+30])

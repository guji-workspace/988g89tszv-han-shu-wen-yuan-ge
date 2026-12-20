#!/usr/bin/env python3
"""汉书02线：C5 列扫描。用法 c5_cut_scan.py <册:页:列> …  （或 stdin 每行 册 页:列）
对列里正文大字格（kind=char）相邻边界，量边界±3px 的墨量/列宽；高墨量＝切线穿过字身。同时报格高/列中位格高的极值。"""
import sys, json, numpy as np
from PIL import Image
def scan(v,p,c):
    d=json.load(open(f'products/{v}/row_segment/p{p:04d}.json'))['cells']
    col=[x for x in d['columns'] if x['col']==c]
    if not col: return None
    cs=col[0]['cells']
    im=np.array(Image.open(f'data_full/{v}/{p}.png').convert('L'))<128; H,W=im.shape
    xs=[W-q[0] for x in cs for q in x['quad_page']]; xa,xb=int(min(xs))+int(0.08*(max(xs)-min(xs))),int(max(xs))-int(0.08*(max(xs)-min(xs)))
    out=[]; hs=[]
    ch=[x for x in cs if x['kind']=='char']
    for x in ch: hs.append(x['quad_page'][2][1]-x['quad_page'][0][1])
    med=float(np.median(hs)) if hs else 0
    for a,b in zip(ch,ch[1:]):
        y=int(a['quad_page'][2][1])
        if abs(y-int(b['quad_page'][0][1]))>3: continue
        ink=im[max(0,y-3):y+4,xa:xb].mean()
        if ink>=0.12: out.append((f"{a['slot']}|{b['slot']}",round(float(ink),2)))
    ratio=[(x['slot'],round(h/med,2)) for x,h in zip(ch,hs) if med and (h/med<0.55 or h/med>1.6)]
    merged=[]
    for x in ch:
        ya,yb=int(x['quad_page'][0][1]),int(x['quad_page'][2][1])
        prof=im[ya:yb,xa:xb].sum(1)>=2
        runs=[];s=None
        for i,o in enumerate(prof):
            if o and s is None: s=i
            if not o and s is not None: runs.append([s,i]); s=None
        if s is not None: runs.append([s,len(prof)])
        m=[]
        for r in runs:
            if m and r[0]-m[-1][1]<20: m[-1][1]=r[1]
            else: m.append(r)
        big=[r for r in m if r[1]-r[0]>=10]
        if len(big)>=2: merged.append((x['slot'],len(big)))
    return out,ratio,merged
if __name__=='__main__':
    args=sys.argv[1:]
    if not args:
        args=[l.split()[0].lstrip('0') and f"{l.split()[0]}:{l.split()[1]}" for l in sys.stdin if l.strip()]
    for sp in args:
        v,p,c=sp.split(':')
        if ':' in c: pass
        try: r=scan(v.zfill(2) if len(v)<3 else v[1:],int(p),int(c))
        except Exception as e: print(sp,'ERR',e); continue
        if r and (r[1] or r[2]): print(sp,'格高异常',r[1],'疑并格',r[2])

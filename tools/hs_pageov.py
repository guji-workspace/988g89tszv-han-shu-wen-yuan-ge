#!/usr/bin/env python3
"""整页叠框图：hs_pageov.py <册> <页> [out.png] ；读 products/<册>/row_segment，原图 /tmp/img<册>/<页>.png，叠框 x=W−x；待审格（/tmp/pend<册>.json）红框，其余蓝(正文)/绿(夹注)"""
import json,sys
from PIL import Image,ImageDraw
v,p=sys.argv[1],int(sys.argv[2]); out=sys.argv[3] if len(sys.argv)>3 else f'/home/user/ov01/{v}_{p}.png'
im=Image.open(f'/tmp/img{v}/{p}.png').convert('RGB'); W,H=im.size
d=json.load(open(f'/home/user/988g89tszv-han-shu-wen-yuan-ge/products/{v}/row_segment/p{p:04d}.json'))['cells']
pend=set()
try:
    for x in json.load(open(f'/tmp/pend{v}.json'))['cells']: pend.add(x['cell'])
except Exception: pass
dr=ImageDraw.Draw(im)
for ci,col in enumerate(d['columns'],1):
    for c in col['cells']:
        q=c['quad_page']; pts=[(W-x,y) for x,y in q]
        sub=c.get('sub') or ''
        cid=f"{p}:{ci}:{c['slot']}{sub}"
        red=cid in pend
        col_=(230,0,0) if red else ((0,150,70) if sub else (30,90,220))
        dr.polygon(pts,outline=col_,width=3 if red else 2)
sc=min(1.0,2000/H); im=im.resize((int(W*sc),int(H*sc))); im.save(out); print(out,im.size)

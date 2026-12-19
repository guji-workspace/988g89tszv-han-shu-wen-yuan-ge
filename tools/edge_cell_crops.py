#!/usr/bin/env python3
"""汉书02线：页首/末格候选叠框裁图。用法 edge_cell_crops.py <out.png> <册:页:列:first|last> …  读 products/<册>/row_segment，data_full 原图，叠框 W−x。"""
import sys, os, json
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import jz_boundary_scan as S
tiles=[]
for spec in sys.argv[2:]:
    v,p,c,w=spec.split(':'); p=int(p); c=int(c)
    d=json.load(open(f'products/{v}/row_segment/p{p:04d}.json'))['cells']
    im=Image.open(f'data_full/{v}/{p}.png').convert('RGB'); W,H=im.size
    dr=ImageDraw.Draw(im); col=d['columns'][c-1]
    boxes=[S.cell_box(x,W) for x in col['cells']]
    for x,b in zip(col['cells'],boxes):
        dr.rectangle(list(b),outline={'jiazhu_a':'orange','jiazhu_b':'blue'}.get(x['kind'],'red'),width=3)
    x0=min(b[0] for b in boxes)-15; x1=max(b[2] for b in boxes)+15
    if w=='first':
        y0=max(0,min(b[1] for b in boxes)-150); y1=y0+450
    else:
        y1=min(H,max(b[3] for b in boxes)+150); y0=y1-450
    t=im.crop((int(x0),int(y0),int(x1),int(y1))); tl=Image.new('RGB',(t.width,t.height+16),'white'); tl.paste(t,(0,16)); ImageDraw.Draw(tl).text((2,2),spec,fill=(0,0,0)); tiles.append(tl)
Hh=max(t.height for t in tiles); Wt=sum(t.width+6 for t in tiles)
m=Image.new('RGB',(Wt,Hh),'white'); x=0
for t in tiles: m.paste(t,(x,0)); x+=t.width+6
m.save(sys.argv[1]); print(m.size)

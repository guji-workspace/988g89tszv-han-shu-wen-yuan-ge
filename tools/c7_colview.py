#!/usr/bin/env python3
"""汉书02线：C7/C5 参校缺异看图。用法 c7_colview.py <out.png> <册:页:列> …
读 products/<册>/row_segment，data_full 原图，叠框 W−x；格框旁标 slot+sub，被 GM4 逐格分类标出的格标「机器首选>参校字」。"""
import sys, json, csv
from PIL import Image, ImageDraw, ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',22)
TSV='/home/user/ai-team/domain/GM/GM4/汉书参校缺异-九类分流-1220/逐格分类.tsv'
fl={}
for r in csv.DictReader(open(TSV),delimiter='\t'):
    fl[(r['册'],r['格'])]=(r['类'],r['机器首选'],r['参校字'])
tiles=[]
for sp in sys.argv[2:]:
    v,p,c=sp.split(':'); p=int(p); c=int(c); v=v.zfill(2)
    d=json.load(open(f'products/{v}/row_segment/p{p:04d}.json'))['cells']
    im=Image.open(f'data_full/{v}/{p}.png').convert('RGB'); W=im.size[0]
    cs=[x for x in d['columns'] if x['col']==c][0]['cells']
    xs=[W-q[0] for x in cs for q in x['quad_page']]; ys=[q[1] for x in cs for q in x['quad_page']]
    x0,x1=int(min(xs))-12,int(max(xs))+12; y0,y1=max(0,int(min(ys))-12),int(max(ys))+12
    t=im.crop((x0,y0,x1,y1)); dr=ImageDraw.Draw(t)
    for x in cs:
        pts=[(W-q[0]-x0,q[1]-y0) for q in x['quad_page']]
        key=f"{p}:{c}:{x['slot']}{x['sub'] or ''}"
        f=fl.get((v.zfill(3),key))
        dr.polygon(pts,outline=(220,0,0) if f else (0,150,0),width=3 if f else 1)
        lab=key.split(':')[2]+(f" {f[0]}{f[1]}>{f[2]}" if f else '')
        dr.text((pts[0][0]+2,pts[0][1]+1),lab,fill=(0,0,255),font=F)
    tl=Image.new('RGB',(t.width,t.height+24),'white'); tl.paste(t,(0,24)); ImageDraw.Draw(tl).text((2,1),sp,fill=(0,0,0),font=F); tiles.append(tl)
H=max(t.height for t in tiles); M=Image.new('RGB',(sum(t.width+6 for t in tiles),H),'white'); x=0
for t in tiles: M.paste(t,(x,0)); x+=t.width+6
M.save(sys.argv[1]); print(M.size)

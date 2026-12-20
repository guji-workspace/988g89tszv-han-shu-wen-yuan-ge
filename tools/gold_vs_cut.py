#!/usr/bin/env python3
"""汉书02线：cut-bench 金标 vs 现 main 包切线。用法 gold_vs_cut.py <out.png> <页:列> …（册 02）
蓝＝金标格，红＝现包 row_segment 格；叠框 W−x；右上角标格号。"""
import sys, json
from PIL import Image, ImageDraw, ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',16)
G='/home/user/open-guji-dataset/char-segmentation/cut-bench/hanshu'
tiles=[]
for sp in sys.argv[2:]:
    p,c=map(int,sp.split(':'))
    gl=[json.loads(l) for l in open(f'{G}/02-{p:04d}.jsonl')]; g=[x for x in gl if x['col']==c][0]
    d=json.load(open(f'products/02/row_segment/p{p:04d}.json'))['cells']
    cur=[x for x in d['columns'] if x['col']==c][0]['cells']
    im=Image.open(f'data_full/02/{p}.png').convert('RGB'); W=im.size[0]
    allq=[q for x in g['cells'] for q in x['quad']]+[q for x in cur for q in x['quad_page']]
    xs=[W-q[0] for q in allq]; ys=[q[1] for q in allq]
    x0,x1,y0,y1=int(min(xs))-10,int(max(xs))+10,int(min(ys))-10,int(max(ys))+10
    t=im.crop((x0,y0,x1,y1)); dr=ImageDraw.Draw(t)
    for x in cur:
        dr.polygon([(W-q[0]-x0,q[1]-y0) for q in x['quad_page']],outline=(220,0,0),width=2)
    for x in g['cells']:
        pts=[(W-q[0]-x0,q[1]-y0) for q in x['quad']]; dr.polygon(pts,outline=(0,0,255),width=2)
        dr.text((pts[0][0]-24,pts[0][1]+2),f"{x['slot']}{x['sub'] or ''}",fill=(0,0,255),font=F)
    print(sp,'金标',len(g['cells']),'格 现包',len(cur),'格')
    tl=Image.new('RGB',(t.width,t.height+20),'white'); tl.paste(t,(0,20)); ImageDraw.Draw(tl).text((2,1),f'02:{sp}',fill=(0,0,0),font=F); tiles.append(tl)
H=max(t.height for t in tiles); M=Image.new('RGB',(sum(t.width+6 for t in tiles),H),'white'); x=0
for t in tiles: M.paste(t,(x,0)); x+=t.width+6
M.save(sys.argv[1]); print(M.size)

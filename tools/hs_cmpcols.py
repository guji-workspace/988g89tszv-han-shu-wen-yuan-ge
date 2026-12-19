#!/usr/bin/env python3
"""hs_cmpcols.py <册> <旧包根> <新包根> <页:列> ... → /home/user/ov01/cmp_<册>.png 逐列左旧右新叠框对比（W−x，图取 /tmp/img<册>）"""
import json,sys
from PIL import Image,ImageDraw
v,old,new=sys.argv[1:4]; specs=sys.argv[4:]
def col(root,p,c):
    d=json.load(open(f'{root}/{v}/row_segment/p{p:04d}.json'))['cells']['columns'][c-1]
    return d['cells']
tiles=[]
for sp in specs:
    p,c=map(int,sp.split(':'))
    im=Image.open(f'/tmp/img{v}/{p}.png').convert('RGB');W=im.size[0]
    for root,colr in ((old,(200,0,0)),(new,(0,120,0))):
        cs=col(root,p,c)
        xs=[W-q[0] for x in cs for q in x['quad_page']];ys=[q[1] for x in cs for q in x['quad_page']]
        x0,x1,y0,y1=int(min(xs))-15,int(max(xs))+15,max(0,int(min(ys))-15),int(max(ys))+15
        t=im.crop((x0,y0,x1,y1)).copy();dr=ImageDraw.Draw(t)
        for x in cs:
            pts=[(W-q[0]-x0,q[1]-y0) for q in x['quad_page']];dr.polygon(pts,outline=colr,width=2)
        s=min(1.0,900/t.height);t=t.resize((int(t.width*s),int(t.height*s)))
        tl=Image.new('RGB',(t.width,t.height+16),'white');tl.paste(t,(0,16));ImageDraw.Draw(tl).text((2,2),f'{sp} {"旧" if root==old else "新"}',fill=(0,0,0))
        tiles.append(tl)
H=max(t.height for t in tiles);M=Image.new('RGB',(sum(t.width+8 for t in tiles),H),'white');x=0
for t in tiles:M.paste(t,(x,0));x+=t.width+8
M.save(f'/home/user/ov01/cmp_{v}.png');print(M.size)

#!/usr/bin/env python3
"""汉书02线：钉子定位用。pin_zoom.py <out.png> <册:页:列> <y0> <y1> ；y 为 seg pin 用的列内坐标（页 y−偏移），画现有格线(红)与每 25 的坐标尺(蓝)。"""
import sys, json
from PIL import Image, ImageDraw, ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc',15)
out,sp,Y0,Y1=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])
v,p,c=sp.split(':'); p=int(p); c=int(c); v=v.zfill(2)
d=json.load(open(f'products/{v}/row_segment/p{p:04d}.json'))['cells']
col=[x for x in d['columns'] if x['col']==c][0]; cs=col['cells']
im=Image.open(f'data_full/{v}/{p}.png').convert('RGB'); W=im.size[0]
off=cs[0]['quad_page'][0][1]-cs[0]['y0']
xs=[W-q[0] for x in cs for q in x['quad_page']]; x0,x1=int(min(xs))-10,int(max(xs))+10
t=im.crop((x0,int(Y0+off),x1,int(Y1+off))); dr=ImageDraw.Draw(t)
for y in range(Y0//25*25,Y1,25):
    if y<Y0: continue
    yy=y+off-(Y0+off); dr.line([(0,yy),(12 if y%50 else 30,yy)],fill=(0,0,255),width=1)
    if y%50==0: dr.text((32,yy-8),str(y),fill=(0,0,255),font=F)
for x in cs:
    for b,k in ((x['y0'],'a'),(x['y1'],'b')):
        if Y0<=b<=Y1: dr.line([(x0 and 60,b-Y0),(t.width,b-Y0)],fill=(255,0,0),width=1)
    if Y0<=x['y0']<=Y1: dr.text((t.width-60,x['y0']-Y0+1),f"#{x['slot']}{x['sub'] or ''}",fill=(255,0,0),font=F)
t.save(out); print(t.size,'off',off)

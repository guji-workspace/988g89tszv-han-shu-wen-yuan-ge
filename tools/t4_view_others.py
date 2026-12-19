#!/usr/bin/env python3
"""t4 候选逐个出叠框裁图：读 reports/T4/t4-others-candidates-1219.tsv，取 main 包，seg pin 出列叠框图，裁候选格上下各 1.2 个 period，拼图到 /tmp/t4v/mosaic_NN.png"""
import csv, json, subprocess, os, sys, shutil
from PIL import Image, ImageDraw
W='/home/user/988g89tszv-han-shu-wen-yuan-ge'; os.chdir(W)
rows=[r for r in csv.DictReader(open('reports/T4/t4-others-candidates-1219.tsv'),delimiter='\t')]
os.makedirs('/tmp/t4v',exist_ok=True); crops=[]
cur=None
for r in rows:
    v,p,c,s=r['vol'],int(r['page']),int(r['col']),r['slot']
    if v!=cur:
        if cur and cur not in "02 05 07 11 12 13 21 28 29".split(): shutil.rmtree(f'products/{cur}',ignore_errors=True)
        subprocess.run(['/root/bin/gj','guji','products','pack','fetch',v,'-w','.'],capture_output=True); cur=v
    out=f'/tmp/t4v/{v}_{p}_{c}'; os.makedirs(out,exist_ok=True)
    subprocess.run(['/root/bin/gj','guji','seg','pin',f'{v}:{p}:{c}','-w','.','--out',out],capture_output=True)
    try:
        im=Image.open(out+'/overlay.png').convert('RGB')
        col=json.load(open(f'products/{v}/row_segment/p{p:04d}.json'))['cells']['columns'][c-1]
        cell=[x for x in col['cells'] if str(x['slot'])==s and x.get('sub') is None][0]
        ys=[b for a,b in cell['quad_page']]; per=col.get('period') or 111
        # overlay 与列图的 y 同原点（列图含 border_top=0 偏移）→ 直接用页 y 近似；不准则退回整列缩略
        y0=max(0,int(min(ys)-1.2*per)); y1=min(im.height,int(max(ys)+1.2*per))
        cr=im.crop((0,y0,im.width,y1))
    except Exception as e:
        print('ERR',v,p,c,s,e); cr=Image.new('RGB',(100,100),'gray')
    d=ImageDraw.Draw(cr); d.text((2,2),f"{v}:{p}:{c}:{s} {r['type']}",fill=(255,0,0))
    crops.append(cr)
if cur and cur not in "02 05 07 11 12 13 21 28 29".split(): shutil.rmtree(f'products/{cur}',ignore_errors=True)
for k in range(0,len(crops),10):
    g=crops[k:k+10]; h=min(700,max(i.height for i in g)); g=[i.resize((max(1,int(i.width*min(1,h/i.height))),int(i.height*min(1,h/i.height)))) for i in g]
    m=Image.new('RGB',(sum(i.width for i in g)+10*len(g),max(i.height for i in g)),'white'); x=0
    for i in g: m.paste(i,(x,0)); x+=i.width+10
    m.save(f'/tmp/t4v/mosaic_{k//10:02d}.png'); print(m.size)

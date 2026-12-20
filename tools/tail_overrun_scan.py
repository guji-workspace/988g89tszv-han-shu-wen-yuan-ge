#!/usr/bin/env python3
"""汉书02线：列尾/列首格被截字扫描（几何，不判字）。用法 tail_overrun_scan.py <册…> [--out f.tsv]
对每列最末格（及最首格）：框外紧邻的墨（取格宽中 70% 范围，行覆盖<0.6 视为字墨，≥0.6 视为版框带停止），从框边向外连续有墨（允许 ≤5px 空隙），
延伸长度 e ≥ 0.18×格高 且 ≤ 0.8×格高 的报。输出 册 页 列 which slot 格高 e。"""
import json,sys,glob,os
import numpy as np
from PIL import Image
args=[a for a in sys.argv[1:] if not a.startswith('--')]
out=sys.argv[sys.argv.index('--out')+1] if '--out' in sys.argv else '/tmp/tail_over.tsv'
if '--out' in sys.argv: args.remove(out)
def otsu(g):
    h=np.bincount(g.ravel(),minlength=256).astype(float); tot=h.sum(); sa=(np.arange(256)*h).sum(); sb=wb=0; best=(0,0)
    for t in range(256):
        wb+=h[t]
        if wb==0: continue
        wf=tot-wb
        if wf==0: break
        sb+=t*h[t]; mb=sb/wb; mf=(sa-sb)/wf; vv=wb*wf*(mb-mf)**2
        if vv>best[0]: best=(vv,t)
    return best[1]
rows=[]
for v in args:
    v=v.zfill(2)
    for f in sorted(glob.glob(f'products/{v}/row_segment/p*.json')):
        p=int(os.path.basename(f)[1:5])
        if p<=6: continue
        try: cols=json.load(open(f))['cells']['columns']
        except Exception: continue
        img=f'data_full/{v}/{p}.png'
        if not os.path.exists(img): continue
        g=np.asarray(Image.open(img).convert('L')); H,W=g.shape; ink=g<=otsu(g)
        for c in cols:
            cs=[x for x in c['cells'] if x.get('kind') in ('char','jiazhu_a','jiazhu_b')]
            if len(cs)<8: continue
            def box(x):
                q=x['quad_page']; xs=[W-a for a,b in q]; ys=[b for a,b in q]; return min(xs),min(ys),max(xs),max(ys)
            bx=[(box(x),x) for x in cs]
            for tag,(b,x) in (('first',min(bx,key=lambda t:t[0][1])),('last',max(bx,key=lambda t:t[0][3]))):
                x0,y0,x1,y1=[int(round(t)) for t in b]; h=y1-y0; w=x1-x0
                if h<20 or w<20: continue
                xa,xb=x0+int(0.15*w),x1-int(0.15*w)
                e=0; gap=0; y=y1 if tag=='last' else y0-1; step=1 if tag=='last' else -1; lim=int(0.8*h)+6
                for k in range(lim):
                    yy=y+step*k
                    if yy<0 or yy>=H: break
                    r=ink[yy,xa:xb].mean()
                    if r>=0.6: break
                    if r>0.01: e=k+1; gap=0
                    else:
                        gap+=1
                        if gap>5: break
                if 0.18*h<=e<=0.8*h and e<lim-6:
                    rows.append((v,p,c['col'],tag,x['slot'],h,e))
open(out,'w').write('vol\tpage\tcol\twhich\tslot\th\te\n'+'\n'.join('\t'.join(map(str,r)) for r in rows)+'\n')
print(len(rows),'hits')

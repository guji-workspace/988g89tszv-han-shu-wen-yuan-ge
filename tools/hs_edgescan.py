#!/usr/bin/env python3
"""页首/页末边线取错扫描（汉书01线 2026-12-19）：border_detect 取的上/下边界离粗框带太远、且两者之间有成行字墨 → 候选。
用法：hs_edgescan.py <册…>   读 /tmp/pkmain/<册>/border_detect 与 data_full/<册>/<页>.png → /home/user/edge_out/<册>.tsv
列：册 页 边 检出y 粗带边y 间距 墨密度 建议hint；hint＝粗带内缘外 2px（top：带下沿+2；bottom：带上沿−2）"""
import sys, os, glob, json
import numpy as np
from PIL import Image
def runs(mask):
    out=[]; s=None
    for i,m in enumerate(mask):
        if m and s is None: s=i
        if not m and s is not None: out.append((s,i-1)); s=None
    if s is not None: out.append((s,len(mask)-1))
    return out
os.makedirs('/home/user/edge_out', exist_ok=True)
for v in sys.argv[1:]:
    rows=[]
    for f in sorted(glob.glob(f'/tmp/pkmain/{v}/border_detect/p*.json')):
        p=int(os.path.basename(f)[1:5])
        png=f'data_full/{v}/{p}.png'
        if not os.path.exists(png): continue
        b=json.load(open(f)).get('borders') or {}
        if not b.get('top') or not b.get('bottom'): continue
        im=np.array(Image.open(png).convert('L'))<128; h,w=im.shape
        prof=im[:,int(w*.1):int(w*.9)].mean(axis=1)
        # 上
        ty=b['top']['y_at_right']
        thick=[r for r in runs(prof[:int(ty)+10]>0.5) if r[1]-r[0]>=7]
        if thick:
            be=thick[0][1]; gap=ty-be
            if gap>40:
                a=be+8; e=int(ty)-6
                dens=float(prof[a:e].mean()) if e>a else 0
                if dens>=0.03: rows.append((v,p,'top',round(ty),be,round(gap),round(dens,3),be+2))
        by=b['bottom']['y_at_right']
        lo=max(0,int(by)-10)
        thickb=[(a+lo,e+lo) for a,e in runs(prof[lo:]>0.5) if e-a>=7]
        if thickb:
            bs=thickb[-1][0]; gap=bs-by
            # 粗带在检出线下方较远且两者间有墨
            if gap>40:
                a=int(by)+6; e=bs-6
                dens=float(prof[a:e].mean()) if e>a else 0
                if dens>=0.03: rows.append((v,p,'bottom',round(by),bs,round(gap),round(dens,3),bs-2))
    open(f'/home/user/edge_out/{v}.tsv','w').write('\n'.join('\t'.join(map(str,r)) for r in rows)+('\n' if rows else ''))
    print(v,len(rows),[(r[1],r[2][0]) for r in rows][:14])

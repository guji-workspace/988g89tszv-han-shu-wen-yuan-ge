#!/usr/bin/env python3
"""汉书02线：全册正文列「字被切两格／两字并一格」漏检扫描（C5 扫描法推广）。
用法 all_cut_scan.py <册…> [--out file.tsv]  读 products/<册>/row_segment 与 data_full 原图。
每列只看 kind=char 的大字格：①格高/列中位 <0.55 且相邻格有 >1.4 的（切开）②格内墨分成≥2 段(段高≥10 且 段间空≥20px)且格高 >1.3 中位（并格）。
跳过 p<=3 与格数<8 的列。输出 册 页 列 类型 详情。"""
import sys, json, glob, os
import numpy as np
from PIL import Image
def scan_col(im, W, cs):
    ch=[x for x in cs if x['kind']=='char']
    if len(ch)<8: return []
    hs=np.array([x['quad_page'][2][1]-x['quad_page'][0][1] for x in ch]); med=float(np.median(hs))
    if med<=0: return []
    xs=[W-q[0] for x in ch for q in x['quad_page']]; w=max(xs)-min(xs)
    xa,xb=int(min(xs)+0.08*w),int(max(xs)-0.08*w)
    out=[]
    for i,x in enumerate(ch):
        r=hs[i]/med
        nb=[hs[j]/med for j in (i-1,i+1) if 0<=j<len(ch)]
        if r<0.55 and any(v>1.4 for v in nb): out.append(('疑切开',x['slot'],round(r,2)))
        if r>1.3:
            ya,yb=int(x['quad_page'][0][1]),int(x['quad_page'][2][1])
            prof=im[ya:yb,xa:xb].sum(1)>=2
            runs=[];s=None
            for k,o in enumerate(prof):
                if o and s is None: s=k
                if not o and s is not None: runs.append([s,k]); s=None
            if s is not None: runs.append([s,len(prof)])
            m=[]
            for q in runs:
                if m and q[0]-m[-1][1]<20: m[-1][1]=q[1]
                else: m.append(q)
            big=[q for q in m if q[1]-q[0]>=10]
            # 末格(slot≥21)比中位高是列尾拉长，12-20 全 53 册看图 90+ 条全为假阳性；只在非列尾报
            if len(big)>=2 and x['slot']<21: out.append(('疑并格',x['slot'],round(r,2)))
    return out
def main():
    args=[a for a in sys.argv[1:] if not a.startswith('--')]
    outf=None
    if '--out' in sys.argv: outf=sys.argv[sys.argv.index('--out')+1]; args=[a for a in args if a!=outf]
    lines=[]
    for v in args:
        for f in sorted(glob.glob(f'products/{v}/row_segment/p*.json')):
            p=int(os.path.basename(f)[1:5])
            if p<=3: continue
            try: d=json.load(open(f))['cells']
            except Exception: continue
            ip=f'data_full/{v}/{p}.png'
            if not os.path.exists(ip): continue
            im=None
            for c in d['columns']:
                if not c.get('ok',True): continue
                if im is None:
                    img=Image.open(ip).convert('L'); W=img.size[0]; im=np.array(img)<128
                for t,s,r in scan_col(im,W,c['cells']):
                    lines.append(f"{v}\t{p}\t{c['col']}\t{t}\t{s}\t{r}")
        print(v,'done',len(lines),flush=True)
    if outf: open(outf,'w').write('\n'.join(lines)+'\n')
main()

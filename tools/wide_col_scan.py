#!/usr/bin/env python3
"""汉书02线：宽列扫描——某列 x 宽 > 1.6×本页中位列宽（两物理列并成一列，border_detect 漏竖线）。
用法 wide_col_scan.py <册…>；读 products/<册>/row_segment；输出 页\t列\t宽\t中位宽\t格数；汇总行打到 stdout"""
import json,glob,os,sys,statistics
for v in sys.argv[1:]:
    hits=[]
    for f in sorted(glob.glob(f'products/{v}/row_segment/p*.json')):
        try: d=json.load(open(f))['cells']
        except Exception: continue
        cols=d.get('columns') or []
        ws=[];info=[]
        for i,c in enumerate(cols,1):
            xs=[q[0] for cc in c['cells'] for q in cc['quad_page']]
            if not xs: continue
            ws.append(max(xs)-min(xs)); info.append((i,max(xs)-min(xs),len(c['cells'])))
        if len(ws)<4: continue
        m=statistics.median(ws)
        for i,w,n in info:
            if w>1.6*m: hits.append((int(os.path.basename(f)[1:5]),i,round(w),round(m),n))
    os.makedirs('/home/user/wide_out',exist_ok=True)
    with open(f'/home/user/wide_out/{v}.tsv','w') as o:
        for h in hits: o.write(f'{v}\t'+'\t'.join(map(str,h))+'\n')
    print(v,len(hits),sorted(set(h[0] for h in hits))[:30],flush=True)

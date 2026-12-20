#!/usr/bin/env python3
"""汉书02线：金标线 vs 现包线 逐线量压墨。用法 gold_vs_cut_lines.py <页:列> …（册 02）；差>4px 的线报两边压墨（±2px 行墨量/半格宽）。"""
import sys, json, numpy as np
from PIL import Image
G='/home/user/open-guji-dataset/char-segmentation/cut-bench/hanshu'
for sp in sys.argv[1:]:
    p,c=map(int,sp.split(':'))
    g=[json.loads(l) for l in open(f'{G}/02-{p:04d}.jsonl')]; g=[x for x in g if x['col']==c][0]
    d=json.load(open(f'products/02/row_segment/p{p:04d}.json'))['cells']
    cur=[x for x in d['columns'] if x['col']==c][0]['cells']
    im=np.array(Image.open(f'data_full/02/{p}.png').convert('L'))<128; H,W=im.shape
    def ink(q,y):
        xs=sorted(W-v[0] for v in q); xa,xb=int(xs[0])+4,int(xs[-1])-4
        if xb<=xa: return None
        return round(float(im[max(0,int(y)-2):int(y)+3,xa:xb].mean()),2)
    cm={(x['slot'],x['sub']):x for x in cur}
    print(f'== 02:{sp}')
    for x in g['cells']:
        k=(x['slot'],x['sub']); y=cm.get(k)
        if not y: print(k,'现包无此格'); continue
        for name,gi,ci in (('上沿',0,0),('下沿',2,2)):
            gy=x['quad'][gi][1]; cy=y['quad_page'][ci][1]
            if abs(gy-cy)>4: print(f"{x['slot']}{x['sub'] or ''} {name} 金标{gy:.0f}(压墨{ink(x['quad'],gy)}) 现{cy:.0f}(压墨{ink(y['quad_page'],cy)}) 差{cy-gy:+.0f}")

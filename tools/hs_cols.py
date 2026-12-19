#!/usr/bin/env python3
"""hs_cols.py <册> <页:列> ... 打印 row_segment 产物该列各格 y0 y1 flags（本地 products/<册>）"""
import json,sys
v=sys.argv[1]
for a in sys.argv[2:]:
    p,c=map(int,a.split(':'))
    d=json.load(open(f'products/{v}/row_segment/p{p:04d}.json'))['cells']['columns'][c-1]
    print(a,{k:d[k] for k in ('flags','n_body_slots') if k in d},[ (x['slot'],x.get('sub'),round(x['y0']),round(x['y1'])) for x in d['cells']])

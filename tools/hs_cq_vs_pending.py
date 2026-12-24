#!/usr/bin/env python3
"""汉书01线：cellq_scan 的 ≥0.8 格 × 线上待审：列出「已放行（不在待审）」的高分格。
用法：cellq_vs_pending.py <册> <cellq.tsv>  → stdout: 页:列:格 分数 [foreign/trunc/merge/split最大项]"""
import csv, json, sys, urllib.request

def _pd(v):
    """读 Worker pending-doc（取代旧网站 /api/pending，12-24 Web 通知）；令牌从环境 GUJI_DATA_TOKEN_READ 取，不打印。"""
    import os, urllib.request, urllib.parse, json as _j
    q = urllib.request.Request('https://data.open-guji.com/v1/web/pending-doc?book=988g89tszv&vol=%s' % v,
        headers={'User-Agent': 'guji-hs02-tools', 'Authorization': 'Bearer ' + os.environ['GUJI_DATA_TOKEN_READ'], 'x-guji-src': 'hs02/' + os.path.basename(__file__)})
    d = _j.load(urllib.request.urlopen(q, timeout=60))
    return d if d.get('found') else {'cells': []}

v, f = sys.argv[1], sys.argv[2]
pend = {x['cell'] for x in _pd(v)['cells']}
tot = 0; out = []
for r in csv.DictReader(open(f), delimiter='\t'):
    tot += 1
    cid = '%s:%s:%s%s' % (r['page'], r['col'], r['slot'], r['sub'] or '')
    k = max(('foreign', 'trunc', 'merge', 'split'), key=lambda a: float(r[a]))
    out.append((cid, r['max'], k, cid in pend, r['manual']))
rel = [o for o in out if not o[3]]
print('册%s 高分格 %d，已在待审 %d，已放行 %d' % (v, tot, tot - len(rel), len(rel)), file=sys.stderr)
for o in rel: print(v, *o[:3], sep='\t')

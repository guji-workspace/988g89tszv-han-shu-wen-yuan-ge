#!/usr/bin/env python3
"""hs_edgeq_cmp.py <册> → 候选页：旧包≥0.8 高分格数 → 新包高分格数（旧=/home/user/cq_out/<册>.tsv，新=edge_<册>.tsv）；打印建议保留页（新≤旧且首格高分不增）"""
import csv, json, sys, collections
v = sys.argv[1]
pages = [x[0] for x in json.load(open('/home/user/edge_out/filtered.json'))[v]]
def load(f):
    d = collections.defaultdict(list)
    for r in csv.DictReader(open(f), delimiter='\t'):
        d[int(r['page'])].append((r['id'], float(r['max'])))
    return d
o = load(f'/home/user/cq_out/{v}.tsv'); n = load(f'/home/user/cq_out/edge_{v}.tsv')
keep = []; drop = []
for p in pages:
    a = o.get(p, []); b = n.get(p, [])
    s = lambda L: round(sum(x[1] for x in L), 2)
    ok = len(b) <= len(a) and s(b) <= s(a) + 0.01
    (keep if ok else drop).append(p)
    print(v, p, f'旧{len(a)}({s(a)}) 新{len(b)}({s(b)})', 'ok' if ok else 'WORSE')
print('KEEP', ','.join(map(str, keep))); print('DROP', ','.join(map(str, drop)))

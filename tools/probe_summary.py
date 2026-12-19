#!/usr/bin/env python3
"""汉书02线：首跑探测包（头→border_detect）体检：border_detect_gate 未放行页与旗标统计。用法 probe_summary.py <册>"""
import json, glob, sys, collections, re
v = sys.argv[1]; c = collections.Counter(); bad = []; n = 0
for f in sorted(glob.glob(f'products/{v}/border_detect_gate/p*.json')):
    d = json.load(open(f))['border_detect_gate_manifest']; pg = d['page']; n += 1
    for fl in d.get('flags', []): c[re.split('[：:]', fl)[0]] += 1
    if not d.get('admitted') and pg != 1: bad.append((pg, d.get('page_type'), '；'.join(x[:40] for x in d.get('flags', [])), d.get('reject')))
    if d.get('n_cols') not in (8, None) and pg != 1: bad.append((pg, 'n_cols=%s' % d.get('n_cols'), '', ''))
print(v, n, '页；旗标', dict(c)); print('  未放行/列数异常页', len(bad))
for b in bad[:12]: print('   ', b)

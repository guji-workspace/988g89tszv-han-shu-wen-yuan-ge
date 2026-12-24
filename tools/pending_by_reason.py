#!/usr/bin/env python3
"""汉书02线：按 pending_reason 拆线上待审（读网站 Worker pending-doc 的 cells，每格自带 pending_reason）。
用法：pending_by_reason.py [--tsv] 02 05 ...（两位册号）。--tsv 把明细写 stdout（册 格 首因 cause refc），汇总写 stderr。"""
import json, sys, time, collections, urllib.request
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pending_doc import pending_doc
tsv = '--tsv' in sys.argv
vols = [a for a in sys.argv[1:] if not a.startswith('--')]
tot = collections.Counter()
for v in vols:
    d = pending_doc('988g89tszv', v)
    c = collections.Counter()
    for x in d['cells']:
        r = x.get('pending_reason') or '?'
        det = x.get('pending_reason_detail') or ''
        k = r + ('/' + det if det and r == 'seg_defect' else '')
        c[k] += 1
        if tsv:
            print('\t'.join([v, x['cell'], k, str(x.get('pending_reason_cause') or ''), x.get('refc') or '']))
    tot.update(c)
    print(v, len(d['cells']), dict(c.most_common()), file=sys.stderr)
    time.sleep(8)
print('ALL', sum(tot.values()), dict(tot.most_common()), file=sys.stderr)

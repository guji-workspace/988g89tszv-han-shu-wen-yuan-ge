#!/usr/bin/env python3
"""汉书少见字备料：读线上 Worker pending-doc 全册，存每格（册 格 pending_reason detail 整理本字 机器首选 near_form 标记）。
用法：rare_fetch.py OUT.tsv [册...]（缺省 01–35）；间隔 8 秒。"""
import json, sys, time, urllib.request
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pending_doc import pending_doc
out = sys.argv[1]
vols = sys.argv[2:] or ['%02d' % i for i in range(1, 36)]
with open(out, 'w') as f:
    f.write('vol\tcell\treason\tdetail\tcause\tref\ttop\tnear\tu\n')
    for v in vols:
        try:
            d = pending_doc('988g89tszv', v)
        except Exception as e:
            print(v, 'ERR', e, file=sys.stderr); time.sleep(8); continue
        cs = d.get('cells') or []
        for x in cs:
            alt = x.get('alt') or []
            top = (x.get('lib_top') or [{}])[0].get('c', '')
            near = any('near' in (a.get('src') or '') for a in alt[:3])
            f.write('\t'.join([v, x['cell'], x.get('pending_reason') or '?', x.get('pending_reason_detail') or '',
                               str(x.get('pending_reason_cause') or ''), x.get('refc') or '', top, '1' if near else '0', str(x.get('u', ''))]) + '\n')
        f.flush()
        print(v, len(cs), file=sys.stderr)
        time.sleep(8)

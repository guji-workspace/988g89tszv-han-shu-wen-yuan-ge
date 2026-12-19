#!/usr/bin/env python3
"""python3 tools/hs_gate2.py <册:单号>…  轮检结果一行摘要：状态 gate premain 送审A→B 人裁丢 翻转"""
import subprocess, sys, re, json
for a in sys.argv[1:]:
    v, j = a.split(':')
    t = subprocess.run(["/home/user/gj.sh", "job", "show", j], capture_output=True, text=True).stdout
    head = t.splitlines()[0][:12] if t else '?'
    m = re.search(r'    (\{"summary".*)', t)
    if not m: print(v, j, head); continue
    s = json.loads(m.group(1))['summary']
    g = s['gate']; fl = s['diff']['flips']; d = s['diff']
    print(v, j, head, "gate", "BLOCK" if g['blocked'] else "ok", f"regress={g['n_regress']} bad={g['n_bad_pages']}", f"premain={s['premain']['hits']}", f"送审{d['review_main']}→{d['review_new']}", f"hl_lost={s['human_lost']}", {k: x for k, x in fl.items()}, "pass2e" if s.get('pass_2e') else "")

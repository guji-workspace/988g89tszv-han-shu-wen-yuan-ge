#!/usr/bin/env python3
"""读 roundcheck 单的关键判据：python3 tools/hs_gate.py <册> <单号>"""
import subprocess, sys, re, json
v, j = sys.argv[1:3]
t = subprocess.run(["/home/user/gj.sh", "job", "show", j], capture_output=True, text=True).stdout
head = t.splitlines()[0][:110]
def blk(name):
    m = re.search(r"结果 check %s \n    (\{.*\})" % name, t)
    return json.loads(m.group(1)) if m else None
sg, pm = blk("seg_gate"), blk("seg_premain")
print(v, j, head)
if sg: print("  seg_gate blocked=%s regress=%s bad_pages=%s" % (sg.get("blocked"), sg.get("n_regress"), sg.get("n_bad_pages")))
if pm: print("  premain hits=%s cols=%s pass=%s" % (pm.get("hits"), pm.get("cols"), pm.get("pass")))
for k in ["| A |", "| B |", "**变了的列**", "**逐格**", "放行字变"]:
    for l in t.splitlines():
        if k in l and "是两边都放行" not in l: print("  " + l.strip()[:200]); break
print("  缺人裁事件目录警告:", "缺人裁事件目录" in t)

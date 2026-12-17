#!/usr/bin/env python3
import json, sys
v = sys.argv[1]
ps = set()
for l in open(f"/home/user/988g89tszv-han-shu-wen-yuan-ge/reports/批D检测/page_switches-hs{v}.jsonl", encoding="utf-8"):
    if not l.strip(): continue
    for p in json.loads(l)["pages"]:
        if isinstance(p, str):
            a, b = p.split("-"); ps.update(range(int(a), int(b) + 1))
        else: ps.add(p)
print(",".join(map(str, sorted(ps))))

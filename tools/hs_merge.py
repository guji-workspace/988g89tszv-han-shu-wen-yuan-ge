#!/usr/bin/env python3
"""把 reports/批D检测/page_switches-hsNN.jsonl 并入中心库 corpus/page_switches.jsonl（同册同步骤同开关的旧行先删再写），并给册 yaml 补 page_switches 声明。
用法：hs_merge.py 03 04 ...   （先 guji db pull --force --only corpus/page_switches.jsonl；之后自己 db sync）"""
import json, sys, re
D = "/root/.guji-data/main/988g89tszv"
R = "/home/user/988g89tszv-han-shu-wen-yuan-ge/reports/批D检测"
vols = sys.argv[1:]
rows = [json.loads(l) for l in open(f"{D}/corpus/page_switches.jsonl", encoding="utf-8") if l.strip()]
new = []
for v in vols:
    for l in open(f"{R}/page_switches-hs{v}.jsonl", encoding="utf-8"):
        if l.strip():
            new.append(json.loads(l))
keys = {(r["book"], r["step"], tuple(sorted(r["set"]))) for r in new}
keep = [r for r in rows if (r["book"], r["step"], tuple(sorted(r["set"]))) not in keys]
out = keep + new
open(f"{D}/corpus/page_switches.jsonl", "w", encoding="utf-8").write("\n".join(json.dumps(r, ensure_ascii=False) for r in out) + "\n")
print("旧", len(rows), "删", len(rows) - len(keep), "增", len(new), "共", len(out))
for v in vols:
    p = f"{D}/books/{v}.yaml"
    t = open(p, encoding="utf-8").read()
    if not re.search(r"^page_switches:", t, re.M):
        t = re.sub(r"^(raw_pattern:.*\n)", r"\1page_switches: page_switches.jsonl\n", t, count=1, flags=re.M)
        assert "page_switches:" in t, v
        open(p, "w", encoding="utf-8").write(t)
        print(v, "yaml 已声明")

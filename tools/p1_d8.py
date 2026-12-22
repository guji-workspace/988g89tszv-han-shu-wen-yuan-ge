#!/usr/bin/env python3
"""D8 新旧逐列对照（汉书01线）。用法 p1_d8.py <册> <旧包根/册> <新包根/册> [--out x.tsv]
逐页逐列比 row_segment：格数、格高中位、最大/最小格高比；列出「新包比旧包差」的列：
  新高离群（max/med>1.35 且旧没有）、新矮离群（min/med<0.6 且旧没有）、格数变（旧新数不同）。
打出每类计数与前若干列（页:列）。只做候选，真错要叠框看图定。"""
import json, sys, glob, os, statistics
v, old, new = sys.argv[1:4]
def load(root):
    d = {}
    for f in sorted(glob.glob(f"{root}/row_segment/p*.json")):
        p = int(os.path.basename(f)[1:5])
        try: cols = json.load(open(f))["cells"]["columns"]
        except Exception: continue
        for ci, c in enumerate(cols, 1):
            cs = [x for x in c.get("cells", []) if x.get("kind") in ("char", "jiazhu_a", "jiazhu_b")]
            hs = [x["y1"] - x["y0"] for x in cs if x.get("kind") == "char"]
            if len(hs) < 4: d[(p, ci)] = (len(cs), None, None, None); continue
            m = statistics.median(hs)
            d[(p, ci)] = (len(cs), m, max(hs) / m, min(hs) / m)
    return d
a, b = load(old), load(new)
rows = []
for k in sorted(set(a) | set(b)):
    x, y = a.get(k), b.get(k)
    if x is None or y is None:
        rows.append((k, "列有无变", x, y)); continue
    tags = []
    if x[0] != y[0]: tags.append("格数变")
    if y[2] and y[2] > 1.35 and not (x[2] and x[2] > 1.35): tags.append("新高离群")
    if y[3] and y[3] < 0.6 and not (x[3] and x[3] < 0.6): tags.append("新矮离群")
    if tags: rows.append((k, "+".join(tags), x, y))
import collections
cnt = collections.Counter(t for r in rows for t in r[1].split("+"))
print(v, "列", len(b), dict(cnt))
out = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else None
if out:
    with open(out, "w", encoding="utf-8") as f:
        f.write("册\t页\t列\t类\t旧(格数,高中位,max/med,min/med)\t新\n")
        for (p, c), t, x, y in rows:
            fm = lambda z: "-" if z is None else ",".join("" if q is None else (f"{q:.2f}" if isinstance(q, float) else str(q)) for q in z)
            f.write(f"{v}\t{p}\t{c}\t{t}\t{fm(x)}\t{fm(y)}\n")

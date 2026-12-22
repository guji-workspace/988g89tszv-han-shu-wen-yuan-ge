#!/usr/bin/env python3
"""检测：夹注格（jiazhu_a/b）高度 > K× 本页夹注格高中位（缺省 K=1.8），疑似多字并格。用法 p1_jz_big.py <包根> <册…> [--k 1.8] [--out x.tsv]"""
import json, sys, glob, os, statistics
args = sys.argv[1:]; k = 1.8; out = None
if "--k" in args: i = args.index("--k"); k = float(args[i + 1]); del args[i:i + 2]
if "--out" in args: i = args.index("--out"); out = args[i + 1]; del args[i:i + 2]
root, vols = args[0], args[1:]
rows = []
for v in vols:
    n = 0
    for f in sorted(glob.glob(f"{root}/{v}/row_segment/p*.json")):
        p = int(os.path.basename(f)[1:5])
        try: cols = json.load(open(f))["cells"]["columns"]
        except Exception: continue
        hs = [c["y1"] - c["y0"] for col in cols for c in col["cells"] if c.get("kind") in ("jiazhu_a", "jiazhu_b")]
        if len(hs) < 6: continue
        m = statistics.median(hs)
        for ci, col in enumerate(cols, 1):
            for c in col["cells"]:
                if c.get("kind") in ("jiazhu_a", "jiazhu_b") and c["y1"] - c["y0"] > k * m:
                    rows.append((v, p, ci, f"{c['slot']}{c.get('sub') or ''}", round(c["y1"] - c["y0"]), round(m))); n += 1
    print(v, "夹注大格", n)
if out:
    open(out, "w").write("册\t页\t列\t格\t高\t本册夹注高中位\n" + "".join("\t".join(map(str, r)) + "\n" for r in rows))

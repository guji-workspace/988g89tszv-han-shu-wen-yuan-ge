#!/usr/bin/env python3
"""从本机 products/<册>（main 包）的 char_decide 与中心库 uid 账合成最小 <册>.char.json（只含 a/c/u），
供 majority_pipeline.py prep 取上下文用（形近字文意多数票）。用法：hs_mkcharjson.py <册> <输出目录>"""
import json, sys, glob, os
vol, out = sys.argv[1], sys.argv[2]
ws = os.environ.get("GUJI_WORKSPACE", ".")
umap = {}
for ln in open(f"/root/.guji-data/main/988g89tszv/feedback/uid/{vol}.jsonl", encoding="utf-8"):
    r = json.loads(ln)
    umap.update(r.get("map") or {})
pages = []
for f in sorted(glob.glob(f"{ws}/products/{vol}/char_decide/p*.json")):
    d = json.load(open(f, encoding="utf-8"))["char_decide"]
    cols = []
    for col in d["columns"]:
        cells = []
        for ch in col.get("chars") or []:
            u = umap.get(ch["id"])
            if u is None:
                continue
            a = ch["id"].split(":", 1)[1]
            cells.append({"a": a, "c": ch.get("char") or "", "u": u})
        cols.append({"col": col["col"], "cells": cells})
    pages.append({"page": d["page"], "columns": cols})
os.makedirs(out, exist_ok=True)
json.dump({"$schema": "https://open-guji.org/schema/char/v0.6.json", "version": "0.0.0-synth", "book_id": "988g89tszv",
           "volume": int(vol), "u_max": max(umap.values()), "u_retired": [], "pages": pages},
          open(f"{out}/{vol}.char.json", "w", encoding="utf-8"), ensure_ascii=False)
print(vol, len(pages), sum(len(c["cells"]) for p in pages for c in p["columns"]))

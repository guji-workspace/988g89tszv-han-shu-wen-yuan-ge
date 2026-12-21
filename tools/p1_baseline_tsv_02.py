#!/usr/bin/env python3
"""汇总 P1 基线行（汉书01线 01–35）：读 /home/user/work/p1base02/<册>.json（tools/p1_baseline.py 出的 common3）、
中心库手钉／待审条目、main 包放行格、册 yaml 的 cv_version 与组钉、config lint L1/L3 命中数 → 打印 TSV 行（不含表头）。
格式见 ai-team 全书整理/二十四史/P1记录.md 末节。用 runtime python，PYTHONPATH=manager dev。"""
import glob, json, os, subprocess, sys
from pathlib import Path

WS = Path("/home/user/988g89tszv-han-shu-wen-yuan-ge")
DATA = Path(os.environ.get("GUJI_DATA_HOME","/tmp/gdh5")+"/main/988g89tszv")
BASE = Path("/home/user/work/p1base02")
vols = sys.argv[1:] or [f"{i:02d}" for i in range(1, 36)]

pins: dict[str, int] = {}
for ln in open(DATA / "feedback/verdicts/char-segmentation/manual-cells/items.jsonl", encoding="utf-8"):
    if ln.strip():
        r = json.loads(ln)
        if r.get("status") == "active":
            b = r["anchor"]["book"]
            pins[b] = pins.get(b, 0) + 1

from guji_manager import config_lint as cl
from guji_manager.review import pending_items as P
rows, seen, bad = cl.run_lint(WS)
l1 = {v: 0 for v in vols}; l3 = {v: 0 for v in vols}
for r in rows:
    if r.vol in l1 and r.status == "hit":
        if r.rule == "L1": l1[r.vol] = r.n
        if r.rule == "L3": l3[r.vol] = r.n

for v in vols:
    f = BASE / f"{v}.json"
    c = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    adm = ""
    d = WS / "products" / v / "char_decide"
    if d.is_dir() and c.get("local_pack") == c.get("main_pack"):
        n = 0
        for p in glob.glob(str(d / "p*.json")):
            for col in json.load(open(p, encoding="utf-8"))["char_decide"]["columns"]:
                n += sum(1 for x in (col.get("chars") or []) if x.get("admit"))
        adm = n
    store = P.ItemStore(P.items_path(str(DATA), "988g89tszv", f"{int(v):03d}"), "988g89tszv", f"{int(v):03d}") if False else None
    y = (DATA / "books" / f"{v}.yaml").read_text(encoding="utf-8")
    import re
    m = re.search(r'^cv_version:\s*"?([0-9.]+)', y, re.M)
    cv = m.group(1) if m else ""
    n_open = ""
    pf = DATA / f"feedback/lists/pending/988g89tszv/{v}.items.jsonl"
    if pf.exists():
        last = {}
        for ln in pf.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                r = json.loads(ln)
                last[r.get("id")] = r
        n_open = sum(1 for r in last.values() if r.get("state") == "open")
    note = "" if c else "common3 未量"
    print("\t".join(str(x) for x in ["汉书", v, c.get("main_pack", ""), pins.get(v, 0), adm, n_open,
                                     c.get("字块过高", ""), c.get("格高离群", ""), c.get("对位串错", ""), cv,
                                     "wenyuange@19", l1[v], l3[v], note]))

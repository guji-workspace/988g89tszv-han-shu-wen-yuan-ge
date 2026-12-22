#!/usr/bin/env python3
"""只读：已导出 book-text(char.json) 对现包(products/<册>)：格号在 book-text 有、包里没有的格（删格），与字不同的格（改字）。
用法 p1_booktext_cmp.py <册> [--show N]。char.json 在 /mnt/project-files/wyg/汉书char/default/NNN.char.json（12-21 09:11Z 导出，先于 12-22 的换包）。"""
import json, sys, glob, os, collections
v = sys.argv[1]; show = int(sys.argv[sys.argv.index("--show") + 1]) if "--show" in sys.argv else 10
bt = json.load(open(f"/mnt/project-files/wyg/汉书char/default/{int(v):03d}.char.json"))
pk = {}
for f in glob.glob(f"products/{v}/char_decide/p*.json"):
    for c in json.load(open(f))["char_decide"]["columns"]:
        for x in c["chars"]: pk[x["id"].split(":", 1)[1]] = (x["char"], bool(x["admit"]), x.get("channel"))
colbt = {}; dele = []; chg = []
for pg in bt["pages"]:
    for col in pg["columns"]:
        s = "".join(c["c"] for c in col["cells"]); colbt[(pg["page"], col["col"])] = s
        for c in col["cells"]:
            a = c["a"]
            if a not in pk: dele.append((a, c["c"]))
            elif pk[a][0] != c["c"]: chg.append((a, c["c"], pk[a][0], pk[a][1]))
colnew = collections.defaultdict(str)
import re
def _k(a):
    t = a.split(":"); m = re.match(r"(\d+)([ab]?)", t[2]); return (int(t[0]), int(t[1]), int(m.group(1)), m.group(2))
for a, (ch, ad, chn) in sorted(pk.items(), key=lambda kv: _k(kv[0])):
    p, c = a.split(":")[:2]; colnew[(int(p), int(c))] += ch
cat = collections.Counter(); ex = collections.defaultdict(list)
bypage = collections.Counter()
for a, ch in dele:
    p, c = int(a.split(":")[0]), int(a.split(":")[1]); bypage[p] += 1
    sb, sn = colbt.get((p, c), ""), colnew.get((p, c), "")
    k = "整列新包无格" if not sn else ("文字串相同(格号重排)" if sb == sn else ("新列含该字" if ch in sn else "新列不含该字"))
    cat[k] += 1
    if len(ex[k]) < show: ex[k].append((a, ch, "BT列 " + sb[:20] + " | 新列 " + sn[:20]))
print(v, "book-text格", sum(len(c["cells"]) for pg in bt["pages"] for c in pg["columns"]), "删格", len(dele), dict(cat), "改字", len(chg))
print("删格按页 top:", bypage.most_common(8))
for k, r in ex.items():
    print("==", k)
    for x in r: print("  ", *x)
cc = collections.Counter((b, n) for _, b, n, _ in chg); print("改字 top:", cc.most_common(14)); print("改字后未放行(待审)数:", sum(1 for *_, ad in chg if not ad))

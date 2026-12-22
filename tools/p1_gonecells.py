#!/usr/bin/env python3
"""只读核查：旧包有、新包没有的格（及字→字改动）按页列归类。用法 p1_gonecells.py <旧包根/册> <新包根/册> [--show N]
逐列比 char_decide 文字串：旧有新无的格，看它在旧包里是什么（放行字／待审／○／空），新列文本里是否仍含这些字（整列平移/重切），
归类：A 重切同字（新列文字串含旧删字，序列一致，只是格号变）；B 旧是碎墨/空格（旧格字为空或○或未放行且新无）；C 旧是放行真字且新列不含（疑丢字）。"""
import json, sys, glob, os, collections, difflib
old, new = sys.argv[1], sys.argv[2]
show = int(sys.argv[sys.argv.index("--show") + 1]) if "--show" in sys.argv else 8
def load(root):
    d = {}
    for f in sorted(glob.glob(f"{root}/char_decide/p*.json")):
        p = int(os.path.basename(f)[1:5])
        try: cols = json.load(open(f))["char_decide"]["columns"]
        except Exception: continue
        for c in cols:
            if not c["chars"]: continue
            col = int(c["chars"][0]["id"].split(":")[2])
            d[(p, col)] = [(x["id"], x["char"], bool(x["admit"]), x.get("channel")) for x in c["chars"]]
    return d
a, b = load(old), load(new)
cat = collections.Counter(); ex = collections.defaultdict(list); chg = collections.Counter(); chgex = []
for k in sorted(set(a) | set(b)):
    ca, cb = a.get(k, []), b.get(k, [])
    ida = {x[0] for x in ca}; idb = {x[0] for x in cb}
    gone = [x for x in ca if x[0] not in idb]
    sa = "".join(x[1] for x in ca); sb = "".join(x[1] for x in cb)
    for g in gone:
        if not cb: kind = "整列旧有新无"
        elif not g[1] or g[1] in "○口□" : kind = "B 旧为空/圈/碎墨"
        elif not g[2]: kind = "B' 旧未放行(待审)格"
        elif g[1] in sb and sorted(sa) == sorted(sb): kind = "A 同字重排/重切"
        elif g[1] in sb: kind = "A' 新列仍含该字(格数变)"
        else: kind = "C 旧放行字新列不含"
        cat[kind] += 1
        if len(ex[kind]) < show: ex[kind].append((g[0], g[1], int(g[2]), "旧列 " + sa[:22] + " | 新列 " + sb[:22]))
    for x in ca:
        for y in cb:
            if x[0] == y[0] and x[1] != y[1] and x[2] and y[2]: chg[(x[1], y[1])] += 1
print("旧有新无格", sum(cat.values()), dict(cat)); print("字→字改动(两边放行)", sum(chg.values()), chg.most_common(15))
for k, v in ex.items():
    print("==", k)
    for r in v: print("  ", *r)

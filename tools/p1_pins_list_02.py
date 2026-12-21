#!/usr/bin/env python3
"""P1 预备：汉书 01–35 现行手钉（manual-cells active）分类清单，找「算法覆盖不到、P1 整册重放后要逐个核」的钉子。
分类按钉子建档／改动理由（history.why）关键词＋钉的格种类判定，是「预判」，类别列写依据，P1 后以 页级对照为准。
输出 TSV：钉子 id、页:列、格数、格种类、类别、算法覆盖预判、最近理由。"""
import json, os, re, sys, collections
P = os.environ.get("GUJI_DATA_HOME","/tmp/gdh5")+"/main/988g89tszv/feedback/verdicts/char-segmentation/manual-cells/items.jsonl"
LO, HI = 36, 53
RULES = [  # (类别, 预判, 关键词正则)；先匹配先得
    ("列尾截字", "覆盖(P0-B end_ink_absorb)", r"截|列尾|末格|框外|连续墨|tail|吸收|e\+3"),
    ("○圈号", "覆盖(P0-A keep_ring)", r"○|圈|圈号"),
    ("卷首题名/职名", "部分(P0-D roster_title_dp；钉里是逐格 ys，P1 后核)", r"题名|题署|卷首|职名|名单|title|roster|钤印|印压"),
    ("界行/公界线", "覆盖不到(版框线重排，钉保留)", r"界行|公界|版框|栏线|界线|蓋公|vline"),
    ("补格/漏切", "覆盖不到(整字漏格，补格类)", r"漏切|漏格|补格|缺格|少一格|首字|漏了|补切"),
    ("对位断裂", "覆盖不到(对位串错，page_pins／钉)", r"对位|C5|串错|错相|断裂|重排"),
    ("并格/拆格", "待核(格高离群与 TALL 守卫部分覆盖)", r"并格|拆框|拆格|劈|切开|合并|并成|拆"),
    ("夹注", "待核(jiazhu_empty_half/tail_whole 等 @24 键部分覆盖)", r"夹注|半格|小注|JZ|jiazhu"),
]
rows = [json.loads(l) for l in open(P, encoding="utf-8") if l.strip()]
out = []
for r in rows:
    if r.get("status") != "active":
        continue
    b = r["anchor"]["book"]
    if not b.isdigit() or not (LO <= int(b) <= HI):
        continue
    hist = r.get("history") or []
    why = " ／ ".join(h.get("why", "") for h in hist if h.get("why"))
    cells = (r.get("expected") or {}).get("cells") or []
    kinds = collections.Counter(c.get("kind", "char") + (("-" + c["sub"]) if c.get("sub") else "") for c in cells)
    cat, cov = "其它", "待核"
    for c_, v_, rx in RULES:
        if re.search(rx, why):
            cat, cov = c_, v_
            break
    out.append((b, r["id"], f'{r["anchor"]["page"]}:{r["anchor"]["col"]}', len(cells),
                ",".join(f"{k}{n}" for k, n in sorted(kinds.items())), cat, cov, why[-160:].replace("\t", " ").replace("\n", " ")))
out.sort(key=lambda x: (int(x[0]), int(x[2].split(":")[0]), int(x[2].split(":")[1])))
print("册\t钉子id\t页:列\t格数\t格种类\t类别\t算法覆盖预判\t理由（尾部）")
for o in out:
    print("\t".join(str(x) for x in o))
cnt = collections.Counter((o[5], o[6].split("(")[0]) for o in out)
print(f"# 共 {len(out)} 个现行钉（汉书 {LO:02d}–{HI:02d}）：" + "；".join(f"{k[0]}{v}" for k, v in cnt.most_common()), file=sys.stderr)

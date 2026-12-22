#!/usr/bin/env python3
"""P1 落册后：从轮检单（job show --json）的 columns_tsv 找「两边都放行、○→宋」的格，映射成格号，打印（空格分隔）。
用法：tools/p1_symflip.py <册> <轮检单号>   （先 gj.sh job show <单号> --json > /tmp/j<单号>.json 也行，本脚本自己取）
再：gj.sh pending add <册> <格号…> --recheck --note "…" --apply --sync -w .   （汉书01线 12-21）"""
import json, re, subprocess, sys
v, job = sys.argv[1:3]
d = json.loads(subprocess.run(["/home/user/gj.sh", "job", "show", job, "--json"], capture_output=True, text=True).stdout)
rows = {}
for r in d["results"]:
    if r["name"] == "columns_tsv":
        for l in r["data"]["text"].split("\n")[1:]:
            x = l.split("\t")
            if len(x) > 8:
                rows[(int(x[0]), int(x[1]))] = (x[7], x[8])
out = []
for (pg, col), (a, b) in rows.items():
    ta = re.findall(r"\[[^\]]*\]|.", a); tb = re.findall(r"\[[^\]]*\]|.", b)
    if len(ta) != len(tb):
        continue
    idx = [k for k, (p, q) in enumerate(zip(ta, tb)) if p == "○" and q == "宋"]
    if not idx:
        continue
    cj = json.load(open(f"products/{v}/char_decide/p{pg:04d}.json"))["char_decide"]
    chars = sorted((ch for c in cj["columns"] if c["col"] == col for ch in c["chars"]), key=lambda ch: (ch["slot"], ch.get("sub") or ""))
    if len(chars) != len(ta):
        print(f"# {pg}:{col} 格数 {len(chars)}≠文本 {len(ta)}，跳过", file=sys.stderr); continue
    out += [chars[k]["id"] for k in idx if chars[k]["char"] == "宋"]
print(" ".join(out))

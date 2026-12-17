#!/usr/bin/env python3
"""循环：roundcheck-pgD 成功后按三项闸自动落册；不满足的记 hold-pgD 留人看。顺序执行（落册写中心库，不并行）。"""
import subprocess, re, json, time, datetime, sys
W = "/home/user/988g89tszv-han-shu-wen-yuan-ge"; L = f"{W}/经验/批量单号.tsv"
def rows():
    return [l.rstrip("\n").split("\t") for l in open(L, encoding="utf-8") if l.strip()]
def add(v, k, j, extra=""):
    open(L, "a", encoding="utf-8").write(f"{v}\t{k}\t{j}\t{datetime.datetime.now(datetime.timezone.utc):%FT%TZ}\t{extra}\n")
def show(j): return subprocess.run(["/home/user/gj.sh", "job", "show", str(j)], capture_output=True, text=True).stdout
def blk(t, name):
    m = re.search(r"结果 check %s \n    (\{.*\})" % name, t); return json.loads(m.group(1)) if m else None
def judge(t):
    why = []
    sg, pm = blk(t, "seg_gate"), blk(t, "seg_premain")
    if not sg or sg.get("blocked") or sg.get("n_regress") or sg.get("n_bad_pages"): why.append("gate")
    if not pm or not pm.get("pass"): why.append("premain命中%s" % (pm or {}).get("hits"))
    if "缺人裁事件目录" in t: why.append("缺人裁事件目录")
    mA = re.search(r"\| A \| (\d+) \| (\d+) \|[^|]*\| (\d+) \| (\d+) \|", t); mB = re.search(r"\| B \| (\d+) \| (\d+) \|[^|]*\| (\d+) \| (\d+) \|", t)
    if mA and mB:
        if int(mB.group(4)) < int(mA.group(4)): why.append("人裁掉格 %s→%s" % (mA.group(4), mB.group(4)))
        if int(mB.group(2)) > int(mA.group(2)): why.append("待审增 %s→%s" % (mA.group(2), mB.group(2)))
    else: why.append("读不到前后对比")
    g = re.search(r"\*\*逐格\*\*：(.*)", t); g = g.group(1) if g else ""
    m = re.search(r"admit→review (\d+)", g)
    if m and int(m.group(1)) > 0: why.append("放行→待审 " + m.group(1))
    m = re.search(r"放行字变 (\d+)", t)
    if m and int(m.group(1)) > 0: why.append("放行字变 " + m.group(1))
    return why
def main():
    while True:
        R = rows()
        done = {(r[0], r[1]) for r in R}
        for r in R:
            if r[1] != "roundcheck-pgD" or any((r[0], k) in done for k in ("landed-pgD", "hold-pgD", "nochange-pgD")): continue
            v, j = r[0], r[2]
            t = show(j); h = t.splitlines()[0] if t else ""
            if h.startswith("✗"): add(v, "hold-pgD", j, "轮检单失败"); print(v, j, "轮检失败", flush=True); continue
            if not h.startswith("✓"): continue
            mc = re.search(r"变了的列\*\*：cells (\d+)、text (\d+)、state (\d+)、geom (\d+)", t)
            if mc and ((int(mc.group(1)) == 0 and int(mc.group(4)) == 0) or (int(mc.group(2)) == 0 and int(mc.group(3)) == 0)):   # 切分几何没变＝页级开关无效果，text/state 变化只是中心库漂移，不落
                add(v, "nochange-pgD", j, "无净收益不落(cells/geom/text/state=%s/%s/%s/%s)：几何零变=开关无效果；判字零变=仅框微移" % (mc.group(1), mc.group(4), mc.group(2), mc.group(3))); print(v, j, "零变化，不落", flush=True); continue
            why = judge(t)
            if why:
                add(v, "hold-pgD", j, ";".join(why)); print(v, j, "HOLD", why, flush=True); continue
            pk = re.search(r"收轮检查 (\S+) 对", h).group(1)
            print(v, j, "过线，落册", pk, flush=True)
            p = subprocess.run([f"{W}/tools/hs_land.sh", v, pk, f"批D页级重放 v0.11.29 轮检#{j}过线"], capture_output=True, text=True)
            ok = '"changed"' in p.stdout and p.returncode == 0
            open(f"/tmp/land-{v}.log", "w").write(p.stdout + p.stderr)
            add(v, "landed-pgD" if ok else "hold-pgD", j, "" if ok else "落册脚本失败 /tmp/land-%s.log" % v)
            print(v, "landed" if ok else "LAND FAILED", p.stdout.strip().splitlines()[-1:], flush=True)
        time.sleep(150)
main()

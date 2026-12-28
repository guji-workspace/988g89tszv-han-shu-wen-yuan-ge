#!/usr/bin/env python3
"""整簇判页读回 → `guji decision from-artifact` 的点选表（按工作区拆开，每格核对）。

补整簇判页文档里没写的一步（check_cluster.py 出「可落清单」，from-artifact 一次只收一个工作区、列也不同）。
参照：ai-team domain/KX/康熙整簇点选落库-1224/（write_human.py 的整簇点选写法）。只读，不写库；真写由
`guji decision from-artifact <ws> <表> --none-tsv <表> [--expect N] --apply` 完成（缺省只演练）。

用法：
  python3 cj_to_artifact.py 点选导出.jsonl 页数据.json --page-url https://data.open-guji.com/review/<slug> \
      --coll <集合名> --batch H-WYG-cj-1228a --out 出表目录 [--pack 988g89tszv=<包根> ...] [--data-home ~/.guji-data]
输入：
  点选导出＝review_host.py pull --jsonl 的导出（每行 {id,data}）；页数据＝build.py 出的 页数据.json。
  只收用户点过（status=clicked）的卡；「只看过」「没点」的卡不算；只收页上展示过的格（shown_cells）。
每格核对（对不上的单列到 对不上.tsv，不进表）：
  1. 书＋册＋u：格身份账 <data-home>/main/<ws>/feedback/uid/<册>.jsonl 里格号→u 与页数据一致；
  2. 现行 main 包：给了 --pack ws=包根 时，包里（<册>/char_decide/p*.json）要有这个格号；
  3. 用户以前判过：决定表里同（册,u）已有用户本人（sheldon）level=human 的字，与点选字不同的单列到 碰用户旧判.tsv（不覆盖）。
输出（出表目录）：
  <ws>.tsv           from-artifact 的点选表（列：册 格号 u 字 点选时间 页面链接 点选记录 线名 批名 备注 整簇gid）
  <ws>.none.tsv      该 ws 的「都不是／看不清」格（from-artifact --none-tsv 用；0 行也写表头）
  对不上.tsv、碰用户旧判.tsv、摘要.txt（每个 ws 将写多少格、几张卡、碰旧判几格）
"""
import argparse, collections, csv, datetime, glob, json, os, sys


def load_jsonl(p):
    t = open(p, encoding="utf-8").read().strip()
    if t.startswith("["):
        return json.loads(t)
    return [json.loads(l) for l in t.splitlines() if l.strip()]


def ledger(data_home, ws, vol):
    """格号→u（后写盖先写）。"""
    out = {}
    for v in dict.fromkeys([vol, vol.lstrip("0") or "0", vol.zfill(2), vol.zfill(3)]):
        f = os.path.join(data_home, "main", ws, "feedback", "uid", f"{v}.jsonl")
        if os.path.exists(f):
            for l in open(f, encoding="utf-8"):
                out.update(json.loads(l).get("map") or {})
            break
    return out


def pack_keys(root, vol):
    keys = set()
    for v in dict.fromkeys([vol, vol.lstrip("0") or "0", vol.zfill(2)]):
        for f in glob.glob(os.path.join(root, v, "char_decide", "p*.json")) + glob.glob(os.path.join(root, v, v, "char_decide", "p*.json")):
            d = json.load(open(f, encoding="utf-8"))
            d = d.get("char_decide", d)
            for col in d.get("columns", []) if isinstance(d, dict) else []:
                for c in col.get("chars", []):
                    if c.get("id"):
                        keys.add(c["id"])
        if keys:
            break
    return keys


def user_old(data_home, ws):
    """(册,u)→最新用户本人 human 决定的字。"""
    out = {}
    for f in glob.glob(os.path.join(data_home, "main", ws, "feedback", "decisions", "*.jsonl")):
        for l in open(f, encoding="utf-8"):
            try:
                d = json.loads(l)
            except ValueError:
                continue
            if d.get("level") == "human" and str(d.get("submitted_by", "")).lower() in ("sheldon", "sheldon-b") and d.get("u") is not None and d.get("kind") == "confirm":
                k = (str(d.get("book")).lstrip("0"), d["u"])
                if k not in out or str(d.get("ts", "")) >= out[k][1]:
                    out[k] = (d.get("value") or d.get("shape") or "", str(d.get("ts", "")))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("export"); ap.add_argument("page_data")
    ap.add_argument("--page-url", required=True); ap.add_argument("--coll", required=True)
    ap.add_argument("--batch", required=True); ap.add_argument("--out", required=True)
    ap.add_argument("--writer", default="WYG")
    ap.add_argument("--data-home", default=os.environ.get("GUJI_DATA_HOME", "/root/.guji-data"))
    ap.add_argument("--pack", action="append", default=[], help="ws=现行 main 包根（<册>/char_decide/p*.json）")
    a = ap.parse_args()
    if not a.page_url.startswith("https://") or "sig=" in a.page_url:
        sys.exit("--page-url 要 https 链接，且不带 sig（签名不进库）")
    packs = dict(x.split("=", 1) for x in a.pack)
    groups = {g["gid"]: g for g in json.load(open(a.page_data, encoding="utf-8"))["groups"]}
    os.makedirs(a.out, exist_ok=True)
    ok = collections.defaultdict(list); none = collections.defaultdict(list)
    bad = []; conflict = []; cards = collections.defaultdict(set); skipped = collections.Counter()
    led, pk, uo = {}, {}, {}
    for doc in load_jsonl(a.export):
        d = doc.get("data", doc)
        g = groups.get(d.get("gid"))
        if not g:
            skipped["页数据里没有这张卡"] += 1; continue
        major = d.get("fill") if d.get("major") == "__fill__" else d.get("major")
        if d.get("status") != "clicked" or not major or major in ("__unclear__", "__none__"):
            skipped["只看过／没判／整簇看不清"] += 1; continue
        t = d.get("at") or d.get("first_at") or 0
        ts = datetime.datetime.fromtimestamp(t / 1000, datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        exc = {x["cell"]: x["pick"] for x in d.get("ex") or []}
        shown = set(d.get("shown_cells") or [])
        for c in g["cells"]:
            if c["k"] not in shown:
                continue
            ws, vol = c["loc"]["ws"], str(c["loc"]["vol"])
            key = c.get("key") or c["k"]
            pick = exc.get(c["k"], major)
            if ws not in led:
                led[ws] = {}; pk[ws] = {}; uo[ws] = user_old(a.data_home, ws)
            if vol not in led[ws]:
                led[ws][vol] = ledger(a.data_home, ws, vol)
            why = None
            if key not in led[ws][vol]:
                why = "格身份账里没有这个格号"
            elif int(led[ws][vol][key]) != int(c["u"]):
                why = f"账里 u={led[ws][vol][key]}，页上 u={c['u']}"
            elif ws in packs:
                if vol not in pk[ws]:
                    pk[ws][vol] = pack_keys(packs[ws], vol)
                if not pk[ws][vol]:
                    why = "现行 main 包读不到该册"
                elif key not in pk[ws][vol]:
                    why = "现行 main 包里没有这个格号"
            if why:
                bad.append([ws, vol, key, c["u"], pick, d["gid"], why]); continue
            if pick in ("__none__", "__unclear__"):
                none[ws].append([ws, key, str(c["u"]), "都不是" if pick == "__none__" else "看不清", "".join(dict.fromkeys(g["forms"])), ts])
                continue
            old = uo[ws].get((vol.lstrip("0"), int(c["u"])))
            if old and old[0] != pick:
                conflict.append([ws, vol, key, c["u"], pick, old[0], old[1], d["gid"]]); continue
            ok[ws].append([vol, key, str(c["u"]), pick, ts, a.page_url, f"{a.coll}:{d['gid']}", a.writer, a.batch, f"整簇点选 {len(shown)}/{len(g['cells'])}；页 {a.page_url}", d["gid"]])
            cards[ws].add(d["gid"])
    H = ["册", "格号", "u", "字", "点选时间", "页面链接", "点选记录", "线名", "批名", "备注", "整簇gid"]
    lines = []
    for ws in sorted(set(ok) | set(none)):
        with open(os.path.join(a.out, f"{ws}.tsv"), "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, delimiter="\t"); w.writerow(H); w.writerows(ok[ws])
        with open(os.path.join(a.out, f"{ws}.none.tsv"), "w", encoding="utf-8") as f:
            f.write("ws\t册:页:列:格\tu\t点选\t被否字\tts\n" + "".join("\t".join(r) + "\n" for r in none[ws]))
        lines.append(f"{ws}：可写 {len(ok[ws])} 格（{len(cards[ws])} 张卡）；都不是／看不清 {len(none[ws])} 格")
    for name, rows, hd in (("对不上.tsv", bad, "ws\t册\t格号\tu\t点选字\tgid\t原因"), ("碰用户旧判.tsv", conflict, "ws\t册\t格号\tu\t点选字\t用户旧判\t旧判时间\tgid")):
        with open(os.path.join(a.out, name), "w", encoding="utf-8") as f:
            f.write(hd + "\n" + "".join("\t".join(map(str, r)) + "\n" for r in rows))
    lines += [f"对不上（不进表）：{len(bad)} 格", f"碰用户以前判过（与点选字不同，不覆盖）：{len(conflict)} 格", f"跳过的卡：{dict(skipped)}"]
    open(os.path.join(a.out, "摘要.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""界行探测前后对照（汉书01线，12-22；给 border_detect 稳健均匀拟合新版本对用例用）。

用例页 = 册 yaml 里我们人核补的 params.border_detect.vline_overrides（正确值）。
新版 cv 在「清掉 vline_overrides」的条件下重跑 border_detect，探到的竖线应与人核值一致。

子命令（在书仓目录跑，用 gj.sh 或带 GUJI 环境的 guji；包取用 `guji products pack fetch`）：
  expected                      打印用例页与人核竖线（读 ~/.guji-data/main/988g89tszv/books/NN.yaml）
  submit <cv> [--tag T] [--vols 12,13,14,10] [--pages-only]
                                对每册用例页提 `rerun --from border_detect --to border_detect`，
                                `--override` 把册 yaml 的 vline_overrides 清成 null（运行时叠加、不改文件不推库）；
                                包标签 change=vlcmp-<T>-<册>。打印单号。
  check <册:包标签> ...         取包，逐用例页比 border_detect 竖线 x_at_top 与人核值：条数、逐线 |dx|（≤6px 算对）。
  regress <册> <旧包标签> <新包标签> [--tol 3]
                                两包整册比 border_detect 竖线（跳过有人核 overrides 的页）：
                                条数变、任一线 |dx|>tol 的页列出——正常页不许变，有变的逐页叠框（W−x）。
"""
import sys, json, glob, os, subprocess, argparse, shutil
from pathlib import Path
import yaml

BOOK = "988g89tszv"
BOOKS = Path.home() / f".guji-data/main/{BOOK}/books"
GJ = os.environ.get("GJ", "/home/user/gj.sh")
USE_VOLS = ["10", "12", "13", "14"]


def expected(vol):
    y = yaml.safe_load(open(BOOKS / f"{vol}.yaml", encoding="utf-8")) or {}
    vo = ((y.get("params") or {}).get("border_detect") or {}).get("vline_overrides") or {}
    return {int(p): [float(x) for x in xs] for p, xs in vo.items()}


def xs_of(root, page):
    f = Path(root) / "border_detect" / f"p{page:04d}.json"
    if not f.exists():
        return None
    b = json.load(open(f))["borders"]
    return [float(v["x_at_top"]) for v in b["verticals"]]


def fetch(vol, label):
    to = f"/tmp/vlcmp/{vol}-{label}"
    if not Path(to, vol).exists():
        shutil.rmtree(to, ignore_errors=True)
        subprocess.run([GJ, "products", "pack", "fetch", vol, "-w", ".", "--label", label, "--to", to],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    return Path(to) / vol


def cmd_expected(a):
    for v in USE_VOLS:
        for p, xs in sorted(expected(v).items()):
            print(f"{v}:{p}\t{[round(x) for x in xs]}")


def cmd_submit(a):
    ov = json.dumps({"params": {"border_detect": {"vline_overrides": None}}})
    for v in a.vols.split(","):
        pages = ",".join(str(p) for p in sorted(expected(v)))
        cmd = [GJ, "job", "submit", "--kind", "rerun", "--book", v, "--book-id", BOOK, "--cv", a.cv,
               "--pipeline", "guji_default", "--from", "border_detect", "--to", "border_detect", "--pages", pages,
               "--base", "main", "--no-base-check", "--manager-min", "0.8.57",
               "--env", "GUJI_CORPUS_DRIFT=warn", "--override", ov, "--change", f"vlcmp-{a.tag}-{v}"]
        r = subprocess.run(cmd, capture_output=True, text=True)
        print(v, pages, (r.stdout.strip().splitlines() or r.stderr.strip().splitlines() or ["?"])[-1])


def cmd_check(a):
    for spec in a.specs:
        v, label = spec.split(":", 1)
        root = fetch(v, label)
        for p, exp in sorted(expected(v).items()):
            got = xs_of(root, p)
            if got is None:
                print(f"{v}:{p}\t包里没有这页"); continue
            if len(got) != len(exp):
                print(f"{v}:{p}\t条数 {len(got)}≠{len(exp)}\t探={[round(x) for x in got]}\t人核={[round(x) for x in exp]}\t✗"); continue
            d = [round(g - e) for g, e in zip(got, exp)]
            ok = all(abs(x) <= 6 for x in d)
            print(f"{v}:{p}\t逐线偏差{d}\t{'✓' if ok else '✗'}")


def cmd_regress(a):
    v = a.vol
    old, new = fetch(v, a.old), fetch(v, a.new)
    skip = set(expected(v))
    bad = 0; n = 0
    for f in sorted(glob.glob(f"{old}/border_detect/p*.json")):
        p = int(os.path.basename(f)[1:5])
        if p in skip:
            continue
        x, y = xs_of(old, p), xs_of(new, p)
        if x is None or y is None:
            continue
        n += 1
        if len(x) != len(y):
            print(f"{v}:{p}\t条数 {len(x)}→{len(y)}"); bad += 1; continue
        d = [round(b - c) for b, c in zip(y, x)]
        if any(abs(t) > a.tol for t in d):
            print(f"{v}:{p}\t逐线偏移{d}"); bad += 1
    print(f"== {v} 比了 {n} 页（跳过人核页 {len(skip)}），变 {bad} 页")


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="c", required=True)
    sp.add_parser("expected").set_defaults(f=cmd_expected)
    s = sp.add_parser("submit"); s.add_argument("cv"); s.add_argument("--tag", default="t"); s.add_argument("--vols", default=",".join(USE_VOLS)); s.set_defaults(f=cmd_submit)
    s = sp.add_parser("check"); s.add_argument("specs", nargs="+"); s.set_defaults(f=cmd_check)
    s = sp.add_parser("regress"); s.add_argument("vol"); s.add_argument("old"); s.add_argument("new"); s.add_argument("--tol", type=float, default=3); s.set_defaults(f=cmd_regress)
    a = ap.parse_args(); a.f(a)


main()

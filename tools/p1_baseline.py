#!/usr/bin/env python3
"""P1 基线（汉书01线，12-21）：一册一份 JSON → /home/user/work/p1base/<册>.json；汇总见 tools/p1_baseline_tsv.py。
内容：main 包标签、common3（字块过高／格高离群／对位串错，口径 seg_audit.COMMON3，seg check 的列清单旗按列计）。
用法（runtime python，PYTHONPATH=manager dev，GUJI_WORKSPACE=书仓）：p1_baseline.py <册…>；已有结果的册跳过。"""
import json, os, subprocess, sys, shutil
from pathlib import Path

WS = Path(os.environ.get("GUJI_WORKSPACE") or "/home/user/988g89tszv-han-shu-wen-yuan-ge")
OUT = Path(os.environ.get("P1_BASE_OUT", "/home/user/work/p1base"))
GJ = "/home/user/gj.sh"


def main_label(v: str) -> str:
    r = subprocess.run([GJ, "products", "pack", "list", v], capture_output=True, text=True)
    for ln in r.stdout.splitlines():
        if ln.startswith("★"):
            return ln.split("\t")[0].split("/")[-1].replace("★ ", "").strip()
    return ""


def local_label(v: str) -> str:
    try:
        return json.loads((WS / "products" / v / ".pack.json").read_text(encoding="utf-8")).get("label", "")
    except (OSError, ValueError):
        return ""


def one(v: str) -> None:
    f = OUT / f"{v}.json"
    if f.exists():
        return
    from guji_manager import seg_audit as SA, seg_check
    lab = os.environ.get("P1_LABEL") or main_label(v)       # P1_LABEL＝量重放后的包（输出目录另设 P1_BASE_OUT=…/p1after）
    if lab and local_label(v) != lab:
        shutil.rmtree(WS / "products" / v, ignore_errors=True)
        subprocess.run([GJ, "products", "pack", "fetch", v, "-w", str(WS)] + (["--label", lab] if os.environ.get("P1_LABEL") else []), capture_output=True)
    if not (WS / "data_full" / v).is_dir():
        subprocess.run([GJ, "source", "pull", v, "-w", str(WS)], capture_output=True)
    d = OUT / "work" / v
    seg_check.run([v], d, causes=False, defect=False, ws=WS, allow_incomplete=True, allow_no_image=True)
    rows = SA.read_col_list(d / "列清单.tsv")
    c = SA.common3_counts(rows)
    f.write_text(json.dumps({"vol": v, "main_pack": lab, "local_pack": local_label(v), "cols_listed": c["total"], **c["all"]},
                            ensure_ascii=False), encoding="utf-8")
    shutil.rmtree(d / "montage", ignore_errors=True)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for v in sys.argv[1:]:
        try:
            one(v)
            print("OK", v, flush=True)
        except BaseException as e:  # noqa: BLE001
            print("FAIL", v, type(e).__name__, str(e)[:200], flush=True)

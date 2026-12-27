#!/bin/bash
# 汉书02线：seg-hardgate 检测函数口径证据（后汉书线 12-21 要，P0-E）。用法: hs02_hardgate_record.sh <册…>（两位）
# 数据源：seg-hardgate/cq/<册>.tsv（01–35 汉书01线 12-19/20 扫；36–53 汉书02线 12-21 扫，hs02_cq03_scan.sh）；
# 列尾截字：reports/列尾截字/tail_overrun_all.tsv（比值≥0.4）。在干净 worktree（WT）里跑，写 seg-hardgate/<册>.json。
WT=${WT:-/home/user/hs-wt}
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)" >/dev/null 2>&1
export PYTHONPATH=/home/user/guji-manager GUJI_DATA_HOME=/tmp/gdh2 GUJI_WORKSPACE=$WT GUJI_ACTOR=WYG-汉书02 GUJI_AUTO_ONLINE_LISTS=0
G=/root/.guji/runtimes/manager-0.8.30-16d61891ab0a/bin/guji
cd $WT
for V in "$@"; do
  TSV=seg-hardgate/cq/$V.tsv
  [ -s $TSV ] || { echo "缺 $TSV"; continue; }
  PACK=$($G products pack list $V -w $WT 2>/dev/null | grep '^★' | head -1 | awk '{print $2}' | sed 's#.*/##')
  S=$(python3 - <<PY
import json,glob,re,os
v="$V"
log=f"/home/user/cq03/{v}.log"
if os.path.exists(log):
    m=re.search(r"：(\d+) 格",open(log,encoding="utf-8").read()); print(m.group(1)) if m else print(0)
else:
    n=0
    for f in glob.glob(f"/home/user/988g89tszv-han-shu-wen-yuan-ge/products/{v}/row_segment/p*.json"):
        for c in json.load(open(f))["cells"]["columns"]:
            n+=sum(1 for x in c["cells"] if x["kind"] in ("char","jiazhu_a","jiazhu_b","jiazhu_solo"))
    print(n)
PY
)
  H=$(awk -F'\t' 'NR>1 && $12+0>=0.5' $TSV | wc -l)
  T=$(awk -F'\t' -v v=$V 'NR>1 && $1==v && $8+0>=0.4' reports/列尾截字/tail_overrun_all.tsv | wc -l)
  O=0; [ "$V" = "18" ] && O=1
  NOTE="cut-gate 全册扫描（cellq_v1，--min 0.3；01–35 汉书01线 12-19/20 扫、36–53 汉书02线 12-21 扫，对象 main 包）：≥0.5 的格 $H 个，出页一律排除。列首尾截字（tail_overrun 判据，比值≥0.4）本册命中 $T 列$( [ "$T" -gt 0 ] && echo "，已逐列看图钉修落册（汉书02线 12-20，见 ai-team 汉书补扫结果-G3-G6 第五节）" )。扫描格数＝${V} 册 char／夹注格（01–35 按产物格数计）。"
  [ "$V" = "18" ] && NOTE="$NOTE 未处置：18:67:6 手钉把「敖」和半个「會」夹在一格，待补格重钉（P1 整册重放后 end_overrun 旗复核）。"
  $G seg hardgate $V --record-detectors --pack "$PACK" --cq-scanned $S --cq-min 0.3 --cq-hits $H --detector cut_gate_cq=$S/$H/$H --detector tail_overrun=all/$T/$T --open-hits $O --look-note "$NOTE" --by WYG-汉书02线 -w $WT 2>&1 | tail -1 | cut -c1-200
done

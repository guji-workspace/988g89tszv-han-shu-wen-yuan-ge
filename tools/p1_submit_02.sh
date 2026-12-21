#!/bin/bash
# P1 整册重放交单（汉书02线，12-21 预备；规划线「下一步计划」步 2）。一册一条命令：
#   tools/p1_submit.sh <册> [--go] [--from <步>] [--pilot]
# 缺省只演练（打印将执行的动作与交单命令，不写库、不交单）；--go 才真做：
#   1. 前置检查：生效配置里组钉是 wenyuange@25（否则拒；基础配置整书共用，升组由规划线／复盘线一次统一改，
#      确要本线改设 P1_ALLOW_GROUP_BUMP=1，会把基础配置 groups.config 改成 @25 并 db sync --only 推）、
#      config lint L1/L3 零命中、本册 main 包标签记入账本（重放前数字，P1 后对照）；
#   2. 册 yaml 的 cv_version 改成 ${CV_NUM:-0.12.0}，db sync --only 推这一个文件；
#   3. job submit --kind rerun --pages all --no-base-check（整册，默认从最早过期步起；--from 可指定），
#      带 --cv ${CV:-v0.12.0} --manager-min ${MGR_MIN:-0.8.47}，change 名 p1-<册>（试点 --pilot 记 p1pilot-<册>）；
#   4. 单号追加到 经验/批量单号.tsv（册 TAB submit-p1 TAB 单号 TAB 时间）。
# 之后（人跑，脚本不替你过闸）：job work/等执行机 → roundcheck（--rc-pack <结果 pack 标签> --rc-main main --pages all）→
#   三项闸（gate 过／放行→待审 0／人裁掉格 0）→ tools/hs_land.sh <册> <包标签> "P1 整册重放 v0.12.0@25"（land 一律 --no-publish）。
# 冻结期内不交 1–5 页零散单；本脚本只交整册。试点册：汉书 45(02线)、06、03。
set -e
V=$1; shift || { echo "用法: $0 <册两位> [--go] [--from 步] [--pilot]"; exit 2; }
GO=0; FROM=""; TAG="p1"
while [ $# -gt 0 ]; do case "$1" in --go) GO=1;; --from) FROM="--from $2"; shift;; --pilot) TAG="p1pilot";; esac; shift; done
CV=${CV:-v0.12.1}; CV_NUM=${CV_NUM:-0.12.1}; MGR_MIN=${MGR_MIN:-0.8.47}
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
G=/home/user/gj.sh
D=${GUJI_DATA_HOME:-/tmp/gdh5}/main/988g89tszv
export GUJI_WORKSPACE=$PWD
[ -f $D/books/$V.yaml ] || { echo "没有 $D/books/$V.yaml（先 guji db pull --vol $V）"; exit 2; }
MAIN=$($G products pack list $V -w . 2>/dev/null | grep '^★' | cut -f1 | sed 's#.*/##; s#^★ *##')
GRP=$(grep -E '^groups:' $D/config/book_defaults.yaml | grep -o 'wenyuange@[0-9]*' | head -1)
echo "册 $V  main 包 $MAIN  组钉 ${GRP:-无}  → cv $CV / manager≥$MGR_MIN / 组 wenyuange@25"
LINT=$($G config lint $V -w . --rules L1,L3,L4 2>&1 | grep -E '^\| L[13] ' | awk -F'|' '{print $4}' | tr -d ' ' | tr '\n' ',')
echo "config lint L1,L3 命中册数（0,0 才算净）：$LINT"
CMD="$G job submit --kind rerun --book $V --book-id 988g89tszv --ws-repo guji-workspace/988g89tszv-han-shu-wen-yuan-ge --cv $CV --pipeline guji_default --manager-min $MGR_MIN --pages all --no-base-check $FROM --change $TAG-$V --why \"P1 整册重放 汉书$V（cv $CV＋wenyuange@25，汉书02线）\""
echo "交单命令：$CMD"
if [ $GO != 1 ]; then echo "（演练：没写库、没交单；加 --go 真做）"; exit 0; fi
if [ "$GRP" != "wenyuange@25" ]; then
  if [ -n "$P1_ALLOW_GROUP_BUMP" ]; then
    sed -i -E 's/(groups:[[:space:]]*\{config:[[:space:]]*)wenyuange@[0-9]+/\1wenyuange@25/' $D/config/book_defaults.yaml
    $G db sync -w . --only config/book_defaults.yaml | tail -1
  else echo "✗ 组钉不是 wenyuange@25（${GRP}）：等规划线／复盘线统一改基础配置，或设 P1_ALLOW_GROUP_BUMP=1"; exit 3; fi
fi
python3 tools/p1_strip_yaml_02.py $D/books/$V.yaml
LINT=$($G config lint $V -w . --rules L1,L3 2>&1 | grep -E '^\| L[13] ' | awk -F'|' '{print $4}' | tr -d ' ' | tr '\n' ',')
case "$LINT" in 0,0,*|0,0) ;; *) echo "✗ config lint L1/L3 有命中，先清（guji config lint $V）"; exit 3;; esac
printf '%s\tp1-before-main\t%s\t%s\n' $V "$MAIN" "$(date -u +%FT%TZ)" >> 经验/批量单号.tsv
if grep -q '^cv_version:' $D/books/$V.yaml; then sed -i -E "s/^cv_version:.*/cv_version: \"$CV_NUM\"          # P1 12-21 随整册重放（汉书02线）/" $D/books/$V.yaml
else printf '\ncv_version: "%s"          # P1 12-21 随整册重放（汉书02线）\n' $CV_NUM >> $D/books/$V.yaml; fi
$G db sync -w . --only books/$V.yaml | tail -1
OUT=$(eval $CMD 2>&1); echo "$OUT" | tail -5
J=$(echo "$OUT" | grep -oE '#?[0-9]{5,}' | head -1 | tr -d '#')
printf '%s\tsubmit-p1\t%s\t%s\n' $V "$J" "$(date -u +%FT%TZ)" >> 经验/批量单号.tsv
echo "已交单 #$J；记入 经验/批量单号.tsv。下一步：等执行机出包 → roundcheck → 三项闸 → hs_land.sh"

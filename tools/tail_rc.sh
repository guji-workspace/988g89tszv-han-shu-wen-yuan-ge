#!/bin/bash
# 用法 tail_rc.sh <册>：对最近一张 rerun-tailpin 单的结果包提交页级 roundcheck
cd ${WSDIR:-/home/user/988g89tszv-han-shu-wen-yuan-ge}
export GUJI_ACTOR=WYG-汉书02 GUJI_JOBS_WHO=WYG GUJI_WORKSPACE=$PWD GUJI_AUTO_ONLINE_LISTS=0
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)" >/dev/null 2>&1
V=$1
J=$(awk -F'\t' -v v=$V '$1==v&&$2=="rerun-tailpin"{j=$3}END{print j}' 经验/批量单号.tsv)
T=$(/root/bin/gj guji job show $J 2>&1)
PK=$(echo "$T" | grep '结果 pack' | tail -1 | awk '{print $3}')
P=$(echo "$T" | grep -m1 -o '"pages": "[^"]*"' | grep -o '[0-9][0-9,]*')
echo "$V job=$J pages=$P pack=$PK"
[ -n "$PK" ] && /home/user/988g89tszv-han-shu-wen-yuan-ge/tools/c5_rc_submit.sh $V "$P" $PK

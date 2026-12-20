#!/bin/bash
# 用法 n3653_rc.sh <册>：取 n3653 重放单结果包，提交页级 roundcheck
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
export GUJI_ACTOR=WYG-汉书02 GUJI_JOBS_WHO=WYG GUJI_WORKSPACE=$PWD GUJI_AUTO_ONLINE_LISTS=0
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)" >/dev/null 2>&1
V=$1
J=$(awk -F'\t' -v v=$V '$1==v&&$2=="rerun-n3653-near"{j=$3}END{print j}' 经验/批量单号.tsv)
PK=$(/root/bin/gj guji job show $J 2>&1 | grep '结果 pack' | tail -1 | awk '{print $3}')
P=$(grep -E "^\| $V \|" reports/形近字/n3653-1220/README.md | grep -o '`[0-9,]*`' | tr -d '`')
[ -n "$EXCL" ] && P=$(echo "$P" | tr ',' '\n' | grep -vxE "$EXCL" | paste -sd,)
echo "$V job=$J pack=$PK"
[ -n "$PK" ] && CV=v0.11.29 tools/c5_rc_submit.sh $V "$P" $PK

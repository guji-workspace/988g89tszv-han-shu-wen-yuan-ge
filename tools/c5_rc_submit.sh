#!/bin/bash
# 用法 c5_rc_submit.sh <册> <页> <结果pack标签>   C5 钉修页级 roundcheck
cd ${WSDIR:-/home/user/988g89tszv-han-shu-wen-yuan-ge}
export GUJI_ACTOR=WYG-汉书02 GUJI_JOBS_WHO=WYG GUJI_WORKSPACE=$PWD GUJI_AUTO_ONLINE_LISTS=0
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)" >/dev/null 2>&1
OUT=$(/root/bin/gj guji job submit --kind roundcheck --book $1 --book-id ${BID:-988g89tszv} --cv ${CV:-v0.11.29} --ws-repo ${WSREPO:-guji-workspace/988g89tszv-han-shu-wen-yuan-ge} --pipeline guji_default --rc-pack $3 --rc-main main --pages $2 --rc-body --manager-min 0.8.24 --why "页级验收 $1:$2" 2>&1)
J=$(echo "$OUT" | grep -o "已排队 #[0-9]*" | grep -o "[0-9]*")
echo "$1 p$2 rc=$J"; [ -n "$J" ] && printf "$1\troundcheck-pinC5\t$J\t$(date -u +%FT%TZ)\n" >> 经验/批量单号.tsv || echo "$OUT" | tail -3

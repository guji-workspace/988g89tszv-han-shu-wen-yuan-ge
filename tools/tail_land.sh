#!/bin/bash
# 用法 tail_land.sh <册…>：对各册最近 rerun-tailpin 单的结果包落册（--no-publish）。先确认轮检过
cd ${WSDIR:-/home/user/988g89tszv-han-shu-wen-yuan-ge}
export GUJI_ACTOR=WYG-汉书02 GUJI_JOBS_WHO=WYG GUJI_WORKSPACE=$PWD GUJI_AUTO_ONLINE_LISTS=0
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)" >/dev/null 2>&1
for V in "$@"; do
  J=$(awk -F'\t' -v v=$V '$1==v&&$2=="rerun-tailpin"{j=$3}END{print j}' 经验/批量单号.tsv)
  PK=$(/root/bin/gj guji job show $J 2>&1 | grep '结果 pack' | tail -1 | awk '{print $3}')
  echo "== $V $J $PK"
  /home/user/988g89tszv-han-shu-wen-yuan-ge/tools/c5_land.sh $V $PK "列首尾截字钉修页级重放" 2>&1 | tail -2 | cut -c1-160
  printf "$V\tlanded-tailpin-no-publish\t-\t$(date -u +%FT%TZ)\n" >> 经验/批量单号.tsv
done

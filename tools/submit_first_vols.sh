#!/bin/bash
# 汉书02线：册首跑单（全页，不写 from/to/base），用法 submit_first_vols.sh 37 38 ...
cd /home/user/988g89tszv-han-shu-wen-yuan-ge; export GUJI_ACTOR=WYG-汉书02
for v in "$@"; do
  OUT=$(/root/bin/gj guji job submit --kind rerun --book $v --book-id 988g89tszv --cv v0.11.29 --pipeline guji_default --pages all --no-base-check --manager-min 0.8.24 --change first-$v-1219 --why "册$v 首跑（cv0.11.29＋册层 @24 键，汉书02线）" 2>&1)
  N=$(echo "$OUT"|grep -o '#[0-9]\+'|head -1|tr -d '#'); echo "$v $N"
  printf "%s\tfirst-full\t%s\t%s\n" $v $N "$(date -u +%FT%TZ)" >> 经验/批量单号.tsv
done

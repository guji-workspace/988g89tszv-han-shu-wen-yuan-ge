#!/bin/bash
# 汉书02线：册首跑探测单（头→border_detect 全页），用法 submit_probe_vols.sh 37 38 ...
cd /home/user/988g89tszv-han-shu-wen-yuan-ge; export GUJI_ACTOR=WYG-汉书02
for v in "$@"; do
  OUT=$(/root/bin/gj guji job submit --kind rerun --book $v --book-id 988g89tszv --cv v0.11.29 --pipeline guji_default --to border_detect --pages all --no-base-check --manager-min 0.8.24 --change probe-$v-1219 --why "册$v 首跑探测：头→border_detect 全页（页型探测用，汉书02线）" 2>&1)
  N=$(echo "$OUT"|grep -o '#[0-9]\+'|head -1|tr -d '#'); echo "$v $N"
  printf "%s\tfirst-probe\t%s\t%s\n" $v $N "$(date -u +%FT%TZ)" >> 经验/批量单号.tsv
done

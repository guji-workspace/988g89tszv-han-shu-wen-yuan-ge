#!/bin/bash
# 汉书01线：用三国志线 banxin_scan.py 扫 01–35 册 P1 包（标签取 整页0格-汉书01-按册.tsv）；本机产物标签一致就直接用，否则 fetch 只解两步，扫完删
T=/home/user/ai-team/全书整理/二十四史/切分分析-P1新包-2026-12-22
BK=/home/user/988g89tszv-han-shu-wen-yuan-ge
OUT=/tmp/bx_out; mkdir -p $OUT
tail -n +2 $T/整页0格-汉书01-按册.tsv | cut -f1,2 | while IFS=$'\t' read v lab; do
  [ -s $OUT/$v.tsv ] && continue
  loc=$(python3 -c "import json;print(json.load(open('$BK/products/$v/.pack.json')).get('label',''))" 2>/dev/null)
  if [ "$loc" = "$lab" ]; then root=$BK/products/$v; fetched=0
  else
    rm -rf /tmp/bx/$v; mkdir -p /tmp/bx
    /home/user/gjoff.sh products pack fetch $v -w /tmp/off/ws --label $lab --steps border_detect,row_segment --to /tmp/bx >/dev/null 2>&1
    root=/tmp/bx/$v; fetched=1
  fi
  python3 $T/banxin_scan.py $root --img $BK/data_full/$v --out $OUT/$v.tsv > $OUT/$v.log 2>&1
  echo "$v $lab $fetched $(tail -1 $OUT/$v.log)" >> $OUT/summary.txt
  [ $fetched = 1 ] && rm -rf /tmp/bx/$v
done
echo DONE >> $OUT/summary.txt

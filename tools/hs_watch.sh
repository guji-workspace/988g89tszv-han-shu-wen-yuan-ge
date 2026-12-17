#!/bin/bash
# 循环：页级单 succeeded 且还没提轮检的册自动提轮检；输出状态到 stdout
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
while true; do
  grep -P "\tpgD-submit\t" 经验/批量单号.tsv | while IFS=$'\t' read V K J T; do
    grep -qP "^$V\troundcheck-pgD\t" 经验/批量单号.tsv && continue
    S=$(/home/user/gj.sh job show $J 2>&1 | head -1)
    case "$S" in
      "✓"*) echo "$(date -u +%T) $V #$J succeeded → 提轮检"
            OUT=$(tools/hs_round.sh $V $J 2>&1); echo "$OUT" | tail -1
            N=$(echo "$OUT" | grep -o '已排队 #[0-9]\+' | grep -o '[0-9]\+')
            if [ -n "$N" ]; then printf "%s\troundcheck-pgD\t%s\t%s\n" $V $N "$(date -u +%FT%TZ)" >> 经验/批量单号.tsv; fi;;
      "✗"*) grep -qP "^$V\tfailed-pgD\t$J" 经验/批量单号.tsv || { echo "$(date -u +%T) $V #$J FAILED"; printf "%s\tfailed-pgD\t%s\t%s\n" $V $J "$(date -u +%FT%TZ)" >> 经验/批量单号.tsv; };;
    esac
  done
  sleep 180
done

#!/bin/bash
# 汉书02线 P1 轮检交单：p1_rc_submit_02.sh <册> <结果pack标签> [allow.tsv]
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
V=$1; PK=$2; AL=${3:+--rc-allow $3}
OUT=$(/home/user/gj.sh job submit --kind roundcheck --book $V --book-id 988g89tszv --cv v0.12.11 --ws-repo guji-workspace/988g89tszv-han-shu-wen-yuan-ge --pipeline guji_default --rc-pack $PK --rc-main main --pages all --rc-body $AL --manager-min 0.8.63 --why "P1 汉书$V 整册轮检复交（cv v0.12.11 筛查，包仍 v0.12.3@25）" 2>&1)
J=$(echo "$OUT" | grep -o "已排队 #[0-9]*" | grep -o "[0-9]*")
echo "$V rc=$J"; [ -n "$J" ] && printf "$V\tp1-roundcheck\t$J\t$(date -u +%FT%TZ)\n" >> 经验/批量单号.tsv || echo "$OUT" | tail -3

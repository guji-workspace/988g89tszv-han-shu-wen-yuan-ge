#!/bin/bash
# 汉书02线：首跑出包后收轮检查。用法 first_rc.sh <册> <首跑单号>  → 打印收轮检查摘要行；单号写进账本 first-rc
V=$1; J=$2; cd /home/user/988g89tszv-han-shu-wen-yuan-ge; export GUJI_ACTOR=WYG-汉书02
L=$(/root/bin/gj guji job show $J 2>&1 | grep "结果 pack" | tail -1 | awk '{print $3}')
OUT=$(/root/bin/gj guji job submit --kind roundcheck --book $V --book-id 988g89tszv --cv v0.11.29 --ws-repo guji-workspace/988g89tszv-han-shu-wen-yuan-ge --pipeline guji_default --rc-pack $L --rc-body --manager-min 0.8.24 --why "册$V 首跑收轮检查（汉书02线）" 2>&1)
N=$(echo "$OUT"|grep -o '#[0-9]\+'|head -1|tr -d '#'); printf "%s\tfirst-rc\t%s\t%s\n" $V $N "$(date -u +%FT%TZ)" >> 经验/批量单号.tsv
for i in $(seq 1 60); do s=$(/root/bin/gj guji job show $N 2>&1 | sed -n 1p | cut -c1-3); [ "$s" = "✓ #" ] || [ "$s" = "✗ #" ] && break; sleep 10; done
echo "$V $L rc#$N"; /root/bin/gj guji job show $N 2>&1 | grep -E "info +run +收轮检查" | head -1 | cut -c1-600

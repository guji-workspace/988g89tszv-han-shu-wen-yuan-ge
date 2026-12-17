#!/bin/bash
# 用法：tools/hs_hold.sh <册> <轮检单号>  → 看 hold 原因：门判据、翻转格、框位移、premain 列
V=$1; J=$2; cd /home/user/988g89tszv-han-shu-wen-yuan-ge
python3 tools/hs_gate.py $V $J
/home/user/gj.sh job show $J 2>&1 | grep -A1 "check seg_premain" | tail -1 | sed 's/\\t/ /g;s/\\n/\n/g' | cut -c1-300
PK=$(/home/user/gj.sh job show $J 2>&1 | head -1 | grep -o '收轮检查 [^ ]*' | awk '{print $2}')
rm -rf /tmp/n$V /tmp/m$V
/home/user/gj.sh products pack fetch $V -w . --label $PK --to /tmp/n$V 2>&1 | tail -1
/home/user/gj.sh products pack fetch $V -w . --to /tmp/m$V 2>&1 | tail -1
python3 tools/hs_diffcells.py $V /tmp/m$V /tmp/n$V

#!/bin/bash
# 用法：tools/hs_round.sh <册> <页级单号>  → 提 roundcheck（包=该单结果 pack，main=★），单号记 经验/批量单号.tsv
V=$1; J=$2; cd /home/user/988g89tszv-han-shu-wen-yuan-ge
PK=$(/home/user/gj.sh job show $J 2>&1 | grep "结果 pack" | tail -1 | awk '{print $3}')
MN=$(/home/user/gj.sh products pack list $V -w . 2>&1 | grep "^★" | awk '{print $2}' | sed 's|.*/||')
echo "pack=$PK main=$MN"
OUT=$(/home/user/gj.sh job submit --kind roundcheck --book $V --book-id 988g89tszv --cv v0.11.29 --rc-pack "$PK" --rc-main "$MN" --pages all --no-base-check --note "批D页级 收轮检查 #$J" 2>&1)
echo "$OUT" | tail -3
N=$(echo "$OUT" | grep -o '已排队 #[0-9]\+' | grep -o '[0-9]\+')
[ -n "$N" ] && printf "%s\troundcheck\t%s\t%s\n" $V $N "$(date -u +%FT%TZ)" >> 经验/批量单号.tsv

#!/bin/bash
# 用法：tools/p1_round.sh <册> <整册单号>  P1 收轮检查：包＝该单结果 pack，main＝★；单号记 经验/批量单号.tsv（汉书01线 12-21）
V=$1; J=$2; cd /home/user/988g89tszv-han-shu-wen-yuan-ge
PK=$(/home/user/gj.sh job show $J 2>&1 | grep "结果 pack" | tail -1 | awk '{print $3}')
MN=$(/home/user/gj.sh products pack list $V -w . 2>&1 | grep "^★" | awk '{print $2}' | sed 's|.*/||')
echo "pack=$PK main=$MN"
OUT=$(/home/user/gj.sh job submit --kind roundcheck --book $V --book-id 988g89tszv --cv ${CV:-1738fee7b172b90994e590d34db9a9e564b5} --manager-min ${MGR_MIN:-0.8.47} --rc-pack "$PK" --rc-main "$MN" --pages all --no-base-check --note "P1 整册 收轮检查 #$J" 2>&1)
echo "$OUT" | tail -3
N=$(echo "$OUT" | grep -o '已排队 #[0-9]\+' | grep -o '[0-9]\+')
[ -n "$N" ] && printf "%s\troundcheck\t%s\t%s\n" $V $N "$(date -u +%FT%TZ)" >> 经验/批量单号.tsv

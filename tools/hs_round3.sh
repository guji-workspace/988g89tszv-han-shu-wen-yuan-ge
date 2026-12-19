#!/bin/bash
# 用法：tools/hs_round3.sh <册> <重放单号>  边线 hline_hints 页级包轮检（--pages=候选页，对 main，cv v0.11.29）
V=$1; J=$2; cd /home/user/988g89tszv-han-shu-wen-yuan-ge
export GUJI_WORKSPACE=$PWD GUJI_ACTOR=WYG-汉书01 GUJI_JOBS_WHO=WYG GUJI_AUTO_ONLINE_LISTS=0
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export 2>/dev/null)"
PK=$(/home/user/gj.sh job show $J 2>/dev/null | grep "结果 pack" | tail -1 | awk '{print $3}')
[ -z "$PK" ] && { echo "$V: 无 pack"; exit 1; }
P=$(python3 -c "import json;print(','.join(str(x[0]) for x in json.load(open('/home/user/edge_out/filtered.json'))['$V']))")
OUT=$(/home/user/gj.sh job submit --kind roundcheck --book $V --book-id 988g89tszv --cv v0.11.29 --rc-pack "$PK" --rc-main main --pages $P --no-base-check --note "边线 hline_hints 页级 收轮检查 #$J" 2>&1)
N=$(echo "$OUT" | grep -o '已排队 #[0-9]\+' | grep -o '[0-9]\+')
echo "$V pack=$PK -> ${N:-FAIL $(echo "$OUT"|tail -2)}"
[ -n "$N" ] && printf "%s\troundcheck-edge\t%s\t%s\n" $V $N "$(date -u +%FT%TZ)" >> 经验/批量单号.tsv

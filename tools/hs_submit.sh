#!/bin/bash
# 用法：tools/hs_submit.sh <册>  → 提页级重放单（row_segment 起，页=检测器并集），单号追加到 经验/批量单号.tsv
V=$1; cd /home/user/988g89tszv-han-shu-wen-yuan-ge
P=${PAGES_OVERRIDE:-$(python3 tools/hs_pages.py $V)}
OUT=$(/home/user/gj.sh job submit --kind rerun --book $V --book-id 988g89tszv --cv v0.11.29 --pipeline guji_default --from row_segment --pages $P --base main --no-base-check --env GUJI_CORPUS_DRIFT=warn --change pgD-$V-1217 --why "批D页级重放" --note "批D页级重放 v0.11.29 开关表(patch_line/roster_title_dp/no_table)" 2>&1)
echo "$OUT" | tail -4
N=$(echo "$OUT" | grep -o '#[0-9]\+' | head -1 | tr -d '#')
[ -n "$N" ] && printf "%s\tpgD-submit\t%s\t%s\n" $V $N "$(date -u +%FT%TZ)" >> 经验/批量单号.tsv

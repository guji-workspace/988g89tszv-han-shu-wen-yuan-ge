#!/bin/bash
# 用法：tools/hs_p2.sh <册…>  汉书01线：p2 压印题名注行错相修复（cv 分支 wyg/v0.11.29-p2fix）页级重放，单号记账本
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
export GUJI_WORKSPACE=$PWD GUJI_ACTOR=WYG-汉书01 GUJI_JOBS_WHO=WYG GUJI_AUTO_ONLINE_LISTS=0
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export 2>/dev/null)"
for V in "$@"; do
  OUT=$(/home/user/gj.sh job submit --kind rerun --book $V --book-id 988g89tszv --cv wyg/v0.11.29-p2fix --pipeline guji_default --from row_segment --pages 2 --base main --no-base-check --env GUJI_CORPUS_DRIFT=warn --change p2fix-$V --why "汉书01线 p2 压印题名注行错相修复(p2fix)" --note "p2 roster_title_dp 注行错相修复页级重放 cv分支 wyg/v0.11.29-p2fix" 2>&1)
  N=$(echo "$OUT" | grep -o '已排队 #[0-9]\+' | grep -o '[0-9]\+')
  echo "$V -> ${N:-FAIL: $(echo "$OUT" | tail -2)}"
  [ -n "$N" ] && printf "%s\trerun-p2fix\t%s\t%s\n" $V $N "$(date -u +%FT%TZ)" >> 经验/批量单号.tsv
done

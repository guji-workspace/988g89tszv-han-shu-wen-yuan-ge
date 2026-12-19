#!/bin/bash
# 用法：tools/hs_yy_submit.sh <页表.json> <标签> <册…>  人裁入库后页级重放（from char_decide）
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
export GUJI_WORKSPACE=$PWD GUJI_ACTOR=WYG-汉书01 GUJI_JOBS_WHO=WYG GUJI_AUTO_ONLINE_LISTS=0
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export 2>/dev/null)"
J=$1; TAG=$2; shift 2
for V in "$@"; do
  P=$(python3 -c "import json;print(','.join(map(str,json.load(open('$J'))['$V'])))")
  OUT=$(/home/user/gj.sh job submit --kind rerun --book $V --book-id 988g89tszv --cv v0.11.29 --pipeline guji_default --from char_decide --pages $P --base main --no-base-check --env GUJI_CORPUS_DRIFT=warn --change $TAG-$V --why "汉书01线 少见字／冇有人裁入库后页级重放" --note "$TAG" 2>&1)
  N=$(echo "$OUT" | grep -o '已排队 #[0-9]\+' | grep -o '[0-9]\+')
  echo "$V pages=$P -> ${N:-FAIL: $(echo "$OUT" | tail -2)}"
  [ -n "$N" ] && printf "%s\trerun-%s\t%s\t%s\n" $V $TAG $N "$(date -u +%FT%TZ)" >> 经验/批量单号.tsv
done

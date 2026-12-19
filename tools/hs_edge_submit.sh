#!/bin/bash
# 用法：tools/hs_edge_submit.sh <册…>  页首/页末边线 hline_hints 页级重放（from border_detect，页取 /home/user/edge_out/filtered.json）
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
export GUJI_WORKSPACE=$PWD GUJI_ACTOR=WYG-汉书01 GUJI_JOBS_WHO=WYG GUJI_AUTO_ONLINE_LISTS=0
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export 2>/dev/null)"
for V in "$@"; do
  P=$(python3 -c "import json;print(','.join(str(x[0]) for x in json.load(open('/home/user/edge_out/filtered.json'))['$V']))")
  OUT=$(/home/user/gj.sh job submit --kind rerun --book $V --book-id 988g89tszv --cv v0.11.29 --pipeline guji_default --from border_detect --pages $P --base main --no-base-check --env GUJI_CORPUS_DRIFT=warn --change edge-$V --why "汉书01线 页首页末边线 hline_hints 页级重放" --note "hs_edgescan 候选页 hline_hints" 2>&1)
  N=$(echo "$OUT" | grep -o '已排队 #[0-9]\+' | grep -o '[0-9]\+')
  echo "$V pages=$P -> ${N:-FAIL: $(echo "$OUT" | tail -2)}"
  [ -n "$N" ] && printf "%s\trerun-edge\t%s\t%s\n" $V $N "$(date -u +%FT%TZ)" >> 经验/批量单号.tsv
done

#!/bin/bash
# 汉书02线：列首尾截字钉修页级重放。用法 tail_submit.sh "<册>:<页,页>" …
BID=${BID:-988g89tszv}; WSREPO=${WSREPO:-guji-workspace/988g89tszv-han-shu-wen-yuan-ge}; WSDIR=${WSDIR:-/home/user/988g89tszv-han-shu-wen-yuan-ge}
cd $WSDIR
export GUJI_ACTOR=WYG-汉书02 GUJI_JOBS_WHO=WYG GUJI_WORKSPACE=$PWD GUJI_AUTO_ONLINE_LISTS=0
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)" >/dev/null 2>&1
/root/bin/gj guji db sync -w . --no-glyph --no-admit >/dev/null 2>&1; /root/bin/gj guji db status -w . 2>&1 | grep -q "\"unpushed\": \[\]" || { echo "有未推钉子，先处理"; exit 1; }
for a in "$@"; do V=${a%%:*}; P=${a##*:}
  OUT=$(/root/bin/gj guji job submit --kind rerun --book $V --book-id $BID --ws-repo $WSREPO --cv v0.11.29 --manager-min 0.8.24 --from row_segment --pages "$P" --base main --no-base-check --env GUJI_CORPUS_DRIFT=warn --change wyg-tail-pin --why "列首尾截字钉修（框外连续墨）" 2>&1)
  J=$(echo "$OUT" | grep -o "已排队 #[0-9]*" | grep -o "[0-9]*"); echo "$V p$P rerun=$J"
  [ -n "$J" ] && printf "$V\trerun-tailpin\t$J\t$(date -u +%FT%TZ)\n" >> 经验/批量单号.tsv || echo "$OUT" | tail -3
done

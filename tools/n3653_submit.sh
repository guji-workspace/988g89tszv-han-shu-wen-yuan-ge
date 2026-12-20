#!/bin/bash
# 汉书02线：形近字多数票 R-hs-n3653-near-1220 页级 char_decide 重放。用法 [EXCL='13|20'] n3653_submit.sh <册…>（EXCL 剔页）（页表取 reports/形近字/n3653-1220/README.md）
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
export GUJI_ACTOR=WYG-汉书02 GUJI_JOBS_WHO=WYG GUJI_WORKSPACE=$PWD GUJI_AUTO_ONLINE_LISTS=0
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)" >/dev/null 2>&1
for V in "$@"; do
  P=$(grep -E "^\| $V \|" reports/形近字/n3653-1220/README.md | grep -o '`[0-9,]*`' | tr -d '`')
  [ -n "$EXCL" ] && P=$(echo "$P" | tr ',' '\n' | grep -vxE "$EXCL" | paste -sd,)
  OUT=$(/root/bin/gj guji job submit --kind rerun --book $V --book-id 988g89tszv --ws-repo guji-workspace/988g89tszv-han-shu-wen-yuan-ge --cv v0.11.29 --pipeline guji_default --manager-min 0.8.24 --from char_decide --pages "$P" --base main --no-base-check --env GUJI_CORPUS_DRIFT=warn --change 'n3653-near-majority' --why '形近字多数票 R-hs-n3653-near-1220 895 条放行 confirm 重放' --note 'R-hs-n3653-near-1220' 2>&1)
  J=$(echo "$OUT" | grep -o "已排队 #[0-9]*" | grep -o "[0-9]*")
  echo "$V rerun=$J"; [ -n "$J" ] && printf "$V\trerun-n3653-near\t$J\t$(date -u +%FT%TZ)\n" >> 经验/批量单号.tsv || echo "$OUT" | tail -4
done

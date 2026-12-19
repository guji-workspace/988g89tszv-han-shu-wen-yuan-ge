#!/bin/bash
# 少见字 char_card 页数据准备：读 reports/少见字备料/待出页-1219.tsv（格号 ref top detail），取★main 包＋原图＋字体，cell_shrink 裁图到 ${CROPS:-/tmp/rare_crops}
# 用法：tools/rare_page.sh   产物：${CROPS:-/tmp/rare_crops}/*.png、/tmp/rare_items.jsonl
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
export GUJI_WORKSPACE=$PWD GUJI_ACTOR=WYG-汉书01 GUJI_JOBS_WHO=WYG GUJI_AUTO_ONLINE_LISTS=0
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export 2>/dev/null)"
G=/home/user/gj.sh
IDS=${IDS:-reports/少见字备料/待出页-1219.tsv}
VOLS=$(tail -n +2 $IDS | cut -f1 | cut -d: -f1 | sort -u)
for V in $VOLS; do
  echo "== $V $(date +%T)"
  rm -rf products/$V
  $G products pack fetch $V -w . 2>&1 | tail -n 1
  [ -d /tmp/img$V ] || $G source pull $V -w . --to /tmp/img$V 2>&1 | tail -n 1
done
$G font fetch -w . 2>&1 | tail -n 1
tail -n +2 $IDS | cut -f1 > ${CROPS:-/tmp/rare_crops}.ids
mkdir -p ${CROPS:-/tmp/rare_crops}
$G review-pages crop --cells ${CROPS:-/tmp/rare_crops}.ids --shrink-dir "$PWD/products/{vol}/cell_shrink" --pack-dir "$PWD/products/{vol}" --pages-dir '/tmp/img{vol}' --page-name '{page}.png' --out ${CROPS:-/tmp/rare_crops} 2>&1 | tail -n 5
echo DONE

#!/bin/bash
# 汉书02线：批D 页级开关受影响页补扫（patch_line,seam_band,no_table）。用法 affected_run.sh <册…>；结果 /home/user/ap_out/<册>.jsonl|.log
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
export GUJI_WORKSPACE=$PWD GUJI_PRODUCTS_DIR=$PWD/products GUJI_CACHE_DIR=/home/user/ap_cache
mkdir -p /home/user/ap_cache /home/user/ap_out
for V in "$@"; do
  /root/.guji/runtimes/manager-0.8.29-cee10af0548b/bin/python /home/user/open-guji/cv-0.11.29/scripts/affected_pages.py $V --items seam_band,patch_line,no_table --jsonl /home/user/ap_out/$V.jsonl --why hs02-1219 --out /home/user/ap_out/$V.json > /home/user/ap_out/$V.log 2>&1
  echo "$V done $(date -u +%T)" >> /home/user/ap_out/summary.log
done

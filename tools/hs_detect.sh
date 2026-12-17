#!/bin/bash
# 用法：tools/hs_detect.sh <册>   汉书01线 批D 检测器（patch_line,no_table,roster），读 ★ main 包
set -e
V=$1
W=/home/user/988g89tszv-han-shu-wen-yuan-ge
cd $W
/home/user/gj.sh products pack fetch $V -w . --force >/dev/null
/home/user/gj.sh source pull $V -w . >/dev/null
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export 2>/dev/null)"
export GUJI_WORKSPACE=$W GUJI_PRODUCTS_DIR=$W/products GUJI_CACHE_DIR=$W/cache
PY=/root/.guji/runtimes/manager-0.8.29-cee10af0548b/bin/python
$PY /home/user/open-guji-cv/scripts/affected_pages.py $V --items patch_line,no_table,roster --out reports/批D检测/hs$V.json --jsonl reports/批D检测/page_switches-hs$V.jsonl --why "affected_pages v1 cv0.11.29 汉书01线"

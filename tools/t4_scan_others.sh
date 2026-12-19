#!/bin/bash
# 汉书02线：对别线的册取 main 包+原图，跑 t4_scan，扫完删产物省盘。用法：t4_scan_others.sh 03 04 ...
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
for v in "$@"; do
  /root/bin/gj guji products pack fetch $v -w . >/dev/null 2>&1
  /root/bin/gj guji source pull $v -w . >/dev/null 2>&1
  python3 tools/t4_scan.py $v
  rm -rf products/$v
done

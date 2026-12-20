#!/bin/bash
# 取 C5 扫描要用的册包（行切分产物）；用法 c5_fetch_scan_vols.sh 01 04 …
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
export GUJI_ACTOR=WYG-汉书02 GUJI_JOBS_WHO=WYG GUJI_WORKSPACE=$PWD GUJI_AUTO_ONLINE_LISTS=0
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)" >/dev/null 2>&1
for v in "$@"; do [ -d products/$v/row_segment ] || timeout 600 /root/bin/gj guji products pack fetch $v -w . 2>&1 | tail -1; done

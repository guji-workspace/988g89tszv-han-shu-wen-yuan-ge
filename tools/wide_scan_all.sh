#!/bin/bash
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)" >/dev/null 2>&1
export GUJI_ACTOR=WYG-汉书02 GUJI_JOBS_WHO=WYG GUJI_WORKSPACE=$PWD GUJI_AUTO_ONLINE_LISTS=0
for V in "$@"; do
  [ -d products/$V ] && had=1 || had=0
  [ $had = 0 ] && /root/bin/gj guji products pack fetch $V -w . >/dev/null 2>&1
  python3 tools/wide_col_scan.py $V >> /home/user/wide_out/summary.log
  [ $had = 0 ] && rm -rf products/$V
done
echo DONE >> /home/user/wide_out/summary.log

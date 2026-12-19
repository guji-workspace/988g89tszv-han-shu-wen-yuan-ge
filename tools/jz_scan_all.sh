#!/bin/bash
# 汉书02线：T3 R1 全册扫（放宽档 JZ_GAPMIN=0.09 JZ_SPANMAX=0.93）。用法 jz_scan_all.sh <册…>；结果 /home/user/jz_out_hs02/<册>.tsv
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)" >/dev/null 2>&1
export GUJI_ACTOR=WYG-汉书02 GUJI_JOBS_WHO=WYG GUJI_WORKSPACE=$PWD GUJI_AUTO_ONLINE_LISTS=0 JZ_GAPMIN=0.09 JZ_SPANMAX=0.93
O=/home/user/jz_out_hs02; mkdir -p $O
for V in "$@"; do
  [ -s $O/$V.tsv ] && continue
  case " 02 05 07 11 12 13 21 28 29 " in *" $V "*) mine=1;; *) mine=0;; esac
  [ -d products/$V ] && had=1 || had=0
  [ $had = 0 ] && /root/bin/gj guji products pack fetch $V -w . >/dev/null 2>&1
  [ -d data_full/$V ] && hd=1 || hd=0
  [ $hd = 0 ] && /root/bin/gj guji source pull $V -w . >/dev/null 2>&1
  python3 tools/jz_boundary_scan.py $V --out $O/$V.tsv 2>&1 | head -n1 >> $O/summary.log
  [ $had = 0 ] && rm -rf products/$V
  [ $hd = 0 ] && rm -rf data_full/$V
done
echo DONE "$@" >> $O/summary.log

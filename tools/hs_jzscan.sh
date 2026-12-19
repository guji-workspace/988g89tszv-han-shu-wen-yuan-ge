#!/bin/bash
# 用法: hs_jzscan.sh <册…>  取包＋原图→扫 T3-R1（jz_boundary_scan.py，后汉书线）→清盘；结果 $JZ_OUT/<册>.tsv
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
eval "$(python3 /home/user/guji-dev-secret/gsecrets.py export)" >/dev/null 2>&1
RT=/root/.guji/runtimes/manager-0.8.29-cee10af0548b
export GUJI_MANAGER_VERSION=0.8.29 PATH=$RT/bin:$PATH GUJI_WORKSPACE=$PWD GUJI_ACTOR=WYG-汉书01 GUJI_JOBS_WHO=WYG GUJI_AUTO_ONLINE_LISTS=0
mkdir -p ${JZ_OUT:-/home/user/jz_out_hs}
for V in "$@"; do
  [ -s ${JZ_OUT:-/home/user/jz_out_hs}/$V.tsv ] && continue
  /home/user/gj.sh products pack fetch $V -w . >/dev/null 2>&1; /home/user/gj.sh source pull $V -w . >/dev/null 2>&1
  $RT/bin/python tools/jz_boundary_scan.py $V --out ${JZ_OUT:-/home/user/jz_out_hs}/$V.tsv | head -n1 >> ${JZ_OUT:-/home/user/jz_out_hs}/summary.log
done
echo DONE "$@" >> ${JZ_OUT:-/home/user/jz_out_hs}/summary.log

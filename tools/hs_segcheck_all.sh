#!/bin/bash
# 全册 seg check（硬闸 seg_open 证据）。用法：hs_segcheck_all.sh OUTDIR
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
OUT=${1:-reports/切分验收抽查-1218/seg-check}
VOLS=$(ls /tmp/cc/packs | tr '\n' ' ')
for V in $VOLS; do
  [ -f $OUT/$V/列清单.tsv ] && continue
  [ -d data_full/$V ] || /home/user/gj.sh source pull $V -w . 2>&1 | tail -1
  echo "== $V $(date +%T)"
  /home/user/gj.sh seg check $V -w . --out $OUT/$V 2>&1 | tail -3
done
echo DONE

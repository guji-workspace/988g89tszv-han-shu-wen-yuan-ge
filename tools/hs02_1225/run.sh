#!/bin/bash
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
export GUJI_DATA_HOME=/tmp/gdh7 GUJI_PRODUCTS_DIR=/tmp/bsprod PYTHONPATH=/home/user/guji-manager
for v in "$@"; do
  rm -rf /tmp/bsprod/*; echo "== $v"
  /home/user/gj.sh products pack fetch $v -w . 2>&1 | tail -1 | cut -c1-120
  /home/user/gj.sh basis-supplement /tmp/bs/$v.tsv -w . -o /tmp/bs/$v.out.tsv 2>&1 | grep "^干跑"
  n=$(awk -F'\t' 'NR>1 && $6!="写"' /tmp/bs/$v.out.tsv | wc -l); echo "非写 $n"
  if [ "$n" = "0" ]; then
    /home/user/gj.sh basis-supplement /tmp/bs/$v.tsv -w . -o /tmp/bs/$v.apply.tsv --apply 2>&1 | grep "^真写\|已写"
    /home/user/gj.sh db sync -w . 2>&1 | tail -1 | cut -c1-100
  else awk -F'\t' 'NR>1 && $6!="写"' /tmp/bs/$v.out.tsv | cut -c1-200; fi
done
rm -rf /tmp/bsprod/*

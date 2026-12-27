#!/bin/bash
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
export GUJI_DATA_SNAPSHOT=0 GUJI_DATA_HOME=/tmp/gdh7 GUJI_PRODUCTS_DIR=/tmp/bsprod PYTHONPATH=/home/user/guji-manager
PY=/root/.guji/runtimes/manager-0.8.97-057889e68fc0/bin/python
for v in "$@"; do
  n=$(wc -l < /tmp/bs/qids$v.txt); echo "== $v ($n)"
  m=$($PY -m guji_manager.datastore.ruling_void --ws 988g89tszv --kind confirm --ids-file /tmp/bs/qids$v.txt --by WYG-汉书02 --reason "补依据文意：重写带上下文引文的补依据（老 AI 事件与字不动）" 2>&1 | grep -A2 decision_void | grep matched | tr -dc 0-9)
  echo "dry matched=$m"; [ "$m" = "$n" ] || { echo "不符，停"; continue; }
  $PY -m guji_manager.datastore.ruling_void --ws 988g89tszv --kind confirm --ids-file /tmp/bs/qids$v.txt --by WYG-汉书02 --reason "补依据文意：重写带上下文引文的补依据（老 AI 事件与字不动）" --apply 2>&1 | grep '"applied"'
  /home/user/gj.sh decision pull 988g89tszv --full >/dev/null 2>&1
  rm -rf /tmp/bsprod/*; /home/user/gj.sh products pack fetch $v -w . 2>&1 | tail -1 | cut -c1-60
  /home/user/gj.sh basis-supplement /tmp/bs/q$v.tsv -w . -o /tmp/bs/q$v.out.tsv 2>&1 | grep "^干跑"
  nn=$(awk -F'\t' 'NR>1 && $6!="写"' /tmp/bs/q$v.out.tsv | wc -l); echo "非写 $nn"
  [ "$nn" = "0" ] && { /home/user/gj.sh basis-supplement /tmp/bs/q$v.tsv -w . -o /tmp/bs/q$v.apply.tsv --apply 2>&1 | grep "^真写"; /home/user/gj.sh db sync -w . 2>&1 | grep -c "~basis"; }
done
rm -rf /tmp/bsprod/*

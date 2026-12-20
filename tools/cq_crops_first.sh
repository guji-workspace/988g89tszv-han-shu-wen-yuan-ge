#!/bin/bash
# 汉书02线：首跑册 cellq 可疑格叠框拼图 → /tmp/cq/<册>_NN.jpg（输入 /tmp/cq/<册>.tsv）
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
export GUJI_ACTOR=WYG-汉书02
for v in "$@"; do
  /root/bin/gj guji products pack fetch $v -w . >/dev/null 2>&1
  ls data_full/$v >/dev/null 2>&1 || /root/bin/gj guji source pull $v -w . >/dev/null 2>&1
  python3 tools/cellq_crops.py /tmp/cq/$v.tsv /tmp/cq/${v}_ 10 2>&1 | tail -1
done
echo done > /tmp/cq/DONE

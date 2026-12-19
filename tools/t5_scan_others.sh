#!/bin/bash
# 汉书02线：T5 候选（align_ref coord_note「整页错一列」）扫描；对别线册取 main 包，扫完删。用法：t5_scan_others.sh 03 04 ...
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
for v in "$@"; do
  [ -d products/$v ] || /root/bin/gj guji products pack fetch $v -w . >/dev/null 2>&1
  python3 - $v <<'P'
import json,glob,sys
v=sys.argv[1]
for f in sorted(glob.glob(f'products/{v}/align_ref/p*.json')):
    d=json.load(open(f,encoding='utf-8'))['align_ref']; n=str(d.get('coord_note') or '')
    if '错一列' in n: print(v,d['page'],n[:90])
P
  case " 02 05 07 11 12 13 21 28 29 " in *" $v "*) ;; *) rm -rf products/$v;; esac
done

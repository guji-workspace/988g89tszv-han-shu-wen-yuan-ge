#!/bin/bash
# 用法：tools/hs_view.sh <册> <包标签> "页:列 页:列…" → /tmp/view_<册>.png 叠框图拼图（读该标签包）
V=$1; PK=$2; shift 2; cd /home/user/988g89tszv-han-shu-wen-yuan-ge
rm -rf products/$V; /home/user/gj.sh products pack fetch $V -w . --label $PK >/dev/null 2>&1
rm -rf /tmp/pv$V; mkdir -p /tmp/pv$V
for c in $@; do d=/tmp/pv$V/${c/:/_}; mkdir -p $d; /home/user/gj.sh seg pin $V:$c -w . --out $d >/dev/null 2>&1; done
python3 - $V $@ <<'P'
import sys
from PIL import Image
v=sys.argv[1]; cs=sys.argv[2:]
ims=[Image.open(f"/tmp/pv{v}/{c.replace(':','_')}/overlay.png") for c in cs]
sc=min(1.0,1800/max(i.height for i in ims)); ims=[i.resize((int(i.width*sc),int(i.height*sc))) for i in ims]
m=Image.new("RGB",(sum(i.width for i in ims)+20*len(ims),max(i.height for i in ims)),"white"); x=0
for i in ims: m.paste(i,(x,0)); x+=i.width+20
m.save(f"/tmp/view_{v}.png"); print(m.size)
P

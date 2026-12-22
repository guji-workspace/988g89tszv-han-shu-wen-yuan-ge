#!/bin/bash
# 用法：tools/p1_leakscan.sh <册:整册重放单号> …   取该单结果包，跑 manager page_leak（整页0格而原图有正文／半页漏切），打一行，用完删包（汉书01线 12-22）
cd /home/user/988g89tszv-han-shu-wen-yuan-ge
for spec in "$@"; do v=${spec%%:*}; j=${spec##*:}
  PK=$(/home/user/gj.sh job show $j 2>&1 | grep "结果 pack" | tail -1 | awk '{print $3}')
  [ -z "$PK" ] && { echo "$v: 无 pack"; continue; }
  rm -rf /tmp/leak$v; /home/user/gj.sh products pack fetch $v -w . --label $PK --to /tmp/leak$v >/dev/null 2>&1
  /root/.guji/runtimes/manager-0.8.29-cee10af0548b/bin/python - "$v" "$PK" <<'P'
import sys,yaml
from pathlib import Path
sys.path.insert(0,'/home/user/guji-manager')
from guji_manager import page_leak as PL
v,pk=sys.argv[1:3]
y=Path.home()/f'.guji-data/main/988g89tszv/books/{v}.yaml'
cfg=yaml.safe_load(open(y)); nb={}
for k,val in (cfg.get('page_kinds') or {}).items():
    if k=='cover':
        for p in val: nb[str(p)]='cover'
    elif isinstance(val,dict):
        for p in val: nb[str(p)]=k
    elif isinstance(val,list):
        for p in val: nb[str(p)]=k
r=PL.check_pack(Path(f'/tmp/leak{v}/{v}'),'/home/user/988g89tszv-han-shu-wen-yuan-ge',y,nb)
print(v,pk,'block',[x['页'] for x in r['block']],'warn',[(w['页'],w['格']) for w in r['warn']],'med',r['median_cells'],'n',r['checked'],'整列拒',len(r['rejected_cols']),[(x['页'],x['列']) for x in r['rejected_cols']][:40],flush=True)
P
  rm -rf /tmp/leak$v
done

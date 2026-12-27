#!/usr/bin/env python3
"""汉书02线 12-24：GM2 按 u 改卡格号（05:56:11Z）里挪错的 7 张，逐张还原：新卡关、老卡 reopen（同 id、同 doc）。
用法：<manager python> hs02_pending_restore.py [--apply]   缺省只试算。写前备份到 /tmp/rst/，写后读回。不 sync，sync 另做。"""
import json, shutil, sys, time
from pathlib import Path
sys.path.insert(0, "/root/.guji/runtimes/manager-0.8.97-057889e68fc0/lib/python3.13/site-packages")
from guji_manager.review.pending_items import ItemStore, now
APPLY = "--apply" in sys.argv
D = Path("/tmp/gdh7/main/988g89tszv/feedback/lists/pending/988g89tszv")
TARGET = {41: ["88:4:20"], 47: ["50:4:5"], 52: ["22:4:13b", "22:4:15a", "22:5:3b", "22:5:15a", "22:6:20"]}
by = "WYG-汉书02"
for vol, cells in TARGET.items():
    f = D / f"{vol}.items.jsonl"
    if APPLY:
        shutil.copy(f, f"/tmp/rst/{vol}.items.jsonl.bak-{int(time.time())}")
    st = ItemStore(f, "988g89tszv", str(vol))
    plan = []
    for cell in cells:
        new = [x for x in st.items.values() if x["cell"] == cell and x["state"] == "open" and str(x.get("src", "")).startswith("remap:") and x.get("by") == "GM2"]
        if len(new) != 1:
            print(f"✗ {vol}:{cell} 找到 {len(new)} 张 GM2 新卡，跳过"); continue
        new = new[0]; old = st.items.get(new["src"].split(":", 1)[1])
        if not old or old["state"] != "closed":
            print(f"✗ {vol}:{cell} 老卡状态 {old and old['state']}，跳过"); continue
        plan.append((old, new))
        print(f"{vol} {old['cell']}←{new['cell']} u{new['u']} 老卡 {old['id']}（{old['state']}）新卡 {new['id']} 备注{'有' if (old.get('doc') or {}).get('note') else '无'} 候选{'有' if (old.get('doc') or {}).get('cands') else '无'}")
    if APPLY:
        at = now()
        for old, new in plan:
            st.put(old, op="open", by=by, why=f"还原 GM2 05:56Z 按 u 误挪（→{new['cell']}／{new['id']}）", at=at, state="open")
            st.put(new, op="close", by=by, why=f"还原：这张挪错，老卡 {old['id']} 重开", at=at, state="closed")
        print(vol, "追加", st.save(), "行")

#!/usr/bin/env python3
"""文意组(日曰、千干)已放行格的上下文规则筛：规则命中才列（只读产物，不看图）。用法 ctx_screen.py <包根> <册> > out.tsv"""
import json,glob,sys,re
root,book=sys.argv[1],sys.argv[2]
ORD={None:0,"a":1,"b":2}
NUMPRE=set("一二三四五六七八九十百萬數幾二兩")
def seqs(d):
    for col in d["columns"]:
        by={}
        for x in col["chars"]:
            by.setdefault(x.get("sub"),[]).append(x)
        for sub,l in by.items():
            l.sort(key=lambda x:x["slot"]); yield col["col"],sub,l
rows=[]
for f in sorted(glob.glob(f"{root}/{book}/char_decide/p*.json")):
    p=int(f.split("/p")[-1][:4]); d=json.load(open(f,encoding="utf-8"))["char_decide"]
    for c,sub,l in seqs(d):
        main=[x for x in l]  # same-sub sequence
        # 主文序列里夹注段穿插：用 main(None) 序列与 a/b 序列各自邻字
        for i,x in enumerate(l):
            ch=x["char"]; 
            if not ch or ch not in "日曰千干" or not x.get("admit"): continue
            pv=l[i-1]["char"] if i>0 and l[i-1]["slot"]==x["slot"]-1 else ""
            nx=l[i+1]["char"] if i+1<len(l) and l[i+1]["slot"]==x["slot"]+1 else ""
            pv2=(l[i-2]["char"] if i>1 and l[i-2]["slot"]==x["slot"]-2 else "")
            why=""
            if ch=="日":
                if pv=="古" or (pv and pv in "云注言謂"): why="日在古/云/注后（应为曰）"
                elif nx and nx in "：:": why="日后冒号"
            elif ch=="曰":
                if nx and nx in "月夜食蝕中出入暮旰昃" and pv!="古": why=f"曰后接{nx}（应为日）"
                elif pv and pv in NUMPRE and nx=="月": why="数＋曰＋月"
                elif pv and pv in "終竟盡累積某此是今昔平昨每生卒晝": why=f"曰前接{pv}（应为日）"
            elif ch=="千":
                if pv=="比" or nx in ("戚","將","城","戈","犯","預","涉") or (pv and nx and pv in "上相" and nx in "王法"): why=f"千在{pv}_{nx}（应为干）"
            elif ch=="干":
                if pv and nx and pv in NUMPRE and nx in "石里人戸户金萬餘百": why=f"干在数字{pv}_后{nx}（应为千）"
                elif pv and nx and pv in "二數" and nx in "石": why="二干石"
            if why: rows.append((x["id"],ch,x.get("channel"),pv2+pv,nx,why))
print("格id\t放行字\t通道\t左\t右\t命中规则")
for r in rows: print("\t".join(map(str,r)))

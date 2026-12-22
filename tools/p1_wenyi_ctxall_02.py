import json,glob,sys
v=sys.argv[1]; root=f"/tmp/p{v}new/{v}"
rows=[l.rstrip("\n").split("\t") for l in open(f"n-{v}.tsv",encoding="utf-8")][1:]
cache={}
def col(p,c):
    if (p,c) not in cache:
        d=json.load(open(f"{root}/char_decide/p{p:04d}.json"))["char_decide"]
        for cc in d["columns"]:
            by={}
            for x in cc["chars"]: by.setdefault(x.get("sub"),{})[x["slot"]]=x["char"] or "?"
            cache[(p,cc["col"])]=by
    return cache[(p,c)]
for r in rows:
    if r[9]!="1" or r[2]=="曰" : continue
    cid=r[1]; b,p,c,s=cid.split(":"); p=int(p);c=int(c)
    import re; m=re.match(r"(\d+)(\w?)",s); slot=int(m.group(1)); sub=m.group(2) or None
    seq=col(p,c).get(sub,{})
    L="".join(seq.get(i,"·") for i in range(slot-4,slot)); R="".join(seq.get(i,"·") for i in range(slot+1,slot+5))
    print(f"{cid}\t{r[2]}|{r[3]}|{r[8]}\t{L}[{r[2]}]{R}")

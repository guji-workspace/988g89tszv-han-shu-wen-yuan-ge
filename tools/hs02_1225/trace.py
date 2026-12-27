import csv,json,collections,sys
from guji_manager import decisions_client as dc
rows=[r for r in csv.reader(open('/tmp/bs/fake95.tsv'),delimiter='\t')]
vols=sorted({r[2] for r in rows})
cl=dc.DecisionsClient()
byvol={}
for v in vols:
    allr=[];cur=None
    while True:
        items,cur2=cl.list_page("988g89tszv",book=v,limit=1000,after=cur) if cur else cl.list_page("988g89tszv",book=v,limit=1000)
        if not items: break
        allr+=items
        cur=cur2
        if not cur: break
    byvol[v]=allr
    print(v,len(allr),file=sys.stderr)
json.dump(byvol,open('/tmp/bs/dec_all.json','w'),ensure_ascii=False)

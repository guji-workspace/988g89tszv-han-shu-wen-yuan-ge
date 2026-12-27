import os,sys,json,time,urllib.request
def get(vol):
    u=f"https://data.open-guji.com/v1/web/pending-doc?book=988g89tszv&vol={vol}"
    for i in range(6):
        try:
            rq=urllib.request.Request(u,headers={"Authorization":"Bearer "+os.environ["GUJI_DATA_TOKEN_READ"],"User-Agent":"guji-hs02-tools","x-guji-src":"hs02-check"})
            return json.load(urllib.request.urlopen(rq,timeout=60))
        except Exception as e: time.sleep(3*(i+1))
    return None
if __name__=="__main__":
    tgt=json.load(open('/tmp/pc/hang1224.json'))
    vols=sorted({k.split(':')[0] for k in tgt})
    out={}
    for v in vols:
        d=get(v)
        if d is None: print(v,'FAIL'); continue
        cells={c.get('cell') for c in d.get('cells',[])}
        for k in tgt:
            if k.split(':')[0]==v: out[k]= (k.split(':',1)[1] in cells)
    json.dump(out,open('/tmp/pc/hang_open.json','w'))
    print(sum(out.values()),'open of',len(out)); print([k for k,v in out.items() if not v])

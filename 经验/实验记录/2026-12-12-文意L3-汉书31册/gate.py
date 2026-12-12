import json,collections
cells=json.load(open('cells.json'))
def load(p):
    d={}
    for k in range(3):
        for l in open(f'{p}{k}.txt',encoding='utf8'):
            t=l.rstrip('\n').split('\t')
            if len(t)<3: t=l.split()
            if len(t)>=3 and t[0].isdigit(): d[int(t[0])]=t[1:]
    return d
A=load('ansA');B=load('ansB')
G=set('大太千干己已巳天夭入八日曰')
out=[];c=collections.Counter()
for x in cells:
    a=A.get(x['i']);b=B.get(x['i'])
    if not a or not b: c['缺答']+=1;continue
    ca,cb=a[0],b[0]
    if ca!=cb or ca=='？': c['不一致/无法判']+=1;continue
    if not(a[1]=='h' and b[1]=='h'): c['非双h']+=1;continue
    if (len(a)>2 and a[2]=='Y') or (len(b)>2 and b[2]=='Y'): c['专名']+=1;continue
    if ca==x['char'] or ca==x['ref']:
        if ca in G or x['char'] in G or (x['ref'] in G): c['G族不放']+=1;continue
        t='AI=机器字' if ca==x['char'] else 'AI=参校字(改机器字)'
        c['放行·'+t]+=1; x['ai']=ca; x['tier']=t; out.append(x)
    else: c['G档(AI异于二者)']+=1
json.dump(out,open('release.json','w'),ensure_ascii=False)
print(len(cells),c,sum(v for k,v in c.items() if k.startswith('放行')))
bv=collections.Counter(x['vol'] for x in out);print(sorted(bv.items()))

import json,sys
BT='/home/user/book-text/Book/s/z/v/988g89tszv/default'
def fix(v):
    ch=json.load(open(f'{BT}/{v}.char.json'))
    order=[(c['a'],c['u'],c['c']) for p in ch['pages'] for col in p['columns'] for c in col['cells']]
    pos={u:i for i,(a,u,c) in enumerate(order)}
    f=f'{BT}/{v}.punct.json'; d=json.load(open(f)); P=d['punctuations']
    brk=lambda: {p['u'] for p in P if p.get('kind')=='break'}
    hs=sorted([p for p in P if p.get('kind')=='heading'],key=lambda p:pos[p['u']])
    # 删尾部无后续分段的标题符
    last_break=max((pos[u] for u in brk()),default=-1)
    dropped=0
    for h in hs:
        if pos[h['u']]>last_break: P.remove(h); dropped+=1
    added=0
    for h in [p for p in P if p.get('kind')=='heading']:
        i=pos[h['u']]
        if i==0: continue
        a,u,c=order[i-1]
        if u not in brk():
            P.append(dict(mark='\n\n',kind='break',pos='after',anchor=a,pre_char=c,source='claude:A31-dianjiao',u=u)); added+=1
    P.sort(key=lambda p:(pos[p['u']],0 if p['pos']=='before' else 1))
    json.dump(d,open(f,'w'),ensure_ascii=False,indent=1)
    return dropped,added
for v in sys.argv[1:]: print(v,fix(v))

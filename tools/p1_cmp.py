#!/usr/bin/env python3
"""用法 p1_cmp.py <旧包根/册> <新包根/册>：放行字变、admit→非 admit、新旧格数差。"""
import json,sys,glob,os,collections
o,n=sys.argv[1],sys.argv[2]
def load(root,p):
    try: d=json.load(open(f'{root}/char_decide/p{p:04d}.json'))['char_decide']
    except Exception: return {}
    return {ch['id']:(ch['char'],ch['admit']) for c in d['columns'] for ch in c['chars']}
ps=sorted(int(os.path.basename(f)[1:5]) for f in glob.glob(f'{n}/char_decide/p*.json'))
flip=[];a2r=[];gone=[];new=[]
for p in ps:
    a=load(o,p);b=load(n,p)
    for k in a:
        if k not in b: gone.append(k)
        elif a[k]!=b[k]:
            if a[k][1] and b[k][1] and a[k][0]!=b[k][0]: flip.append((k,a[k][0],b[k][0]))
            elif a[k][1] and not b[k][1]: a2r.append(k)
    new+= [k for k in b if k not in a]
print('放行字变',len(flip),collections.Counter((x[1],x[2]) for x in flip).most_common(12))
print('admit→非admit',len(a2r),'旧有新无',len(gone),'新有旧无',len(new))
print('flip非○→宋:',[x for x in flip if not (x[1]=='○' and x[2]=='宋')])
print('gone',gone[:30]); print('new',new[:30])

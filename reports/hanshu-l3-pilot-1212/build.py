import json,glob,os,sys,re
def load(root,vol):
    cd={};ar={}
    for f in sorted(glob.glob(f'{root}/char_decide/p*.json')):
        d=json.load(open(f,encoding='utf-8'))['char_decide']; cd[d['page']]=d
    for f in sorted(glob.glob(f'{root}/align_ref/p*.json')):
        d=json.load(open(f,encoding='utf-8'))['align_ref']
        for c in d['chars']: ar[c['id']]=c
    return cd,ar
def stream(cd):
    out=[]
    for pg in sorted(cd):
        for col in cd[pg]['columns']:
            chars=col['chars']
            i=0
            while i<len(chars):
                c=chars[i]
                if c.get('sub'):
                    j=i
                    while j<len(chars) and chars[j].get('sub'): j+=1
                    run=chars[i:j]
                    out+= [x for x in run if x['sub']=='a']+[x for x in run if x['sub']=='b']
                    i=j
                else: out.append(c); i+=1
    return out
def build(vol,root,N=20):
    cd,ar=load(root,vol); s=stream(cd); cells=[]
    for i,c in enumerate(s):
        if c.get('admit') or not c.get('char'): continue
        l=''.join((x.get('char') or '□') for x in s[max(0,i-N):i])
        r=''.join((x.get('char') or '□') for x in s[i+1:i+1+N])
        a=ar.get(c['id'],{})
        ref=a.get('align_char') if a.get('align_op') in ('equal','replace') else ''
        cells.append({"id":c['id'],"vol":vol,"machine":c['char'],"ref":ref or "","left":l,"right":r,"doubts":c.get('doubts') or []})
    return cells
if __name__=='__main__':
    allc=[]
    for vol,root in (('02','products/02'),('28','/tmp/packs8/28/28'),('29','/tmp/packs8/29/29')):
        cs=build(vol,root); print(vol,len(cs)); allc+=cs
    json.dump(allc,open('/tmp/l3/cells.json','w'),ensure_ascii=False)

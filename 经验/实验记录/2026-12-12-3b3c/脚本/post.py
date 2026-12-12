import json,re,os,sys,subprocess,glob
T='/home/user/open-guji/guji-manager/tools/dianjiao'
BT='/home/user/book-text/Book/s/z/v/988g89tszv/default'
def segs(v): return sorted(os.path.basename(f)[:3] for f in glob.glob(f'/tmp/s3/{v}/S*.idx.json'))
def run(v):
    d=f'/tmp/s3/{v}'; out=f'{d}/out'
    S=segs(v); miss=[s for s in S if not os.path.exists(f'{out}/{s}.A.json')]
    if miss: print(v,'缺',miss); return False
    # repair
    for s in S:
        subprocess.run(['python3',f'{T}/repair.py',d,out,s],capture_output=True,text=True)
        src=f'{out}/{s}.A.fixed.json'
        if not os.path.exists(src): src=f'{out}/{s}.A.json'
        a=json.load(open(src))
        t=a['text'].replace('·','')
        TAG=r'⟦(?:人|地|官|朝|号|號):[^⟦⟧\n]+⟧'
        parts=re.split('('+TAG+')',t)
        t=''.join(p if re.fullmatch(TAG,p) else re.sub(r'⟦(?:人|地|官|朝|号|號|[^:⟧\n]{1,2}):','',p).replace('⟦','').replace('⟧','') for p in parts)
        a['text']=t; json.dump(a,open(f'{out}/{s}.A.fixed.json','w'),ensure_ascii=False)
    # 长度核对
    bad=[]
    for s in S:
        t=json.load(open(f'{out}/{s}.A.fixed.json'))['text']
        t=re.sub(r'⟨p\d+⟩','',t); t=re.sub(r'【.{1,2}】|⟦[^:⟧]*:|⟧|[，。、；：？！「」『』《》\n]','',t)
        if len(t)!=len(json.load(open(f'{d}/{s}.idx.json'))): bad.append((s,len(t),len(json.load(open(f'{d}/{s}.idx.json')))))
    if bad: print(v,'长度不符',bad); return False
    r=subprocess.run(['python3',f'{T}/to_punct.py',d,out,'S','988g89tszv',str(int(v)),f'/tmp/s3/umap{v}.json'],capture_output=True,text=True)
    print(v,r.stdout.strip()[-120:],r.stderr.strip()[-200:])
    if 'bad []' not in r.stdout: return False
    ix=json.load(open(f'{BT}/index.json')); ch=[c for c in ix['chapters'] if c['file']==v][0]; tv=ch['text_version']
    for kind in ('punct','entity'):
        dr=json.load(open(f'{out}/{int(v)}.S.{kind}.draft.json'))
        if kind=='punct':
            hs=[p for p in dr['punctuations'] if p.get('kind')=='heading']
            if hs and hs[-1]['anchor']==max((p['anchor'] for p in hs),key=lambda x:[int(y) if y.isdigit() else 0 for y in re.split(':',x)[:1]]): pass
        o={'$schema':dr['$schema'],'version':'0.1.0','text_version':tv,'default_source':'claude:HS1-dianjiao-1212','book_id':dr['book_id'],'volume':int(v),'metadata':{'title':f'漢書（文淵閣四庫全書本）·第{int(v)}册','creator':'claude:HS1-dianjiao-1212','base_edition':'original'}}
        for k,x in dr.items():
            if k not in o: o[k]=x
        json.dump(o,open(f'{BT}/{v}.{kind}.json','w'),ensure_ascii=False,indent=1)
        ch[f'{kind}_version']='0.1.0'; ch[f'{kind}_file']=f'{v}.{kind}.json'
    json.dump(ix,open(f'{BT}/index.json','w'),ensure_ascii=False,indent=2); open(f'{BT}/index.json','a').write('\n')
    return True
if __name__=='__main__':
    for v in sys.argv[1:]: print(v,'OK' if run(v) else 'FAIL')

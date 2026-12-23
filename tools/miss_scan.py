import json,glob,re,os,statistics,sys,yaml
vols=sys.argv[1:]
out=[]
for v in vols:
    y=yaml.safe_load(open(f'/root/.guji-data/main/988g89tszv/books/{v}.yaml',encoding='utf-8')) or {}
    pk=y.get('page_kinds') or {}
    def inr(p,spec):
        for s in spec or []:
            s=str(s)
            if '-' in s:
                a,b=s.split('-'); 
                if int(a)<=p<=int(b): return True
            elif int(s)==p: return True
        return False
    ov=((y.get('params') or {}).get('border_detect') or {}).get('vline_overrides') or {}
    tot={}; pages={}
    for f in sorted(glob.glob(f'products/{v}/cell_shrink/p*.json')):
        p=int(re.search(r'p(\d+)',f).group(1))
        d=json.load(open(f))['char_index']['columns']
        pages[p]=[(c.get('col'),len(c.get('chars',[]))) for c in d]; tot[p]=sum(n for _,n in pages[p])
    kinds={}
    for k,spec in pk.items():
        kinds[k]=spec
    med=statistics.median([t for p,t in tot.items() if t>0] or [0])
    for p,cols in pages.items():
        if inr(p,pk.get('table')) or inr(p,pk.get('cover')) or inr(p,pk.get('roster')) or inr(p,pk.get('roster_cols') and [] ): continue
        cg=f'products/{v}/column_geometry/p{p:04d}.json'
        widths=[]; kind={}
        if os.path.exists(cg):
            g=json.load(open(cg))['column_geometry']; widths=g.get('column_widths') or []
            kind={c['col']:c.get('col_kind') for c in g['columns']}
        nzall=[c for c,n in cols if n==0 and kind.get(c)!='banxin']
        last=max([c for c,n in cols if n>0] or [0])
        nz=[c for c in nzall if c<last]
        mw=statistics.median(widths) if widths else 0
        narrow=[i+1 for i,w in enumerate(widths) if mw and w<0.65*mw]
        flags=[]
        if tot[p]==0: flags.append(('整页漏切','整页0格'))
        elif nz:
            if len(nz)>=2 and all(c in narrow for c in nz): flags.append(('假线劈列（并列／窄窗0格）',f'窗{nz}'))
            else: flags.append(('其他（0格列）',f'窗{nz}'))
        if tot[p]>0 and med and tot[p]<0.55*med and not nz: flags.append(('疑漏列（页总格数偏少）',f'{tot[p]}/{int(med)}'))
        for t,dtl in flags: out.append((v,p,t,dtl,'有' if str(p) in map(str,ov) else '无'))
for r in out: print('\t'.join(map(str,r)))

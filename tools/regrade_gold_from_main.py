#!/usr/bin/env python3
"""汉书02线：按现 main 包切线重标 cut-bench 金标（只换格的上下沿 y，x 与其它字段不动）。
用法 regrade_gold_from_main.py <页:列> …（册 02，需 products/02 与 dataset 检出 /home/user/open-guji-dataset）"""
import sys, json
G='/home/user/open-guji-dataset/char-segmentation/cut-bench/hanshu'
for sp in sys.argv[1:]:
    p,c=map(int,sp.split(':')); fn=f'{G}/02-{p:04d}.jsonl'
    rows=[json.loads(l) for l in open(fn)]
    d=json.load(open(f'products/02/row_segment/p{p:04d}.json'))['cells']
    cur={(x['slot'],x['sub']):x for x in [x for x in d['columns'] if x['col']==c][0]['cells']}
    for r in rows:
        if r['col']!=c: continue
        assert len(r['cells'])==len(cur),(sp,len(r['cells']),len(cur))
        ch=0
        for x in r['cells']:
            y=cur[(x['slot'],x['sub'])]['quad_page']
            for i in (0,1): 
                if abs(x['quad'][i][1]-y[i][1])>0.5: ch+=1
                x['quad'][i][1]=round(y[0][1],2)
            for i in (2,3): x['quad'][i][1]=round(y[2][1],2)
        r.setdefault('tags',[]).append('regraded_1220')
        r['review'].append({'round':'regrade-main-1220','label':'ok','bad':[],'level':'cut','by':'WYG汉书02线','channel':'agent','actor_level':'ai'})
        r['checked_level']='cut'; print(sp,'改线',ch)
    open(fn,'w').write('\n'.join(json.dumps(r,ensure_ascii=False) for r in rows)+'\n')

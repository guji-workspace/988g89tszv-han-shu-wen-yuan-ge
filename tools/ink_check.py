import json,sys,os,re
import numpy as np
from PIL import Image
def windows(v,p):
    b=json.load(open(f'products/{v}/border_detect/p{p:04d}.json'))['borders']
    vs=sorted(x['x_at_top'] for x in b['verticals'])
    top=b['top']['y_at_right']; bot=b['bottom']['y_at_right']
    return vs,top,bot,b.get('height')
def ink(v,p,cols):
    vs,top,bot,h=windows(v,p)
    im=np.array(Image.open(f'data_full/{v}/{p}.png').convert('L')); H,W=im.shape
    y0=int(top+0.06*(bot-top)); y1=int(bot-0.04*(bot-top))
    res={}
    for c in cols:
        if c<1 or c>=len(vs): res[c]=None; continue
        xa=int(W-vs[c]); xb=int(W-vs[c-1])
        xa,xb=sorted((xa,xb)); xa+=8; xb-=8
        reg=im[y0:y1,max(xa,0):min(xb,W)]
        res[c]=float((reg<110).mean()) if reg.size else None
    return res,len(vs)
if __name__=='__main__':
    v=sys.argv[1]; p=int(sys.argv[2]); cols=[int(x) for x in sys.argv[3].split(',')]
    allc=list(range(1,9))
    r,n=ink(v,p,allc); print(v,p,'verticals',n,{k:(round(x,3) if x is not None else None) for k,x in r.items()})

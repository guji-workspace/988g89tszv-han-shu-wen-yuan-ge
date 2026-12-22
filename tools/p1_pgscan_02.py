import json,glob,os,sys,statistics
from PIL import Image
import numpy as np
v=sys.argv[1]; root=f"/tmp/p{v}new/{v}"
cells={}
for f in glob.glob(f"{root}/cell_state/p*.json"):
    p=int(os.path.basename(f)[1:5]); cells[p]=len(json.load(open(f))["cell_state"]["cells"])
ink={}
for p in cells:
    f=f"/home/user/988g89tszv-han-shu-wen-yuan-ge/data_full/{v}/{p}.png"
    if not os.path.exists(f): continue
    im=Image.open(f).convert("L"); w,h=im.size; im=im.resize((w//4,h//4))
    a=np.array(im); H,W=a.shape
    a=a[int(H*.06):int(H*.94), int(W*.06):int(W*.94)]
    ink[p]=float((a<128).mean())
good=[p for p in cells if cells[p]>=150 and p in ink]
mc=statistics.median(cells[p] for p in good); mi=statistics.median(ink[p] for p in good)
rate=statistics.median(cells[p]/ink[p] for p in good if ink[p]>0)
print(f"# {v}: pages={len(cells)} median cells={mc} median ink={mi:.4f} cells/ink={rate:.0f}")
for p in sorted(cells):
    if p not in ink: continue
    c=cells[p]; i=ink[p]
    exp=rate*i
    if (c==0 and i>0.3*mi) or (c<0.6*exp and i>0.5*mi) :
        print(f"FLAG {v}:{p} cells={c} ink={i:.4f} (中位{mi:.4f}) 期望≈{exp:.0f}")

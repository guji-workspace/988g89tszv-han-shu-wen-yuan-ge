#!/usr/bin/env python3
"""hs_pinstrip.py <册:页:列> → 打印该列条图(列内坐标)的墨块区间（供 seg pin --ys 取中隙）。先跑一次 seg pin --ys 占位草稿出 overlay，再读 overlay 的黑像素。"""
import sys, subprocess, numpy as np
from PIL import Image
t = sys.argv[1]
out = f'/tmp/pinstrip-{t.replace(":","-")}'
subprocess.run(['/home/user/gj.sh', 'pipeline', 'seg', 'pin', t, '-w', '.', '--ys', '100,200', '--out', out], capture_output=True, cwd='/home/user/988g89tszv-han-shu-wen-yuan-ge')
im = np.array(Image.open(out + '/overlay.png').convert('RGB')).astype(int)
blk = im.max(2) < 90
prof = blk[:, 12:-12].sum(1)
on = prof > 10
runs = []; s = None
for i, v in enumerate(on):
    if v and s is None: s = i
    if not v and s is not None:
        if i - s > 20: runs.append((s, i))
        s = None
print(im.shape, runs)

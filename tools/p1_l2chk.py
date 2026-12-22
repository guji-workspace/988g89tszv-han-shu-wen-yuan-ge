#!/usr/bin/env python3
"""落册前硬闸（GM2/CV4 12-22）：新包 char_decide 的 l2_unavailable 必须 0 且 l2_ran>0。用法：p1_l2chk.py <册>（读 products/<册>），退出码 0 过、3 不过。"""
import sys
from pathlib import Path
sys.path.insert(0, "/home/user/cv-dev")
from open_guji_cv.eval.decide_bench.d4_evidence import l2_unavailable_from_products
v = sys.argv[1]
r = l2_unavailable_from_products(Path(f"products/{v}"))
print(f"{v} L2：{r}")
sys.exit(0 if r["l2_unavailable"] == 0 and r["l2_ran"] > 0 else 3)

# 汉书边线（页首/页末）hline_hints 页级重放记录（汉书01线 2026-12-19）
检测：tools/hs_edgescan.py（检出边界离粗框带>40px 且其间有字墨）扫 23 册得 60 候选页（滤表格页）；写中央 corpus/page_switches.jsonl（step border_detect，set.hline_hints）。
轮检（cv0.11.29，--pages=候选页）：08/09/10 零变化；14、19、22 gate 过、human_lost 0、净收益 → 已落册（--no-publish）。03/15/16/20 hl_lost≥1 或 gate 挡（03:103:8 回退、20 回退 2 列），17/18/23/25/33/34/35 无净收益。
筛页：新包上同页 cut-gate≥0.8 高分格数（tools/hs_edgeq.sh + hs_edgeq_cmp.py）只留数量下降的页：03→44,73；15→121；16→4,30；20→17,21,85,91,92；其余册未下降的页不开（neutral 页开了只增风险）。重提 #28806/28807/28809/28810。

# 汉书 少见字快审备料（WYG 汉书01线，12-17 PST 18:00）

- 数据：线上 `/api/pending` 全册（01–35，06 无此册），12-18 01:15Z 读，共 2665 待审格（`pending-1218.tsv`，脚本 `tools/rare_fetch.py`）。
- 范围（少见字相关三类原因）：lib_missing 125、lib_unrecognized 86、lib_sparse_dissent 55，共 266 格；减去 12-15 快审已裁（`经验/实验记录/2026-12-15-lib_missing快审/` 结果.tsv＋C档）后剩 256 格、209 个「原因×整理本字」组（`少见字聚类-1218.tsv`）。
- 分布：同字 ≥2 格仅 73 格（lib_missing 14、lib_unrecognized 45、lib_sparse_dissent 14）；单格 183 格。lib_missing 余 125 格里 12-15 已裁只占 10 格（其余多是 12-15 之后新增的待审或当时没点的 C 档）。
- 结论：量很小（约 2 页 char_card），不需要 12-15 那样 9 页规模；下一步按 guji-agent「lib_missing新字快审-按字出char_card页」出页：先取相关册的包与原图（涉及 23 册，磁盘 2–3GB，按册取、裁完即删），`review-pages crop` → `build char_card --per-card 3 --allow-missing-u`，经规划线攒给用户。
- 注意：近形标记≠0 的组（机器首选是形近字）先查形近字组，不当孤立新字上页（文档第一节）。

# 汉书 少见字快审备料（WYG 汉书01线，12-17 PST 18:00）

- 数据：线上 `/api/pending` 全册（01–35，06 无此册），12-18 01:15Z 读，共 2860 待审格（`pending-1218.tsv`，脚本 `tools/rare_fetch.py`）。
- 范围（少见字相关三类原因）：lib_missing 133、lib_unrecognized 91、lib_sparse_dissent 57，共 281 格；减去 12-15 快审已裁（`经验/实验记录/2026-12-15-lib_missing快审/` 结果.tsv＋C档）后剩 270 格、219 个「原因×整理本字」组（`少见字聚类-1218.tsv`）。
- 分布：同字 ≥2 格仅 80 格（lib_missing 14、lib_unrecognized 45、lib_sparse_dissent 14）；单格 190 格。lib_missing 余 133 格里 12-15 已裁只占 10 格（其余多是 12-15 之后新增的待审或当时没点的 C 档）。
- 结论：量很小（约 2 页 char_card），不需要 12-15 那样 9 页规模；下一步按 guji-agent「lib_missing新字快审-按字出char_card页」出页：先取相关册的包与原图（涉及 23 册，磁盘 2–3GB，按册取、裁完即删），`review-pages crop` → `build char_card --per-card 3 --allow-missing-u`，经规划线攒给用户。
- 注意：近形标记≠0 的组（机器首选是形近字）先查形近字组，不当孤立新字上页（文档第一节）。

## 12-17 PST 22:58 出页
- 用户在决策卡选「允许越过硬闸（只看字形）」后，用 `--skip-seg-gate` 出 char_card（理由记入 seg-hardgate/skipped.log）：29 字组、80 格，每卡看 3 格，近形组页上标「近形」。Artifact「汉书少见字快审（29 字 80 格）」https://claude.ai/artifact/KojjwkxVkaoyoHavedU6Jp（db：集合 review，逐格 `c_<格号>`，v=unclear/seg/pick:字；读法见 guji-agent「lib_missing新字快审」第四节）；离线副本 /mnt/project-files/wyg/汉书切分验收/。
- 单格组 190 格、近形组中的单格不上页（12-15 C 档正确率与效率低）。

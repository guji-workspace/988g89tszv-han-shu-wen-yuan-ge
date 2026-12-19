# 汉书 少见字快审备料（WYG 汉书01线，12-17 PST 18:00）

- 数据：线上 `/api/pending` 全册（01–35，06 无此册），12-18 01:15Z 读，共 2860 待审格（`pending-1218.tsv`，脚本 `tools/rare_fetch.py`）。
- 范围（少见字相关三类原因）：lib_missing 133、lib_unrecognized 91、lib_sparse_dissent 57，共 281 格；减去 12-15 快审已裁（`经验/实验记录/2026-12-15-lib_missing快审/` 结果.tsv＋C档）后剩 270 格、219 个「原因×整理本字」组（`少见字聚类-1218.tsv`）。
- 分布：同字 ≥2 格仅 80 格（lib_missing 14、lib_unrecognized 45、lib_sparse_dissent 14）；单格 190 格。lib_missing 余 133 格里 12-15 已裁只占 10 格（其余多是 12-15 之后新增的待审或当时没点的 C 档）。
- 结论：量很小（约 2 页 char_card），不需要 12-15 那样 9 页规模；下一步按 guji-agent「lib_missing新字快审-按字出char_card页」出页：先取相关册的包与原图（涉及 23 册，磁盘 2–3GB，按册取、裁完即删），`review-pages crop` → `build char_card --per-card 3 --allow-missing-u`，经规划线攒给用户。
- 注意：近形标记≠0 的组（机器首选是形近字）先查形近字组，不当孤立新字上页（文档第一节）。

## 12-17 PST 22:58 出页
- 用户在决策卡选「允许越过硬闸（只看字形）」后，用 `--skip-seg-gate` 出 char_card（理由记入 seg-hardgate/skipped.log）：29 字组、80 格，每卡看 3 格，近形组页上标「近形」。Artifact「汉书少见字快审（29 字 80 格）」https://claude.ai/artifact/KojjwkxVkaoyoHavedU6Jp（db：集合 review，逐格 `c_<格号>`，v=unclear/seg/pick:字；读法见 guji-agent「lib_missing新字快审」第四节）；离线副本 /mnt/project-files/wyg/汉书切分验收/。
- 单格组 190 格、近形组中的单格不上页（12-15 C 档正确率与效率低）。

## 结果（用户 12-17 PST 23:43 点完）
- 80 格：字对（整理本字对）67 格、25 个字（含同卡跟随 11 格）；切分有问题 8 格（03:43:1:15a、03:73:4:1b、18:123:4:7、19:125:3:9a、20:125:8:12、20:125:8:20、24:86:3:11、32:126:1:1a，都已在待审里，不变）；看不清 4 格（15:24:1:18a/21b 齩、32:28:8:7b 减、35:140:8:17a 諷，留待审）；点「别的」1 格（32:125:8:20b 宋）。没有「改字」的卡。
- 明细：`结果-1218.tsv`（逐格）、`结果-1218.json`（db 原文）、`可回库-1218.tsv`（67 格，列含近形标记）、`待处理-1218.tsv`（13 格）。
- 回库归 CV3/GM2（书线不直接落字）：已发。近形标记≠0 的组（漢/證/三/之/宋/下 等机器首选是形近字）请 CV3 先查形近字组再回库。

## 12-19 PST 第二批：剩余少见字
- 线上待审 12-19 读回（`/tmp/rare-1219-all.tsv`，构成表见 `reports/汉书各册待审构成-1219.md`）：少见字三类共 210 格，12-17 点完的 80 格已全部回库（H-libmissing-1218，67 格字对 67/67 在库），不在剩余里。
- 剩余里：lib_missing 零样本（all_zero）且近形标记=0 的 53 格，每格一个字（同字≥2 格几乎没有），出 char_card 单格页：Artifact「汉书少见字快审（53 格单字）」https://claude.ai/artifact/NJhHignBPpwkPuQBHthWjE（`--per-card 1 --no-rest-ok`，越闸只看字形，已记 seg-hardgate/skipped.log；格单 `待出页-1219.tsv`，脚本 `tools/rare_page.sh`；db 集合 review，逐格 `c_<格号>`，读法见 guji-agent「lib_missing新字快审」第四节）。
- 不上页：近形标记=1 的 110 格（归形近字线）、own_zero 12 格（借库有，走 glyph-db backfill 不用人点）、其余原因 lib_unrecognized／lib_sparse_dissent 的单格。

## 12-19 PST 冇／有 形近字对（用户令）
- 用户：「冇有两个字作为形近字都要重新整理」。cv dev 已登记 `shape_pairs.json` 冇／有（e8c2b5e99，只登记不 admit）。
- 汉书扫出 20 格：19 格 main 包里已放行为冇（witness3，整理本冇、库首位有）＋12:58:2:3a 待审；清单 `reports/形近字/冇有/待出页-1219.tsv`。21:79:4:2b 已由用户定有入库（H-libmissing-1219）。
- 审阅页 Artifact「汉书冇／有 形近字核对（20 格）」https://claude.ai/artifact/RBXthxR65fJ7xXRdkeq69Y （char_card 1.6.10 `--next-ok`：默认有，没点的点下一页算有，只点真是冇的；越闸记 skipped.log）。脚本 tools/rare_page2.sh（IDS/CROPS 可换）。

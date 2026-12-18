# 汉书切分验收抽查（col_check，12-17 PST 18:50，WYG 汉书01线）
- 样本：`sample.json`，种子 1218，33 册（01–05,07–25,27–35 中已取包者；06/26 无此册）合抽，正文 100＋夹注 50 共 150 列；总体 正文 12699 列、夹注 18873 列。脚本 guji-agent `templates/col-check/mk_colcheck.py --n 150 --jz 50 --seed 1218`，再 `review-pages build col_check` ＋ `regroup_screens.py 12 100`（每屏 12 列）。叠框自检：叠 row_segment quad_page，W−x，对得上、没镜像。
- 页：Artifact「汉书切分抽查（150 列）」https://claude.ai/artifact/RREXtR3fWvgg59GFjgmbFJ（带 db、user）；离线副本 /mnt/project-files/wyg/汉书切分验收/colcheck-汉书-1218.html。
- 读结果：db 集合 `review_colcheck`（label ok/bad/unsure，how click/page_ok）；col_exact＝1−坏/总，报 Wilson 95% 下界；够 0.95（150 列最多 2 坏）后 `guji pipeline seg hardgate 988g89tszv --record --pack <最终包> --col-exact … --seg-check … --zoom 1 --zoom-note … --by …`，再出少见字 char_card 页（reports/少见字备料/page1）。
- 局限：硬闸还要 pinned_exact=100% 与 seg check 全量处置（seg_open=0），这两项另做。

## 12-17 PST 20:10 改口径（用户令：不要随机抽，用检测函数挑可疑列给他看）
- 随机 150 列页作废。改用 cut_recheck（墨检查＋格质量模型＋人钉列模型，`recheck/NN.tsv`，33 册全跑）prio=A 的列：共 279 列，其中 192 列已在线上待审里是 seg_defect/seg_col_unaligned 等切分类（已知，不再让用户看）；其余 87 列未登记（`flag_cols_unknown.tsv`、`flag_ids.txt`）。
- 新页 Artifact「汉书切分可疑列（检测旗 87 列）」https://claude.ai/artifact/R1dVTwqFptP3G8VRJcabEm，8 屏；离线 /mnt/project-files/wyg/汉书切分验收/flagcols-汉书-1218.html。
- seg check 全册（`seg-check/`）只跑完 01–04：每册约 5 分钟、需看图列数百（版式不符等），不适合逐列给人；留作机检参考。

## 12-18 05:00Z 可疑列页结果（用户点完）
- 87 列：51 列有错（162 格）、36 列没问题。命中率 59%。明细 `flagcols-结果-1218.json`、`flagcols-坏格-1218.tsv`（列、坏格、旗）、`flagcols-坏格-放行中.txt`（162 格里仍在放行的 75 格）。
- 21 列是页缘半列（col 1 或末列，bleed，如 25:12:1 右行夹注被页缘切掉，pin 修不了，等 CV1 edge_half_col 整批重放），30 列在页内（01:113:3、01:123:5、01:20:3、01:33:2、01:38:4、01:67:7、01:76:5、05:2:5、05:44:4、18:3:2、19:125:3、22:120:3、22:121:7、22:125:6、23:2:2、23:5:3/4/7、23:6:3/5、29:42:2、30:41:6、31:14:3、31:28:5、31:2:3、31:54:2、32:121:2、32:2:4、35:172:2、35:54:4）。
- 处置：汉书01线册（03/15/18/19/22/23/25/30/31/32/35）里仍放行的 39 格已 `pending add --recheck` 退回待审并 db sync；已落册 03/15/18/19/22（15、22 有变）；23/25/30/31/32/35 因夜间停落盘窗口暂不落。汉书02线册 01/05/12/29 的 36 格列表交 02 线。

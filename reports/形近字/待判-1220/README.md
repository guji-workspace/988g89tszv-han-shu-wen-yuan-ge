# 汉书 形近字待判清单（12-20 PST，汉书01线移交后汉书线统一做）

- scan-398格-1220.json：majority_pipeline scan 汉书 01–35 现状（398 格，含册26 等 02 线的册）。
- cells-28格.json：汉书01线负责册里「用户 12-20 点名不用再问」的未授权字组格：feng 7、men 4、p:三二 3、p:採棌 3、p:闔闥 2、wm 2、js 2、p:删剛 2、ly 2、p:公分 1。已在 manager dev 的 GROUPS 补 p:採棌／p:闔闥／p:删剛／p:公分（feng men wm js ly p:三二 本来就在）。**未判、未写库**，prep 已出（/tmp 会丢，重跑 `majority_pipeline.py prep --dir <d> --book-text <汉书 book-text default 目录> --cv <cv>` 即可）。
- 嵗歳 27 格（p:嵗歳）是异体对（嵗／歳＝歲 的异体），不是不同字义，走「异体对口径」，不走文意多数票。
- 主王：92 格里 69 格三路全判「王」已写（批 R-hs-zhuwang-1219）；用户 12-20 定不抽样、按文意处理；23 格三路未一致，留待审。

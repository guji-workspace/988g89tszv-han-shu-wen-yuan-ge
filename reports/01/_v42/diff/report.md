# 前后对比 01

- A（前）：`/home/user/988g89tszv-han-shu-wen-yuan-ge/reports/01/_v42/_m`
- B（后）：`/home/user/988g89tszv-han-shu-wen-yuan-ge/reports/01/_v42/_c`
- 两边都有的页：201

| | 格 | 送审 | 人审率 | 机器放行 | 人裁 | 排除 |
|---|---|---|---|---|---|---|
| A | 28292 | 93 | 0.33% | 28160 | 37 | 2 |
| B | 28292 | 91 | 0.32% | 28159 | 40 | 2 |

**变了的列**：cells 0、text 2、state 1、geom 0（没变 1596）

**逐格**：admit→human 1、review→human 2

「放行字变」是两边都放行、字不同的格：重跑最要看的风险，逐个看图。
列清单见 `columns.tsv`（送审格写成 [字]，□ 是没有拟定字）。

# 前后对比 02

- A（前）：`/home/user/988g89tszv-han-shu-wen-yuan-ge/round-check/02/_m`
- B（后）：`/home/user/988g89tszv-han-shu-wen-yuan-ge/round-check/02/_c`
- 两边都有的页：12

| | 格 | 送审 | 人审率 | 机器放行 | 人裁 | 排除 |
|---|---|---|---|---|---|---|
| A | 2148 | 21 | 0.98% | 2122 | 5 | 0 |
| B | 2148 | 5 | 0.23% | 2122 | 21 | 0 |

**变了的列**：cells 0、text 0、state 13、geom 0（没变 83）

**逐格**：review→human 16

「放行字变」是两边都放行、字不同的格：重跑最要看的风险，逐个看图。
列清单见 `columns.tsv`（送审格写成 [字]，□ 是没有拟定字）。

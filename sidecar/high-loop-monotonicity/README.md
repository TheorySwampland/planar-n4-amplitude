# 六点 MHV 振幅四圈与五圈系数的完全单调性

**匿名审阅稿 · 条件性结果**

[中文论文](output/pdf/paper-zh.pdf) · [中文重要性说明](output/pdf/significance-zh.pdf) · [English paper](output/pdf/paper-en.pdf) · [English significance note](output/pdf/significance-en.pdf)

| 版本 / Edition | 论文 / Paper | 说明 / Significance |
| --- | --- | --- |
| 中文 | [TeX](paper-zh.tex) · 28 页 | [TeX](significance-zh.tex) · 2 页 |
| English | [TeX](paper-en.tex) · 31 pages | [TeX](significance-en.tex) · 2 pages |

四份成品各自单语。每份均可从表中入口编译，公式和书目共源。两篇全文各有 16 条参考文献。定理 1.2 给出主结论，第 9 节及[证据映射](MAP.md)列出保留条件。[核查记录](receipt.json)标识本版 PDF、两版共同标签与引文检查。

研究对象为实欧氏支、无额外有限因子的 BDS-like 六点 MHV 比值。取 $a=g_{\mathrm{YM}}^2N_c/(8\pi^2)$，$F_L=(-1)^L\mathcal E^{(L)}$。在已发表函数输入与文中证书条件下，对任意独立非负指标，包括零阶，在开单位立方体内分别有

| 圈阶 | 严格完全单调的充分条件 | 该区域函数值 | $u+v+w<1$ 时 | 正阶纯 $u$ 导数的充分条件 |
| --- | --- | --- | --- | --- |
| 四圈 | $u+v+w\le4/3$ | $F_4>1$ | $F_4>82$ | $v+w\le17/9$ |
| 五圈 | $u+v+w\le9/8$ | $F_5>12$ | $F_5>166$ | $v+w\le8/5$ |

涉及至少两个坐标的导数在整个开单位立方体内有严格符号。若 $T_r=-\log u_r$，则五圈还给出 $K=7\sum_{r<s}T_rT_s+T_1T_2T_3$，使 $F_5-145-K$ 在开单纯形、$F_5-22-K$ 在立方体内 $u+v+w\le11/10$ 的区域严格完全单调。主结论覆盖[第 38 题的正扭量区域](https://github.com/yuriever/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/38-six-point-complete-monotonicity.md)，未解决全圈猜想。

## 审阅入口

* [证据映射](MAP.md)逐项区分解析证明、原有计算、重复复算与未完成的独立核验。四圈旧面估计和 Arb 包含关系仍需审查。四圈体只有在线二分的逐图汇总。五圈两棵树已核覆盖，原有逐叶重放与建树共用区间内核。两项结果均无 Lean 或 Comparator 验收。
* [重现指南](reproduction.md)包括无需联网的检查、公开数据的固定散列、从作者表重建、完整可选复算及四份 TeX 入口。默认检查不会进行分割搜索、区间重放或 Lean 工作。
* [文献及查重](priority.md)固定了原题、作者数据、勘误和公开检索的范围。[许可说明](NOTICE.md)列明外部输入与再分发边界。作者原始数据文件不在包内。
* [散列清单](SHA256SUMS)仅覆盖审阅件。创建本地压缩包可用 `python3 -B script/bundle.py --create`。不含仓库元数据、工作副本、数值可执行文件、绝对路径日志或临时编译文件。

## Complete monotonicity at four and five loops in the six-point MHV amplitude

**Anonymous review edition with explicit certificate conditions.** The paper treats the signed, BDS-like, non-cosmically normalized coefficients at two fixed loop orders. It proves a common analytic reduction from bounds on discontinuity moments to all independent derivatives. The domain and value table above uses the coupling in (1.1). The sign for at least two active coordinates holds conditionally on the whole open unit cube. The five-loop argument is independent of the four-loop face certificate. Neither high-loop result has Lean or Comparator validation.

For a quick inspection, see [the claim map](MAP.md), [reproduction guide](reproduction.md), [comparison with previous work](priority.md) and [permission notice](NOTICE.md). The source entries and monolingual PDFs are linked at the top. With CPython 3.9 or later, check the delivered bytes and the retained evidence offline by running the following from this directory. The last command requires Poppler.

```sh
python3 -B script/bundle.py
python3 -B certificate/check.py
python3 -B certificate/chart.py
python3 -B certificate/low.py
python3 -B script/review.py
```

The offline checks require no original table, repository or model service. To reconstruct the exact inputs, obtain the authors' file through the link and digest in the guide. An arithmetic replay is separate from the default inspection. The infinite-strip derivation and the Arb inclusions at four loops, the absent four-loop tree, and independent outward-error and leaf-sign verification remain the principal review obligations.

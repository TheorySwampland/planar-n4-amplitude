# 优先权与证据边界

核查日为 2026-12-12 UTC。本文档供审阅时追溯来源。论文和重要性说明本身含有完整的文献出处。

## 结论

Henn 与 Raman 早已提出六点振幅的完全单调性猜想，并报告一圈和二圈解析证明。已知一圈论证成立。二圈论证的印刷版本留有两个需要区分的问题，分别是区域的判别式和双五边形积分的符号。本文给出从指定实函数出发、独立涵盖全部混合阶数的证明，并证明正阶严格性及零阶显式下界。不能把“首次提出二圈结论”、GSVV 公式、标量六边形求值或六边形微分表示归给本稿。本文也不主张最优常数、全圈解答或全球首次形式化。

## 文献核对

| 来源 | 已有结论与本稿使用范围 |
| --- | --- |
| [Bern–Dixon–Smirnov](https://arxiv.org/abs/hep-th/0505205v3)，[Dixon–Drummond–Henn](https://arxiv.org/pdf/1111.1704v2#page=25) §6.1，[Dixon–von Hippel–McLeod–Trnka](https://arxiv.org/pdf/1611.08325v2#page=34) (6.7)–(6.8) | BDS 余项、耦合、尖点异常维数和 BDS-like 有限比值。后一文 [式 (2.9)](https://arxiv.org/pdf/1611.08325v2#page=8) 使用正判别式，§6.4 的特殊极限和取样检验有别于所有独立偏导。 |
| [Goncharov–Spradlin–Vergu–Volovich](https://arxiv.org/pdf/1006.5703v2#page=1) (2)–(6) | 取实欧氏支上的余项闭式，包括加法常数。将它识别为物理余项是已发表的输入。Lean 把右端定义为函数，证明所加的两个归一化项给出的系数的性质。 |
| [Del Duca–Duhr–Smirnov](https://arxiv.org/abs/1104.2781)，[Dixon–Drummond–Henn](https://arxiv.org/pdf/1104.2787v1#page=6) (7)–(8)、(23)–(27)，[Caron-Huot–He](https://arxiv.org/pdf/1112.1060v2#page=17) (4.12)–(4.14) | 标量六边形、权三求值和二圈余项微分形式有明确先例。文中从方形核推导带常数的矩恒等式，并在纸面把它和这些记号对齐。 |
| [Henn–Raman 预印本](https://arxiv.org/html/2407.05755v3#S4) (26)–(32)，[期刊版](https://inspirehep.net/files/0332621ec46ba765e8f851413f5d12ed#page=11) (4.1)–(4.7)，[Raman 讲义](https://arxiv.org/html/2603.28454v1#S3.SS6) (131) 附近 | 预印本首发于 2024-07-08，期刊版发表于 2025-04-18。一圈取二对数导数即得。两版和讲义的区域均印成负判别式，对角图却取正判别式区间。按其展开变量换算，正圈数的系数等于本稿系数的 $2^L$ 倍。 |
| [双五边形的原始关系](https://arxiv.org/pdf/1111.1704v2#page=18) (4.1)–(4.2) | 若用正标量核，积分前为负号。Henn–Raman 期刊版 (4.7) 的正号与原式相反。即使恢复负号，两个完全单调函数的差也没有一般的保号定理。未含上限变量的导数仍须论证。这个缺口本身不构成反例。 |
| [Drummond–Henn–Trnka](https://arxiv.org/pdf/1010.3679v2#page=29) (4.150)，[双五边形分解](https://arxiv.org/pdf/1111.1704v2#page=20) (4.22)–(4.24)，[Caron-Huot 等](https://arxiv.org/abs/1806.01361v2) (4.45)、(4.59) | 早期推导用齐次方程、三个循环项和两条边界线求导及定常数。本稿用这些公式解释前史，主证明及其 Lean 依赖均可绕开这一步。 |
| [Ditsch–Henn–Raman](https://arxiv.org/abs/2512.18499v3)，[Brochet 等](https://arxiv.org/abs/2609.37536v1)，[Haensch](https://arxiv.org/abs/2606.30368v1)，[Carrôlo 等](https://arxiv.org/abs/2505.01245v1) | 分别核对了标量积分的完全单调性与逼近、Stieltjes 性质、耦合常数方向的正性、带拉格朗日量插入的 Wilson 圈。对象、变量或减除均有差别。 |

## 证明沿革

* 早期两圈稿 `affdcbf66813ae772b4474650983a6cde3fa4d64`（2026-11-15）用双五边形分解和齐次方程获得两坐标的正核，借助边界线处理纯导数。在接受其文献输入的前提下，早期稿在更大的开单纯形 $u,v,w>0,\ u+v+w<1$ 上给出 $E>13/8+7\zeta_2/6-5\zeta_4/2$，并在开立方体上论证非零阶的非严格符号。立方体上的零阶结论不能由此推出。对数系数另有论证。现存副本为 [早期稿](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/input/two-loop.md)。
* [实根式直接证明](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/input/direct/two-loop.md) 初稿 `211111f8df315e9e6a9d0682f674b0b58e1d233c`（2026-12-12 UTC）由根比不变的流、角点通量和端值识别六边形。它直接在 $P$ 上给出 $E>\pi^4/72$ 以及正总阶的严格符号。对更大区域的解析延拓不在本定理内。[函数识别](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/input/direct/identification.md) 与 [Wilson 圈补稿](https://github.com/TheorySwampland/planar-n4-amplitude--lean/blob/main/research/six-point-monotonicity-lean/input/direct/wilson.md) 见 `8d420ebe105a0e58d70441a50da9502f5dcb2b13`。采用 `8ccffb30d42cb30cffa8e324f3ebff86285e751d` 的可去商修订。三项版本号均属于证明笔记所在的独立 Git 历史。
* 形式化的 [固定源树](https://github.com/TheorySwampland/planar-n4-amplitude--lean/tree/main/research/six-point-monotonicity-lean/output) 来自 `64544727dc22dbb39bee0905a28f69e04e2a22bc`。它在开正方形减去两个散度为零的场，并用端点差商代替原稿的幂级数步骤。论文保留这两处选择，另给截角通量的直接核对。可读性所需的文献变量代换与理论物理解释不扩大 Lean 定理范围。
* 上述版本说明的是材料之间的依赖和写成次序。私有 Git 时间、形式化日期和检索阴性均不足以证明公开优先权。

## 公开检索

以六点或六胶子、MHV、BDS-like、hexagon、complete monotonicity、严格导数、两圈与 Lean 的不同组合查 arXiv 与公开代码索引。另在 INSPIRE 核查了 [Henn–Raman 的 28 条引用](https://inspirehep.net/literature?q=refersto%3Arecid%3A2805801)、[讲义的 2 条引用](https://inspirehep.net/literature?q=refersto%3Arecid%3A3137200) 和 [Ditsch 等的 7 条引用](https://inspirehep.net/literature?q=refersto%3Arecid%3A3094734)，三组有重叠。对题名相关者读摘要或原文。查 [Hexagon](https://hexagonmath.org/search?q=complete%20monotonicity) 时，`complete monotonicity` 的两项分别讨论重建与 Riemann Ξ 函数，`six-point` 的一项讨论量子代数，`six-gluon` 和 `BDS-like` 均无返回。

| 公开项目与核对版本 | 归属和检索范围 |
| --- | --- |
| [OpenAI math](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68) | 查 `CONTENTS.md` 与 `lean/OAI/MathematicalPhysics` 子树。流体方程中的混合导数工具处理另一问题，本工程未移植其代码。 |
| [Anthropic formal-math](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b) | 查说明与文件树。六角晶格命中与六点函数无关。未复用。 |
| [Google DeepMind Formal Papers](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819) | 查 PaperLib 和[公开目录](https://google-deepmind.github.io/formal-papers/data/catalog/opensource.json)的 24,807 条记录。移植第一阶 Fermi–Dirac 矩，借用高阶方向导数置换的证明思路与实现。 |
| [Tau Ceti](https://github.com/TauCetiProject/TauCeti/tree/d91980bdc255e6e50506be147ad9bcb88eb9fcc0)，[lean-DLMF](https://github.com/bjbraams/lean-DLMF/tree/6f0bc49410a9759d879c784235b5f5af2c80f52a)，[Physlib](https://github.com/leanprover-community/physlib/tree/9dca6d9983e26ee5c4f7d78fb76cc866ce4b37f0) | 前两者分别涉及相邻求导换序和二对数 Landen 恒等式。Physlib 仅作检索。另查 Tau Ceti 当日版本 `e0c9948c9a026d0ec4127fb1b9869c43aac2c83c`。 |

另查了 [AlphaProof Nexus 的公开结果目录](https://github.com/google-deepmind/alphaproof-nexus-results/tree/0647711a71183c1ea492ad60860776617ce1ea88)。上述 Formal Papers 索引快照的 SHA-256 为 `9f8288bb507473d32736367b105bdf1bc7916148b3a0947ced42a9aaeee74cec`。按六篇核心预印本编号及六点振幅、标量六边形、完全单调性等英文词组筛查，相关词命中涉及一般的散射振幅或其他函数族。近题还包括[六点树级有效理论正性界](https://arxiv.org/abs/2609.17861)和[二圈六胶子 QCD 的最高权符号](https://arxiv.org/abs/2606.27801)，均与本文固定的有限比值有别。

已逐一比对四个上游 Lean 源文件的 SHA-256 与 [上游记录](https://github.com/TheorySwampland/planar-n4-amplitude--lean/tree/main/research/six-point-monotonicity-lean/output/vendor) 中的数值。公开树接口在若干大型项目上会截断，已按有关子树、入口文件和具体声明补查。检索没有发现完全覆盖此处严格结论的公开证明，仍可能漏掉未索引、未公开或使用不同术语的工作。

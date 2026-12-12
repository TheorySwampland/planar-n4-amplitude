# Scope of earlier work · 既有工作的范围

The comparison was made on 12 December 2026 UTC. The physical solution, its alphabet, its tabulated constants and the conjecture are prior work. The paper gives a conditional argument at two fixed loop orders. No priority claim follows from these searches, private drafts, dates or verification reports.

核查日为 2026 年 12 月 12 日 UTC。物理函数解、字母表、角点数据和猜想均有明确前人来源。稿件给出两个固定圈阶的条件性论证。检索阴性、未公开稿件、时间戳和核验记录均不能确立优先权。

## Statement · 题面

* The current public [Problem 38](https://github.com/yuriever/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/38-six-point-complete-monotonicity.md) has Git blob `5902f6ecf8178349c10d0f7ebd1054036e2d03c1` and SHA-256 `583fc33d245a0e159458983574604272ebf9949e3d60a22294d60c9ef4d275e6`. The statement used for the analysis is byte-identical. It asks for all loop orders and all independent nonnegative derivative orders, including smoothness, on the real Euclidean branch of the positive-twistor region. The present theorem addresses only $L=4,5$ and is conditional.
* [Dixon, von Hippel, McLeod and Trnka, v2](https://arxiv.org/pdf/1611.08325v2) give the positive-twistor inequalities in (2.9), the BDS-like exponential in (6.7)–(6.8), and sign evidence in §6.4. See [Dixon, Drummond and Henn, v2](https://arxiv.org/pdf/1111.1704v2) §6.1 for the subtraction and coupling convention.
* [Caron-Huot, Dixon, McLeod and von Hippel, v2](https://arxiv.org/pdf/1609.00669v2) give the alphabet in (2)–(3), the graded differential in **(7)** and the amplitude and coupling in (12)–(15). The header of the [ancillary table](https://s3df.slac.stanford.edu/people/lance/Steinmann/index.html) points to (6), which in v2 is an asymptotic condition. The lowercase MHV rows must be multiplied by $(-1/2)^L$ to obtain the signed coefficient in the $a=2g^2$ convention. A cosmic factor would change the question. The fixed-order origin expansion in [Caron-Huot et al., v2](https://arxiv.org/pdf/1903.10890v2) (4.10)–(4.12) supplies a cross-check on a vanishing projected constant. The paper obtains it directly from the corner periods.
* [Henn and Raman, v3](https://arxiv.org/html/2407.05755v3#S4) and [Raman, v1](https://arxiv.org/html/2603.28454v1#S3.SS6) print the opposite discriminant sign in (26) and (131). The stated diagonal $0<x<1/4$ gives $\Delta=(1-x)^2(1-4x)>0$. The paper states both interpretations and covers them conditionally through the simplex. Henn and Raman report one- and two-loop analytic arguments, and tests through second derivatives at $10^4$ rational points for three and four loops. They report that the apparent sign errors disappeared on increasing precision. The sign of the integral in their (32) differs from (4.1)–(4.2) of the 2011 source above. The present argument uses neither that integral sign nor a two-loop proof.

本稿保留题面的 $a=2g^2$、实欧氏支、正判别式、树级 $1$ 和无额外有限因子的约定。猜想后来两处印刷版本的判别式方向相反。单纯形内的条件结论覆盖两种区域。四圈的文献数值检验至二阶，本文处理任意不平衡的偏导阶数。既有二圈解析论证的印刷符号问题与本稿的高圈证书没有依赖关系。

## Related result · 近题辨析

| Public source | Scope of comparison |
| --- | --- |
| [Ditsch, Henn and Raman, v3](https://arxiv.org/abs/2512.18499v3) and [their shorter account](https://arxiv.org/abs/2606.27101v1) | Scalar Feynman integral monotonicity, Stieltjes properties and approximation. The v3 text supersedes v2 for this comparison. No closure principle under the finite subtraction in (1.1) is used. |
| [Brochet et al., v1](https://arxiv.org/abs/2609.37536v1) | Stieltjes properties under exponent hypotheses for scalar integrals in specified invariants or masses. The three cross ratios in the normalized amplitude require a separate argument. |
| [Haensch, v1](https://arxiv.org/abs/2606.30368v1) | Spectral positivity in the coupling for exact observables. Here the coupling is formal and derivatives are kinematic. |
| [Carrôlo et al., v1](https://arxiv.org/abs/2505.01245v1) | A null hexagonal Wilson loop with an insertion at two loops. The observable and loop orders differ. |
| [Cheung and Remmen, v2](https://arxiv.org/abs/2505.05553v2) and [Carrôlo et al., v1](https://arxiv.org/abs/2606.27801v1) | Higher-point tree-level bounds and a two-loop six-gluon QCD bootstrap. Neither fixes the required four- and five-loop derivative inequalities. |

还核对了单个标量积分、耦合方向的 Stieltjes 性质、带插入的 Wilson 圈、多点树级正性与二圈 QCD 自举。它们涉及的对象、减除或求导变量不同。本文既不重证那些结果，也不据此推断所需的归一化振幅符号。

## Public search · 公开检索

The literature search combined “complete monotonicity”, “completely monotone”, “MHV”, “six-particle”, “six-gluon”, “six-point”, “BDS-like”, “four-loop” and “five-loop”. The INSPIRE citation lists for [Henn–Raman](https://inspirehep.net/literature?q=refersto%3Arecid%3A2805801), [Raman](https://inspirehep.net/literature?q=refersto%3Arecid%3A3137200) and [Ditsch et al.](https://inspirehep.net/literature?q=refersto%3Arecid%3A3094734) returned 28, 2 and 7 entries with overlaps. Titles were screened and the closely related works above were compared.

| Source at the checked revision | Material examined |
| --- | --- |
| [OpenAI math](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68) | Full [contents](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md) and the [mathematical physics directory](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/MathematicalPhysics). Completely monotone potentials and lattice amplitudes are different results. |
| [Anthropic formal-math](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b) | Top-level subject directories and overview of the released proofs. No matching topic in the overview. |
| [Google DeepMind Formal Papers](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819) | Library entry and directories, plus 24,807 title and arXiv-ID records in the [public catalogue](https://google-deepmind.github.io/formal-papers/data/catalog/opensource.json), SHA-256 `9f8288bb507473d32736367b105bdf1bc7916148b3a0947ced42a9aaeee74cec`. Searches included the six central arXiv identifiers and terms for the conjecture, the alphabet and amplitudes. The matching monotonicity titles concern other function families. |
| [AlphaProof Nexus](https://github.com/google-deepmind/alphaproof-nexus-results/tree/0647711a71183c1ea492ad60860776617ce1ea88) | README and public natural-language proof directory. No matching result identified in that scope. |
| [Hexagon](https://hexagonmath.org/search?q=complete%20monotonicity) | “complete monotonicity” returned two records, on reconstruction and on the Riemann $\Xi$ function, and “six-point” one in quantum algebra. “MHV”, “BDS-like”, “five-loop”, “six-gluon” and “Henn Raman” returned no records. |

No public proof matching the conditional conclusions was found in the material checked. These are catalogue and literature searches, with no claim to have examined every proof file. Index delays, different terminology and unpublished work remain possible. No proof code from these public projects was used here.

上述固定快照与公开目录未检出直接覆盖本稿结论的证明。检索包括目录、标题、标识符及近题文献，并未逐行检查全部公开工程。索引时滞、其他术语或未公开成果均可能造成遗漏。本稿未移植这些公开项目的证明代码。

# Claim and evidence map · 结论与证据映射

The theorem numbers are common to the [English](output/pdf/paper-en.pdf) and [Chinese](output/pdf/paper-zh.pdf) papers. The page pairs below are English / Chinese. The [English note](output/pdf/significance-en.pdf) and [Chinese note](output/pdf/significance-zh.pdf) use the same statements. The [reproduction guide](reproduction.md) gives the commands, and the [prior-work comparison](priority.md) gives the fixed external versions.

两种语言的定理与公式共用编号，下列页码先英文、后中文。**两项主结论均为有明确前提的计算机辅助证明候选。** 解析部分给出从指定输入和有限检验到全阶结论的证明。原计算报告、现存输出、结构检查和独立算术核验有不同含义。

## Logical dependence · 逻辑依赖

| Result | Required mathematical input | Dependence on data |
| --- | --- | --- |
| [Statement 1.1](article/result.tex), pp. 2 / 2 | Equations (1.1)–(1.4), Euclidean analytic and integrable solution, no extra normalization | The [authors' data](https://s3df.slac.stanford.edu/people/lance/Steinmann/index.html) identify the physical functions. The paper does not derive this identification from the field theory. |
| [Lemmas 2.1–2.3](article/continuation.tex), pp. 3–5 / 3–4 | Product of slit planes, sector estimates, simultaneous lower-minus-upper discontinuities, every active exponent positive | Analytic proof. The double-cut step additionally needs the regularity across equal moduli established in §3. No interval tree is used here. |
| [Lemmas 3.1–3.2](article/endpoint.tex), pp. 7–8 / 6–7 | Joint expansion in two small variables, annihilation of transverse residues, comparison across $\eta=4x(1-x)$, regularized constants $D,C$ | Equations (3.3)–(3.7), exact tests in [endpoint.py](certificate/fifth/endpoint.py), [period.py](certificate/fifth/period.py) and [seed.py](certificate/fifth/seed.py). The highest-weight diagonal check uses the whole word expression. |
| [Lemma 4.1](article/moment.tex), pp. 9 / 8 | Moment identity (2.5) and five-loop inequalities (4.1) | Conditional on the corresponding two or three cuts. Bounds (4.3)–(4.5) use their projections. A two-variable derivative at arbitrary third coordinate uses both systems. |
| [Lemma 4.2](article/moment.tex), pp. 11 / 9 | Moment identity (2.5) and four-loop inequality (4.9) | The full positive triple-index bound (4.10) needs only the four-loop bulk certificate after the common input. It is independent of Appendix A. |
| [Lemma 5.1](article/line.tex), pp. 11 / 10 | Pure edge sign changes and first normal compensation | Exact recursions and interval comparisons of scalar constants. No cut enclosure is needed. |
| [Lemma 6.1 and proof of Theorem 1.2](article/compensation.tex), pp. 13–16 / 12–15 | Positive mixed coefficients, compensation, shrinkage to $t=T$, symmetric polynomial bounds | For $L=4$, the face bound A.1 is essential for the full theorem. For $L=5$ no four-loop sign or four-loop boundary proof enters. |
| [§7](article/chart.tex) and [Theorem 8.2](article/enclosure.tex), pp. 16–23 / 15–20 | Exact reduction, transport, convergent enclosures on ordinary and singular faces, all exterior logarithms | Proves sufficiency of the finite box comparisons in mathematical arithmetic. Actual rounding and all required comparisons remain explicit conditions. |
| [§9](article/audit.tex), pp. 23 / 20 | Inventory of the retained evidence and scope of fresh checks | Coverage is separate from numerical inclusion. |
| [Theorem A.1 and Lemma A.2](article/face.tex), pp. 24–28 / 21–25 | Two normal families, principal tensor, residual comparison, every infinite strip, final finite complement | Four-loop face only. The analytic partition and the 128-bit Arb calculation have separate obligations below. |
| [Appendix B](article/arithmetic.tex), pp. 28–30 / 25–27 | Basis residuals, operation counts, rounding, subnormal protection, one-sided lower comparisons | Error budgets and hypotheses for the supplied implementations. No independent validation of every machine instruction or leaf is claimed. |

The four-loop statement follows from $\mathsf P,\mathsf E_4,\mathsf I_4,\mathsf B_4$. The five-loop statement follows from $\mathsf P,\mathsf E_5,\mathsf I_5$. These are parallel implications. Sharing an input and two header files does not introduce a logical dependence on the four-loop theorem. In the notation of the underlying analysis, the three-cut identity and comparison were Proposition 7 and Lemma 8, the four-loop bulk result and assembly were Proposition 9 and Theorem 10, and the five-loop edge, assembly criterion, mixed bounds and full conclusion were Proposition 11, Corollary 12, Proposition 13 and Theorem 14. The current proof reorganizes them around the two common cuts and gives the four-loop face argument separately.

中文读法为先看定理 1.2 的圈阶条件，随后按第 4 节理解矩估计，第 5、6 节处理纯导数和零阶。回看第 2、3 节可核对延拓和端点。第 7、8 节说明需要哪些有限不等式，第 9 节区分各项证据。仅四圈完整定理需要附录 A。两项结论均使用附录 B 中相应的算术条件。

## Exact calculation · 精确计算

| Input or calculation | Observation in this edition | Limit |
| --- | --- | --- |
| [Reader](certificate/residue.py), [table extraction](certificate/physical.py) | The fetched raw file and archived copy have identical SHA-256. Direct extraction and reverse matching compared all 99,067 / 100,086 sparse entries, 513 / 543 corner states and four / five MHV rows, including the formal periods in (6.1) and (6.4). | The two directions use the same restricted lexical reader. The physical input itself is assumed. |
| [Endpoint columns](certificate/fifth/cols.json) | Repeated regularized-period elimination and the sine calculation from the restored table. The resulting columns contain 231, 301, 151 and 207 nonzero entries. A separate earlier check started with the retained $D,C$ and reversed the sine order. | The fresh calculation used the original algebra program. Neither order check independently derives the bootstrap. |
| [Four-loop projections](certificate/bridge.py) | Matched the common lower-weight data and checked (7.3), the vanishing weight-four column, all 81 weight-six contractions, the nine weight-seven projections and the zero weight-eight top projection. | The full weight-six and weight-eight columns need not vanish. |
| [Edge comparison](certificate/edge.py) | Regenerated the pure and first normal expressions using (5.2). Compared 179 and 164 four-loop monomials and 732 and 827 five-loop monomials, counting word, power and period together. | These comparisons of identities alone do not prove every coefficient sign. |
| [Four-loop edge](certificate/work/four-loop-line/certificate.py) and [tail](certificate/work/four-loop-line/tail.py) | From the stored edge expression both JSON outputs reproduced byte for byte. Degrees 1–255 use rational intervals. The shift at $H_{255}>6$ controls all higher degrees. | This is a rerun of the supplied derivation. |
| [Five-loop harmonic calculation](certificate/fifth/harmonic.py) | Recalculated (5.4)–(5.6) and the rounded rows from the edge expression. The [result](certificate/fifth/harmonic.json) agreed byte for byte. The section minima before subtraction exceed 12.328 and 166.676, and after subtraction exceed 22.535 and 145.248 on the indicated sections. | The full five-loop sign still needs both mixed coefficient families. |
| [Four-loop projected matrix](certificate/project.py), [radial derivation](certificate/work/four-loop-face/derive.py) and [low coefficients](certificate/low.py) | All projected matrix fields matched the earlier input. All 3,527 coloured-word expressions were recovered. The swap symmetry and 24 identities $1\le i\le8$, $0\le j\le2$ were checked by an independent word-coefficient recursion. | No conclusion on an infinite strip is inferred from these 24 identities. |
| [Two transverse increments](certificate/work/four-loop-bulk-line/derive.py) | Reconstructed the 193 terms of (6.2), matching all mathematical fields, including the unperturbed sector, symmetry and $c_{110}$. The timestamps and input serialization digests differ. | Only eight positive degrees in this family enter the value bound. |
| [Section tests](certificate/simplex.py) and [offline audit](certificate/check.py) | Checked the four-loop rounded polynomial and all 66 ratios on each of three nondegenerate triangles. The minimum of $9b_{n00}+b_{n10}$ is $33/10000$. At five loops the minima of $5a_n+2b_n$ before and after subtracting the logarithmic model are $6392/1000$ and $3592/1000$. | Lower-polynomial arguments require the residual signs in the full theorem. |

从作者表开始的重建使用原有精确程序。另用逐词系数递推核对了四圈 24 个低次恒等式。五圈截面与对数模型只用有理数，四圈截面由三个三角形上的系数比较给出。以上复算均未计算新的采样点。

## Four-loop face · 四圈面

For the nonconstant mixed coefficients in Appendix A the following checks are logically distinct.

| Range | Evidence | Scope of review |
| --- | --- | --- |
| $j=1$ | [First normal expression](certificate/work/four-loop-face/first-normal.json), [comparison and twelve initial degrees](certificate/work/four-loop-face/first-normal-certificate.json) | Reconstructed the expression and inspected the stored initial lower bounds. The dominance rules and shift at $H_{11}>3$ are given in Appendix A. |
| $j=2$ | [Second normal expression](certificate/work/four-loop-face/normal-family.json), [tail](certificate/work/four-loop-face/normal-family-tail.json), [1,535 enclosures](certificate/work/four-loop-face/normal-family-certificate.json) | Checked the recorded signs and the selected low degrees, without an independent derivation of every enclosure or the full shift at $39/5$. The constant is excluded. |
| $i,j\ge90$ | [422 terms](certificate/work/four-loop-face/normal-family-principal-tensor.json), [principal comparisons](certificate/work/four-loop-face/principal-uniform-new.json), [retained polynomial](certificate/work/four-loop-face/principal-bulk-reserve.json), [residual at 64](certificate/work/four-loop-face/principal-residual-tail-64.json), [combined shift](certificate/work/four-loop-face/principal-residual-bulk-64.json) | The 24 retained lower signs and the $81/16$ harmonic threshold were checked. The proof still requires all preceding polynomial transformations, endpoint and residual bounds. |
| $3\le j\le89$, $i\ge I_j$ | [Residual at 3](certificate/work/four-loop-face/principal-residual-tail-3.json), [residual at 8](certificate/work/four-loop-face/principal-residual-tail-8.json), [band polynomials](certificate/work/four-loop-face/principal-band.json) | All relevant stored shifted signs, harmonic cutoff indices and column lengths were checked. The full polynomial derivation on every strip was not independently run. |
| $3\le j\le89$, $j\le i<I_j$ | [Domain](certificate/work/four-loop-face/core-domain.txt), [recurrence data](certificate/work/four-loop-face/certificate-engine/data.txt), [source](certificate/work/four-loop-face/certificate-engine/engine.cpp), [all printed balls](certificate/work/four-loop-face/certificate-engine/certificate-coefficient.jsonl), [aggregation](certificate/work/four-loop-face/certificate-engine/verification.json) | The regenerated domain and the 429-state input match exactly. The domain has 52,701 dependency cells. All 41,391 unordered targets are present once, with printed lower endpoints greater than $0.07216$. The run recorded FLINT 3.6.0, Arb at 128 bits, minimum relative accuracy 107 bits and minimum at $(227,89)$. The ball computation was not rerun. |

The original [manifest](certificate/work/four-loop-face/certificate-engine/manifest.json) has been regenerated for the portable input bytes. The numerical input to the engine, the coefficient intervals and its [summary](certificate/work/four-loop-face/certificate-engine/certificate.json) are unchanged. Reading the balls is not an independent proof that they enclose the mathematical recurrence. The proof on the two normal families, the infinite strips and the finite complement remains conditional on the corresponding comparisons and inclusions.

四圈面有三种不同层次的核对。低次式和精确输入已重建。联合阈值与各带的既有平移系数下端、覆盖及区间记录已读取核对。主张量与负余项的全部上游变换、每条无穷带的完整估计和 Arb 包含关系尚未由独立实现重算。有限补集的个数不能替代这些解析和算术前提。

## Cut enclosure · 割密度包络

| Calculation | Retained evidence and checks | Outstanding condition |
| --- | --- | --- |
| Four-loop triple cut | [Reduced system](certificate/bulk/system.txt), [projection rows](certificate/bulk/log.txt), [chart log](certificate/bulk/verification.txt), [verifier](certificate/bulk/verify.cpp). The [18,762-word reduction](certificate/bulk/basis.py) was regenerated from the raw public table. The flatness check returned wedge rank 26 and the 63-state input matched its recorded hash. [Chart tests](certificate/chart.py) regenerate the logarithm rows, check integer bounds on 849 edges, maximum indegree 26 and largest absolute residue numerator sum 44,024,152,397. | The reconstruction uses the original exact algebra. Only summary counts survive for the corrected online run. Every leaf inclusion and the continuous cover would need independent validation. No four-loop tree is supplied. |
| Five-loop algebra | [Exact reduction](certificate/fifth/reduce.py), [residue rows](certificate/fifth/projection.py), [dyadic basis](certificate/fifth/balance.py). The two reduced JSON and two binary input tables regenerated with the expected digests. The program checked 6 and 25 residue-direction pairs and reported scales about 464.436394 and 5350.440125. | These are recomputations by the same programs. The residual, encoding and radius reasoning of Appendix B still requires independent scrutiny. |
| Five-loop double cut | [Tree](certificate/fifth/face.tree) and [log](certificate/fifth/face.txt), 6 charts, 2,432 nodes, 1,219 leaves, greatest depth 27, 1,893 recorded transport steps | Largest logged ratio $0.99978146$ is in chart `021`. A ratio is a diagnostic and does not decide a leaf. |
| Five-loop triple cut | [Tree](certificate/fifth/bulk.tree) and [log](certificate/fifth/bulk.txt), 24 charts, 96,924 nodes, 48,474 leaves, greatest depth 42, 81,207 recorded transport steps | Largest logged ratio $0.999953322$ is in chart `0132`. Both trees use the same [verifier](certificate/fifth/verify.cpp) and [radius code](certificate/fifth/spectral.hpp) as their construction. |

The fresh structural parser checks chart permutations, prefix consumption, legal split directions, both children, leaf counts by zero-axis mask and maximum depths. The four-loop report has 58,972 nodes and 29,498 leaves across 24 charts, with maximum depth 25. The only four-loop tree test possible from these records is a count consistency check per chart. The source calculation reports a subsequent five-loop replay with the tree fixed. No C++ enclosure or Arb run was launched for the present edition. The two C++ verifiers and the Arb source were checked in syntax-only mode. No new numerical search was undertaken.

从公开输入复现了四圈 18,762 个词的有理降维及平坦性检验、五圈两组有理降维与定点基变换。另写的结构读取程序核对了两棵五圈树的全部节点、子树、排列、轴号、深度和零轴计数。原有逐叶重放与建树使用相同区间算术。本次没有执行区间重放、重建分割或运行 Arb。四圈体每图只有汇总，不能由节点数与叶数关系推出实际覆盖。共同待查项包括触零尺度平移、等模轴的省略条件、正幂末组的完整卷积、欧氏半径、下溢保护及单侧下界。

## Formal status · 形式化范围

No four-loop or five-loop statement, endpoint calculation, interval implementation or all-order inference in this paper has been formalized in Lean, compiled as a Lean proof or accepted by a Comparator. The separate accepted comparison at two loops concerns smoothness and the non-strict signed derivative inequalities for that coefficient on $P$ only. It supplies no premise for either high-loop theorem. No Lean source or executable is necessary to reproduce the material in this package.

四、五圈均未形式化、未作为 Lean 证明编译、未经 Comparator 验收。另稿二圈原声明的验收只涉及 $P$ 上的光滑性与非严格导数符号。它与本稿的核验链分开。本次没有启动 Lean。

## Reading the notes · 说明与正文

* The domain and value table on page 1 is Theorem 1.2. The four-value test is (4.5), obtained by integrating (4.4) on a rectangle.
* The moment loss on page 2 is Lemma 4.1. The pure defects are Lemma 5.1. The logarithmic residual statements are the last clause of Theorem 1.2, proved using the four convexity comparisons in §6.
* 两份说明的第一页对应定理 1.2 与式 (4.4)–(4.5)。第二页的矩损失、负系数及对数模型分别对应引理 4.1、引理 5.1 与第 6 节。证据局限统一以第 9 节及本表为准。

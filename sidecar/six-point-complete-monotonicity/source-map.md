# Lean source map · 论文与源码对照

The English and Chinese editions use the same numbering. The links below refer to the 48 Lean modules in the source tree of `64544727dc22dbb39bee0905a28f69e04e2a22bc`. The Git tree for `output/ResearchAtlas` is `8b8d2a9e292e9fad34623bdbd46e405dbd6fdf27`. The three original definitions and two challenge statements come from the statement revision `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b`. The revision numbers specify provenance. A standalone copy can be checked without either repository.

中英文论文共用同一组编号。下表链接覆盖固定提交的 48 个 Lean 模块。原定义与原声明来自独立的题面版本。下面给出相对于 `ResearchAtlas.Atlas0038SixPointCompleteMonotonicity` 的入口。表内链接使用源码中的局部拼写，包含用于定位的私有引理。要运行复现，见[复现说明](reproduction.md)。

## Entry point · 核验入口

```lean
import ResearchAtlas.Atlas0038SixPointCompleteMonotonicity.OneLoop.Solution
import ResearchAtlas.Atlas0038SixPointCompleteMonotonicity.TwoLoop.Solution

open ResearchAtlas.Atlas0038SixPointCompleteMonotonicity

#check OneLoop.one_loop_complete_monotonicity
#check TwoLoop.two_loop_complete_monotonicity
#check TwoLoop.coefficient_smooth
#check TwoLoop.coefficient_gt
#check TwoLoop.strict_mixed
#check TwoLoop.phi_identification

#print axioms TwoLoop.coefficient_gt
#print axioms TwoLoop.strict_mixed
#print axioms TwoLoop.two_loop_complete_monotonicity
```

| Declaration · 声明 | Meaning · 实际结论 |
| --- | --- |
| [`OneLoop.one_loop_complete_monotonicity`][OneLoop-Solution-one_loop_complete_monotonicity] | `IsCompletelyMonotoneAtLoop 1 OneLoop.coefficient` for $-Y/2$. Known one-loop baseline · 文献已有的一圈结论。 |
| [`TwoLoop.two_loop_complete_monotonicity`][TwoLoop-Solution-two_loop_complete_monotonicity] | `IsCompletelyMonotoneAtLoop 2 TwoLoop.coefficient` includes smoothness and every order, including zero · 含光滑性和零阶在内的非严格原题。 |
| [`TwoLoop.coefficient_gt`][TwoLoop-RootSign-coefficient_gt] | $E>\pi^4/72$ on $P$. The additive constant is retained · 保留常数的零阶严格加强。 |
| [`TwoLoop.strict_mixed`][TwoLoop-Solution-strict_mixed] | Strict sign for every $i+j+k>0$ on $P$, including pure derivatives · 所有正总阶导数的严格符号，包括纯导数。 |

## Equation index · 公式索引

| Paper · 论文 | Content · 内容 | Lean declaration · 声明 |
| --- | --- | --- |
| (1), (12) | Domain, logarithmic coordinates and local variations<br>区域、对数坐标与局部变元 | [`positiveRegion`][Definition-positiveRegion]<br>[`Reg`][TwoLoop-Basic-Reg], [`chi`][TwoLoop-Basic-chi], [`mu`][TwoLoop-Basic-mu], [`rho`][TwoLoop-Basic-rho]<br>[`Reg.chi_gt`][TwoLoop-Region-Reg-chi_gt], [`reg_of_chi_gt`][TwoLoop-Region-reg_of_chi_gt], [`isOpen_positiveRegion`][TwoLoop-Region-isOpen_positiveRegion] |
| (2)–(3) | Fixed normalization with multiplicity<br>逐槽计重的归一化 | [`yTerm`][Definition-yTerm], [`normalizationY`][Definition-normalizationY]<br>[`OneLoop.coefficient`][OneLoop-Definition-coefficient]<br>[`TwoLoop.coefficient`][TwoLoop-Definition-coefficient] |
| (3), (6) | One-loop background and log slope<br>一圈背景和对数差商 | [`signed_log_slope`][Sign-signed_log_slope]<br>[`signed_yTerm`][OneLoop-Solution-signed_yTerm], [`one_loop_complete_monotonicity`][OneLoop-Solution-one_loop_complete_monotonicity] |
| (7)–(8) | Oriented real integrals, two removable values and Landen identity<br>有向实积分、两处可去值和 Landen 恒等式 | [`polylog`][Definition-polylog]<br>[`polylog_hasDerivAt`][Polylog-polylog_hasDerivAt], [`polylog_contDiffAt`][Polylog-polylog_contDiffAt]<br>[`polylog_hasDerivAt_zero`][TwoLoop-ScalarBase-polylog_hasDerivAt_zero], [`yTerm_hasDerivAt_one`][TwoLoop-ScalarBase-yTerm_hasDerivAt_one], [`polylog_two_add_div_sub_one`][TwoLoop-ScalarBase-polylog_two_add_div_sub_one], [`yTerm_eq_neg_polylog`][TwoLoop-ScalarBase-yTerm_eq_neg_polylog] |
| (9)–(14) | Real GSVV input, negative roots and $J=t$<br>实函数输入、负根及 $J=t$ | [`ell`][TwoLoop-Definition-ell], [`lFour`][TwoLoop-Definition-lFour], [`remainder`][TwoLoop-Definition-remainder]<br>[`Reg.root_pair`][TwoLoop-RootBranch-Reg-root_pair], [`Reg.j_eq`][TwoLoop-RootBranch-Reg-j_eq]<br>[`Reg.cosh_mu`][TwoLoop-Region-Reg-cosh_mu]<br>[`ell_one_neg_exp`][TwoLoop-MassBasic-ell_one_neg_exp]<br>[`blog_eq`][TwoLoop-GradientCoordinate-blog_eq] |
| (15)–(16) | Nonnegative oriented integral and its differential<br>非负有向积分及其微分 | [`mass`][TwoLoop-MassBasic-mass], [`blog`][TwoLoop-MassBasic-blog]<br>[`mass_zero`][TwoLoop-Mass-mass_zero], [`mass_integral`][TwoLoop-Mass-mass_integral], [`mass_nonneg`][TwoLoop-Mass-mass_nonneg], [`mass_hasDerivAt`][TwoLoop-Mass-mass_hasDerivAt] |
| (17), (4) | Cancellation, smoothness and strict value bound<br>平方抵消、光滑性与零阶严格下界 | [`rootTerm`][TwoLoop-RootBasic-rootTerm], [`contDiffAt_rootTerm`][TwoLoop-RootBasic-contDiffAt_rootTerm]<br>[`coefficient_eq`][TwoLoop-Root-coefficient_eq], [`coefficient_smooth`][TwoLoop-Root-coefficient_smooth]<br>[`coefficient_gt`][TwoLoop-RootSign-coefficient_gt] |
| (18)–(20) | Square integral and two families of signed kernels<br>方形积分与两族带符号的核 | [`slopeL`][TwoLoop-Basic-slopeL], [`denom`][TwoLoop-Basic-denom], [`kern`][TwoLoop-Basic-kern], [`phi`][TwoLoop-Basic-phi]<br>[`jetTerm`][TwoLoop-KernelDef-jetTerm], [`jet`][TwoLoop-KernelDef-jet], [`extra`][TwoLoop-KernelDef-extra] |
| (20)–(24) | Domination, strict positivity and the extra numerator<br>可积控制、严格正性和附加分子 | [`major_integrable`][TwoLoop-Bound-major_integrable]<br>[`slopeCoef_recurrence`][TwoLoop-KernelSlope-slopeCoef_recurrence]<br>[`jetTerm_integrable`][TwoLoop-KernelBound-jetTerm_integrable], [`extra_zero`][TwoLoop-KernelBound-extra_zero]<br>[`jet_pos`][TwoLoop-KernelPositive-jet_pos], [`extra_pos`][TwoLoop-KernelPositive-extra_pos] |
| (20) | Differentiation at arbitrary fixed order<br>任意固定阶的积分号下求导 | [`term_deriv`][TwoLoop-KernelDifferential-term_deriv]<br>[`value_deriv`][TwoLoop-Kernel-value_deriv], [`jet_hasDerivAt`][TwoLoop-Kernel-jet_hasDerivAt], [`extra_hasDerivAt`][TwoLoop-Kernel-extra_hasDerivAt]<br>[`phi_strict`][TwoLoop-KernelSign-phi_strict], [`extra_strict`][TwoLoop-KernelSign-extra_strict] |
| (28)–(31) | Residual fields, traces and the rectangle limit<br>剩余场、边界迹与矩形极限 | [`edgeA`][TwoLoop-FluxField-edgeA], [`edgeB`][TwoLoop-FluxField-edgeB]<br>[`edgeA_bound`][TwoLoop-FluxBound-edgeA_bound], [`edgeB_bound`][TwoLoop-FluxBound-edgeB_bound]<br>[`edgeA_data`][TwoLoop-FluxTrace-edgeA_data], [`edgeB_data`][TwoLoop-FluxTrace-edgeB_data]<br>[`integral_divergence_box`][TwoLoop-Rectangle-integral_divergence_box] |
| (25)–(27) | Pointwise and integrated flux identities<br>逐点散度和通量恒等式 | [`densityA_divergence`][TwoLoop-Density-densityA_divergence], [`densityB_divergence`][TwoLoop-Density-densityB_divergence]<br>[`integral_densityA`][TwoLoop-Average-integral_densityA], [`integral_densityB`][TwoLoop-Average-integral_densityB]<br>[`fluxA`][TwoLoop-Flux-fluxA], [`fluxB`][TwoLoop-Flux-fluxB]<br>[`transport`][TwoLoop-Identification-transport], [`cross_flux`][TwoLoop-Identification-cross_flux] |
| (32) | Endpoint moment including its numerical constant<br>无穷端矩及其精确常数 | [`first_moment`][TwoLoop-MomentFermi-first_moment]<br>[`moment_tendsto`][TwoLoop-Moment-moment_tendsto], [`fullMoment_eq`][TwoLoop-Moment-fullMoment_eq] |
| (34)–(36) | Conserved quantities and weighted endpoint limit<br>守恒量与带权端值 | [`exists_of_pos`][TwoLoop-FlowPath-exists_of_pos], [`chi_eq`][TwoLoop-FlowPath-chi_eq], [`mu_eq`][TwoLoop-FlowPath-mu_eq], [`limMuV`][TwoLoop-FlowPath-limMuV], [`limMuW`][TwoLoop-FlowPath-limMuW]<br>[`phi_bound`][TwoLoop-Bound-phi_bound]<br>[`weighted_phi_limit`][TwoLoop-Flow-weighted_phi_limit], [`total_limit`][TwoLoop-Flow-total_limit] |
| (33) | Identification with no representation hypothesis<br>无表示假设的识别及旋转 | [`phi_identification_of_flow`][TwoLoop-Flow-phi_identification_of_flow]<br>[`phi_identification`][TwoLoop-Identification-phi_identification], [`phi_rotate`][TwoLoop-Identification-phi_rotate], [`jet_rotate`][TwoLoop-Identification-jet_rotate] |
| (37)–(38) | Total differential and gradient<br>全微分和梯度 | [`Reg.chi_deriv`][TwoLoop-GradientCoordinate-Reg-chi_deriv], [`Reg.mu_cube`][TwoLoop-GradientCoordinate-Reg-mu_cube]<br>[`gradient_moment`][TwoLoop-Gradient-gradient_moment], [`gradient_of_identification`][TwoLoop-Gradient-gradient_of_identification]<br>[`coefficient_gradient`][TwoLoop-Partial-coefficient_gradient] |
| (39)–(41) | Endpoint Taylor remainder and pure derivatives<br>端点 Taylor 余项与纯导数 | [`dslope_remainder`][TwoLoop-ScalarSlope-dslope_remainder], [`signed_dslope_endpoint`][TwoLoop-ScalarSlope-signed_dslope_endpoint]<br>[`signed_scalarTerm`][TwoLoop-Scalar-signed_scalarTerm]<br>[`step_u`][TwoLoop-Partial-step_u]<br>[`pure_sign`][TwoLoop-Support-pure_sign] |
| (42)–(43) | Keep the third coordinate fixed<br>固定第三个坐标 | [`step_vu_raw`][TwoLoop-Partial-step_vu_raw], [`step_vu`][TwoLoop-Partial-step_vu]<br>[`pair_sign`][TwoLoop-Support-pair_sign] |
| (42), (44)–(45) | Differentiate before logarithm elimination<br>先求导再消去对数 | [`pairRaw_w`][TwoLoop-Partial-pairRaw_w], [`step_wvu`][TwoLoop-Partial-step_wvu]<br>[`triple_sign`][TwoLoop-Support-triple_sign] |
| (4), (46) | Signed products and allowed subsequent axes<br>带符号的乘积及允许继续求导的坐标 | [`step`][TwoLoop-Axis-step], [`steps`][TwoLoop-Axis-steps]<br>[`Signed.mul_nonneg`][TwoLoop-Alternating-Signed-mul_nonneg]<br>[`AlongU`][TwoLoop-Restriction-AlongU], [`AlongUV`][TwoLoop-Restriction-AlongUV], [`AlongAll`][TwoLoop-Restriction-AlongAll] |
| (4), (46) | Order, permutations and the three cases<br>次序、换序和三类指标 | [`axisWord`][TwoLoop-Order-axisWord], [`steps_axisWord`][TwoLoop-Order-steps_axisWord]<br>[`steps_perm`][TwoLoop-Commute-steps_perm]<br>[`strict_mixed_of_three`][TwoLoop-Classify-strict_mixed_of_three] |
| (4), (46) | Exact predicate and strict sign conclusion<br>原谓词和严格符号结论 | [`mixedPartial`][Definition-mixedPartial], [`IsCompletelyMonotoneAtLoop`][Definition-IsCompletelyMonotoneAtLoop]<br>[`strict_mixed`][TwoLoop-Solution-strict_mixed], [`two_loop_complete_monotonicity`][TwoLoop-Solution-two_loop_complete_monotonicity] |

## Reading the implementation · 阅读提示

* The authoritative coefficient is the one in (3), with the real expression (11). The physical amplitude identification, perturbative expansion in (2), literature equation (5), the appendix and the four-value illustration in the significance note are outside the formal target.
    * 起点是式 (3) 和式 (11) 定义的实函数。物理识别、式 (2) 的微扰展开、式 (5) 的文献等式、附录及重要性说明中的四个函数值之比较均不属于原题核验范围。
* In (12), `rho` denotes $\sqrt{uvw}$, `chi` denotes $C$ and `mu u v w` denotes $m_u$. The second argument of `mass` and `blog` is $t$, with $C=\cosh t$. In (19)–(20), `jet` and `extra` include the signs and have $r=0$ and $r=1$ respectively.
    * `mass`、`blog` 的第二个参数是 $t$。在两个参数积分中，负号已经吸收到逐阶导数的定义。核的逐阶求导使用 $0<u<1$、$v,w>0$，旋转使用 $P$ 上的邻域等式。
* The rectangle argument in (31) is formalized. The short sloping-edge calculation is a paper cross-check. For (16) the code differentiates the paired roots and determines the residual term at $m=0$, as in the appendix's weight-three computation. The printed proof also gives the equivalent integration by parts.
    * 式 (31) 的剩余场和矩形极限进入 Lean，短斜边的算法供纸面核对。式 (16) 在代码中直接对根配对求导，再用 $m=0$ 确定剩余项。正文还给出等价的分部积分推导。
* In (33) the final `phi_identification` has no premise beyond membership in $P$. In (43) subsequent derivatives act only on $u,v$. Formula (45) is obtained from (42) and (27). In (46) the innermost derivative acts on $w$, then $v$, then $u$.
    * 式 (33) 的最终定理只假设点在 $P$ 内。式 (43) 固定 $w$，式 (45) 回到式 (42) 并用式 (27)。原声明按 $w,v,u$ 的顺序求导，三个槽位独立。
* The two fixed-order proofs share calculus lemmas. The two-loop closure does not import the one-loop solution. Neither solution imports a challenge module. The all-loop conjecture remains open.
    * 两条证明共用微积分工具。二圈证明不依赖一圈主定理，两者都不导入题面占位声明。全圈问题仍然开放。

[Definition-positiveRegion]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/Definition.lean#L23
[TwoLoop-Basic-Reg]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Basic.lean#L20
[TwoLoop-Basic-chi]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Basic.lean#L24
[TwoLoop-Basic-mu]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Basic.lean#L26
[TwoLoop-Basic-rho]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Basic.lean#L22
[TwoLoop-Region-Reg-chi_gt]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Region.lean#L64
[TwoLoop-Region-reg_of_chi_gt]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Region.lean#L69
[TwoLoop-Region-isOpen_positiveRegion]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Region.lean#L106
[Definition-yTerm]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/Definition.lean#L37
[Definition-normalizationY]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/Definition.lean#L42
[OneLoop-Definition-coefficient]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/OneLoop/Definition.lean#L19
[TwoLoop-Definition-coefficient]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Definition.lean#L47
[Sign-signed_log_slope]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/Sign.lean#L105
[OneLoop-Solution-signed_yTerm]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/OneLoop/Solution.lean#L23
[OneLoop-Solution-one_loop_complete_monotonicity]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/OneLoop/Solution.lean#L87
[Definition-polylog]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/Definition.lean#L31
[Polylog-polylog_hasDerivAt]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/Polylog.lean#L60
[Polylog-polylog_contDiffAt]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/Polylog.lean#L67
[TwoLoop-ScalarBase-polylog_hasDerivAt_zero]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/ScalarBase.lean#L23
[TwoLoop-ScalarBase-yTerm_hasDerivAt_one]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/ScalarBase.lean#L45
[TwoLoop-ScalarBase-polylog_two_add_div_sub_one]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/ScalarBase.lean#L90
[TwoLoop-ScalarBase-yTerm_eq_neg_polylog]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/ScalarBase.lean#L127
[TwoLoop-Definition-ell]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Definition.lean#L19
[TwoLoop-Definition-lFour]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Definition.lean#L24
[TwoLoop-Definition-remainder]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Definition.lean#L33
[TwoLoop-RootBranch-Reg-root_pair]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/RootBranch.lean#L64
[TwoLoop-RootBranch-Reg-j_eq]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/RootBranch.lean#L93
[TwoLoop-Region-Reg-cosh_mu]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Region.lean#L77
[TwoLoop-MassBasic-ell_one_neg_exp]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/MassBasic.lean#L24
[TwoLoop-GradientCoordinate-blog_eq]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/GradientCoordinate.lean#L59
[TwoLoop-MassBasic-mass]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/MassBasic.lean#L19
[TwoLoop-MassBasic-blog]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/MassBasic.lean#L22
[TwoLoop-Mass-mass_zero]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Mass.lean#L83
[TwoLoop-Mass-mass_integral]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Mass.lean#L175
[TwoLoop-Mass-mass_nonneg]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Mass.lean#L184
[TwoLoop-Mass-mass_hasDerivAt]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Mass.lean#L144
[TwoLoop-RootBasic-rootTerm]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/RootBasic.lean#L20
[TwoLoop-RootBasic-contDiffAt_rootTerm]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/RootBasic.lean#L56
[TwoLoop-Root-coefficient_eq]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Root.lean#L38
[TwoLoop-Root-coefficient_smooth]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Root.lean#L81
[TwoLoop-RootSign-coefficient_gt]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/RootSign.lean#L28
[TwoLoop-Basic-slopeL]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Basic.lean#L32
[TwoLoop-Basic-denom]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Basic.lean#L34
[TwoLoop-Basic-kern]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Basic.lean#L37
[TwoLoop-Basic-phi]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Basic.lean#L41
[TwoLoop-KernelDef-jetTerm]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/KernelDef.lean#L18
[TwoLoop-KernelDef-jet]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/KernelDef.lean#L24
[TwoLoop-KernelDef-extra]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/KernelDef.lean#L27
[TwoLoop-Bound-major_integrable]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Bound.lean#L48
[TwoLoop-KernelSlope-slopeCoef_recurrence]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/KernelSlope.lean#L41
[TwoLoop-KernelBound-jetTerm_integrable]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/KernelBound.lean#L159
[TwoLoop-KernelBound-extra_zero]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/KernelBound.lean#L178
[TwoLoop-KernelPositive-jet_pos]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/KernelPositive.lean#L63
[TwoLoop-KernelPositive-extra_pos]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/KernelPositive.lean#L69
[TwoLoop-KernelDifferential-term_deriv]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/KernelDifferential.lean#L108
[TwoLoop-Kernel-value_deriv]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Kernel.lean#L26
[TwoLoop-Kernel-jet_hasDerivAt]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Kernel.lean#L79
[TwoLoop-Kernel-extra_hasDerivAt]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Kernel.lean#L88
[TwoLoop-KernelSign-phi_strict]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/KernelSign.lean#L50
[TwoLoop-KernelSign-extra_strict]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/KernelSign.lean#L47
[TwoLoop-FluxField-edgeA]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/FluxField.lean#L19
[TwoLoop-FluxField-edgeB]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/FluxField.lean#L23
[TwoLoop-FluxBound-edgeA_bound]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/FluxBound.lean#L155
[TwoLoop-FluxBound-edgeB_bound]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/FluxBound.lean#L168
[TwoLoop-FluxTrace-edgeA_data]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/FluxTrace.lean#L96
[TwoLoop-FluxTrace-edgeB_data]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/FluxTrace.lean#L118
[TwoLoop-Rectangle-integral_divergence_box]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Rectangle.lean#L183
[TwoLoop-Density-densityA_divergence]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Density.lean#L78
[TwoLoop-Density-densityB_divergence]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Density.lean#L123
[TwoLoop-Average-integral_densityA]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Average.lean#L41
[TwoLoop-Average-integral_densityB]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Average.lean#L49
[TwoLoop-Flux-fluxA]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Flux.lean#L63
[TwoLoop-Flux-fluxB]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Flux.lean#L76
[TwoLoop-Identification-transport]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Identification.lean#L22
[TwoLoop-Identification-cross_flux]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Identification.lean#L30
[TwoLoop-MomentFermi-first_moment]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/MomentFermi.lean#L86
[TwoLoop-Moment-moment_tendsto]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Moment.lean#L58
[TwoLoop-Moment-fullMoment_eq]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Moment.lean#L146
[TwoLoop-FlowPath-exists_of_pos]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/FlowPath.lean#L44
[TwoLoop-FlowPath-chi_eq]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/FlowPath.lean#L95
[TwoLoop-FlowPath-mu_eq]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/FlowPath.lean#L105
[TwoLoop-FlowPath-limMuV]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/FlowPath.lean#L139
[TwoLoop-FlowPath-limMuW]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/FlowPath.lean#L145
[TwoLoop-Bound-phi_bound]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Bound.lean#L152
[TwoLoop-Flow-weighted_phi_limit]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Flow.lean#L37
[TwoLoop-Flow-total_limit]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Flow.lean#L94
[TwoLoop-Flow-phi_identification_of_flow]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Flow.lean#L105
[TwoLoop-Identification-phi_identification]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Identification.lean#L46
[TwoLoop-Identification-phi_rotate]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Identification.lean#L55
[TwoLoop-Identification-jet_rotate]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Identification.lean#L63
[TwoLoop-GradientCoordinate-Reg-chi_deriv]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/GradientCoordinate.lean#L32
[TwoLoop-GradientCoordinate-Reg-mu_cube]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/GradientCoordinate.lean#L42
[TwoLoop-Gradient-gradient_moment]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Gradient.lean#L50
[TwoLoop-Gradient-gradient_of_identification]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Gradient.lean#L94
[TwoLoop-Partial-coefficient_gradient]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Partial.lean#L23
[TwoLoop-ScalarSlope-dslope_remainder]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/ScalarSlope.lean#L63
[TwoLoop-ScalarSlope-signed_dslope_endpoint]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/ScalarSlope.lean#L84
[TwoLoop-Scalar-signed_scalarTerm]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Scalar.lean#L124
[TwoLoop-Partial-step_u]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Partial.lean#L28
[TwoLoop-Support-pure_sign]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Support.lean#L35
[TwoLoop-Partial-step_vu_raw]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Partial.lean#L66
[TwoLoop-Partial-step_vu]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Partial.lean#L83
[TwoLoop-Support-pair_sign]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Support.lean#L68
[TwoLoop-Partial-pairRaw_w]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Partial.lean#L95
[TwoLoop-Partial-step_wvu]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Partial.lean#L115
[TwoLoop-Support-triple_sign]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Support.lean#L82
[TwoLoop-Axis-step]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Axis.lean#L46
[TwoLoop-Axis-steps]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Axis.lean#L49
[TwoLoop-Alternating-Signed-mul_nonneg]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Alternating.lean#L95
[TwoLoop-Restriction-AlongU]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Restriction.lean#L18
[TwoLoop-Restriction-AlongUV]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Restriction.lean#L19
[TwoLoop-Restriction-AlongAll]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Restriction.lean#L20
[TwoLoop-Order-axisWord]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Order.lean#L20
[TwoLoop-Order-steps_axisWord]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Order.lean#L23
[TwoLoop-Commute-steps_perm]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Commute.lean#L80
[TwoLoop-Classify-strict_mixed_of_three]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Classify.lean#L20
[Definition-mixedPartial]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/Definition.lean#L47
[Definition-IsCompletelyMonotoneAtLoop]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/Definition.lean#L55
[TwoLoop-Solution-strict_mixed]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Solution.lean#L20
[TwoLoop-Solution-two_loop_complete_monotonicity]: ../../research/six-point-monotonicity-lean/output/ResearchAtlas/Atlas0038SixPointCompleteMonotonicity/TwoLoop/Solution.lean#L28

# Research status

The exploration began on 2026-11-15 after a full reading of [ENTRY.md](ENTRY.md) and the authoritative [problem](input/26-antipodal-amplitude-duality.md). The requested all-loop proposition remains unresolved. No proof or physical counterexample has been obtained. The findings below are exploratory results with explicit derivations or exact small calculations; they have not undergone a separate independent review.

## Result

| Route | Established within the stated assumptions | Missing physical input |
| --- | --- | --- |
| [Euclidean regularity](work/euclidean-regularity.md) | All-loop finite restriction from an explicit all-negative-invariant lift, local parametric analyticity, and generic infrared cancellation | Standard perturbative Feynman and BDS-like finiteness assumptions; argument awaits independent review |
| [MPL closure](work/mpl-closure.md) | Connection/monodromy criteria; direct K3-core attachment exclusion; a color-filtered four-loop physical cut inventory | Physical filtration and boundary periods, or a surviving non-unipotent cut class of the summed observable |
| [Cluster geometry](work/cluster-route.md) | Rational inverse of the positive discriminant map; compatible integrable-symbol spaces; explicit coefficient ambiguity at every loop above one | A principle selecting the coefficients of the independently defined observables |
| [Differential equation](work/differential-route.md) | Complete three-loop source test; weight-independent single-edge tail extraction within the two-sector ansatz | Physical all-loop source-to-discontinuity identity, prefactor-basis closure, and finite Ward–kink normalization |
| [Dual connection](work/connection-route.md) | Two-loop scalar pairing; explicit physical three-particle cut and specialization/routing diagnostics | A physical relative cut map with the correct quotient, contour, and scalar-vector exchange |
| [OPE](work/obstruction-route.md) | BES-to-octagon sewing identity within the terminal ansatz; correlated one-gluon all-loop local residue formula | Physical realization of the sewing and antipode, terminal uniqueness, higher-sector and summation control |
| [Fishnet comparison](work/fishnet-alphabet-obstruction.md) | The one-loop form-factor symbol needs multiplicative support rank six; one common four-letter ladder alphabet is insufficient | A richer physical representation if a moment or determinant proof is pursued |

The geometry calculation constructs two independent integrable symbol families at every weight \(n\ge3\) obeying the specified alphabet, symmetry, first/final-entry, and pair-adjacency conditions. Their exact constrained-space dimensions at weights 2, 4, and 6 are 1, 8, and 51. These are limitations of those constraints, not alternative QFT answers.

The [independent two-loop connection calculation](work/physical-connection.md) constructs two fourteen-state scalar symbol modules and an invertible constant pairing satisfying all six residue-matrix equations and the scalar boundary exchanges. Changing the form-factor subtraction produces nineteen states and fails this dimension test. The pairing is obtained from integrated functions; it has not been lifted to physical loop forms.

For the most direct dynamical route, write the first-entry decomposition of the regularly restricted amplitude symbol as

\[
A_L=[\phi^*\hat u]\otimes D_u^{(L)}
+[\phi^*\hat v]\otimes D_v^{(L)}
+[\phi^*\hat w]\otimes D_w^{(L)}.
\]

With \(d=(1-u)/u\), \(e=(1-v)/v\), and \(f=(1-w)/w\), the target equality is equivalent to

\[
F_L^d=-\operatorname{rev}(D_v^{(L)}+D_w^{(L)}),
\]

and its cyclic versions, with no other final entries. This is an exact algebraic reduction conditional on the symbols and stated first-entry decomposition existing. It isolates the coefficient identity a physical recursion must supply.

## Scope still open

* Weight-\(2L\) MPL representability of both specified coefficients after restriction.
* Equality of their maximal symbols for every \(L\), derived from their independent QFT definitions.

The finite-restriction requirement is now covered by the [Euclidean regularity argument](work/euclidean-regularity.md), within the standard perturbative and infrared-finiteness framework. It constructs an actual rank-four momentum Gram matrix with all consecutive nonzero channel invariants negative. Planar two-forest positivity gives locally holomorphic Laurent coefficients through a uniform sector-decomposition argument, and generic BDS-like pole cancellation extends to the target surface. The same reasoning establishes three-point form-factor Euclidean regularity. This goes beyond coordinate-map regularity and does not assume MPLs; it awaits independent review.

The two remaining requirements are unchanged. Matching an allowed alphabet, solving a finite ansatz, or using duality as boundary data does not establish them. The [source update](work/source-update.md) records recent references and distinguishes reported finite-order evidence from an all-loop theorem.

The [all-loop MPL analysis](work/mpl-closure.md) separates the known first-type Landau support from the unproved global unipotent period structure. A rational weight-lowering logarithmic system on the six-line complement, with MPL boundary constants, would suffice. The complementary [OPE analysis](work/ope-mpl-closure.md) finds finite effective-particle counting at fixed loop order but unbounded charge and descendant sums; an exact coupled-sum closure theorem remains necessary for that route.

## Source calculation

Independent four-point NMHV and MHV two-loop data have been downloaded with version and hash records. The [regulated source setup](work/qbar-source.md) calculates rational projected kernels and all 88 leading letters without setting the parity root to zero prematurely. The [triangle calculation](work/qbar-triangle.md) supplies the remaining two projected kernels. At three loops the maximal-symbol source contains

\[
\mathcal R_{4,1}^{(2)}+
(R_4^{(2)}-R_3^{(2)})\mathcal R_{4,1}^{(0)}.
\]

The [three-point subtraction](work/three-point-source.md) is available explicitly. The [remaining root is a rational conic](work/collinear-root.md), with a controlled positive contour. Its [factorized longitudinal alphabet](work/qbar-longitudinal-alphabet.md) contains six kinematic factors and, for the actual two-loop NMHV input, five linear and seven quadratic longitudinal factors. The exact leading pullback of all three odd coefficient symbols vanishes.

The [five-kernel source assembly](work/qbar-source-assembly.md), excluding the nonlinear BDS term and endpoint regions, has 20,831 words. Regulator dependence survives pointwise in 4,796 words. An exact shuffle decomposition extracts the smaller coefficients of \(\log\epsilon\) and \(\log^2\epsilon\). The [highest-logarithm coefficient](work/qbar-leading-log.md) reduces further to elementary logarithms and dilogarithms in the four-letter alphabet \(u,\tau,\tau+u,1+u\tau\).

The [highest-logarithm integral](work/qbar-leading-integral.md) has now been evaluated with common finite endpoints. Its maximal weight-three symbol vanishes as the endpoints tend to zero and infinity. An explicit primitive proves the cancellation; its chosen function representatives retain only \(\zeta_2\log\) terms. This establishes the corresponding fixed-longitudinal contribution's vanishing length-five symbol after multiplication by \(\log^2\epsilon/2\), without asserting full function-level or endpoint-region cancellation.

The [linear-letter integration engine](work/qbar-linear-integration.md) also integrates two complete even components of the single-logarithm coefficient. In the original \(\tau\) cutoff their finite parts reduce to \(\operatorname{Li}_4(u)\) and products of ordinary logarithms; their cutoff polynomials are retained explicitly. In the second triangle component, the [Gram-dependent symbol is precisely sixteen times a known weight-three triangle function](work/qbar-triangle-q3.md), appearing in the first dimensional-regulator correction to a one-loop three-mass triangle. Subtracting it leaves only linear longitudinal letters. That entire remainder has also been integrated, and the two even pieces have been evaluated using the same moving \(x\) cutoff so the residual data can be combined consistently.

The [complete single-logarithm calculation](work/qbar-single-log-complete.md) now integrates the remaining triangle function and middle even pieces on rational external covers, then proves exact descent of their endpoint tensors to the physical six-letter alphabet. The identity \(E_2+E_3+T_1=0\) reduces the source to two independent rational-prefactor sectors. Both integrated endpoint tensors vanish exactly, including all cutoff logarithms and finite symbols. Thus both bulk transverse-regulator logarithms cancel at maximal length five. A [weight-four triangle identity](work/qbar-triangle-q4.md) also expresses the difficult triangle integral as a known boundary function plus linear-letter integrals.

The [left-remainder calculation](work/qbar-left-remainder.md) independently pulls back the 5168-word four-point two-loop remainder to the 84-word three-point remainder in both relevant left regions, with no regulator or longitudinal letters surviving. Exact divisor analysis extends this zero difference to every fixed deeper power-law scaling around the moving channel pole. This establishes leading regional maximal-symbol cancellation.

A [global BDS argument](work/qbar-endpoint-global.md) supplies uniform logarithmic estimates using the actual divisor data and a transverse sector with the approaching pole off the ray. It gives zero leading length-five contribution from this BDS term for the ordinary common algebraic-cutoff realization, conditional on the combined source endpoint limit being defined as prescribed. The physical simple-pole chart and cutoff transport are included. This provisional argument awaits independent review and does not remove NMHV endpoint effects or finite Ward–kink matching.

The regulator-free coefficients now have exact [finite Gram normal forms](work/qbar-finite-gram.md): the known triangle functions \(\mathcal Q_3,\mathcal Q_4^-\) and explicit logarithms remove every Gram occurrence except a final-slot tail. A [cobracket calculation](work/qbar-finite-cobracket.md) proves that the Gram-free combination \(E_1+E_4-2W_4\) still has mixed nonclassical weight-four content. Its full alternating matrix has rank 14 and admits seven exact wedge pairs of integrable weight-two symbols. Products and classical polylogarithms cannot eliminate that obstruction; the required mixed functions remain MPLs.

The [mixed-function lift](work/qbar-finite-mixed-lift.md) now realizes all fourteen weight-two factors with explicit rational dilogarithm arguments. An antisymmetrized \(\operatorname{Li}_{2,2}\) block lifts each wedge. The preferred finite construction uses 127 such blocks and 21 auxiliary letters; its exact mixed symbol plus an integrable zero-cobracket remainder reconstructs the 4372-word source combination. A bounded attempt to keep every block within the old alphabet fails by an exact rank-one obstruction. This supplies a concrete MPL representation of the nonclassical part, without claiming that the individual-block count is minimal.

An [independent pre-duality three-loop target](work/three-loop-target.md) is now available: its remainder has 4770 primitive words, and each \(d,e,f\) final-entry tail has 795 weight-five words. The exact logarithmic conversion matches the separately published remainder. The [projection calculation](work/three-loop-projection.md) shows that these tails determine two cyclically summed dotted components, not a unique raw single-edge integral. A common-edge gauge shift must not be mistaken for a failed physical comparison.

The [cyclic source-curve map](work/qbar-cyclic-curve.md) places the three positive-edge integrals on adjacent intervals of one projective line, with \(\tau\mapsto-(1+\tau)/\tau\) and an order-six conic lift. This is an exact coordinate relation; covariance of the source coefficients under that relation remains unproved.

The [longitudinal pole algebra](work/qbar-pole-difference.md) reduces all 171 pair differences among 19 active punctures to 37 retained algebraic logarithms and 24 rational factors. It also gives the exact normalized Galois norm over the degree-64 splitting field. The presentation is sound but not asserted multiplicatively complete.

Using polynomial resultants, the [norm-projected finite integration](work/qbar-norm-integration.md) first computes a necessary rational projection without simultaneous radical expansion. The subsequent [full algebraic integration](work/qbar-full-integration.md) proves five additional multiplicative logarithm identities and cancels every algebraic residual exactly. Both complete prefactor sectors equal the 1123-word projected tensors word-for-word, using only the six physical letters and no cutoff letters. After the full cyclic projection, both dotted components agree exactly with the independent three-loop remainder, with coefficient one and zero polynomial residuals. This is now a full maximal-symbol finite bulk match, not merely a norm-projected match.

The [actual NMHV endpoint calculation](work/qbar-nmhv-endpoint.md) finds zero leading regional maximal symbol in five distinct charts: negative-regulator left, physical and spurious left poles, and right scales \(h^{-1}\) and \(h^{-2}\). The [uniform endpoint analysis](work/qbar-nmhv-uniform.md) resolves all 65 alphabet/root divisors, discovers two further unsuppressed spurious-pole scales \(h^3,h^4\), and verifies their actual source cancellation as well. It gives a provisional direct endpoint estimate in both transverse signs under finite-order regular-singular MPL and common-cutoff assumptions. Together with the existing BDS estimate, this controls the displayed three-loop source under those assumptions. It does not determine zeta-valued terms or prove the all-loop periodic equation.

A focused [source-convention check](work/qbar-finite-source-convention.md) confirms that the imported tensors are the stated infrared-finite NMHV/MHV ratio and require no extra hard-function conversion. The chosen boundary sign also matches the independent data's spurious-pole and collinear identities. The literal supplementary bracket-sign discrepancy remains recorded as a convention qualification.

The [auxiliary-leg gluing test](work/source-cut-gluing.md) rules out one direct source-to-cut mechanism: finite generic unfolding of the positive collinear source cannot yield the target antipodal hexagon. At the symmetric point its only generic placement gives a cross ratio at least \(3/4\), whereas the target has all three cross ratios \(1/4\). A complex contour, singular auxiliary limit, or different dual/cut operation is needed for that construction. This limits a proposed proof mechanism, not the duality itself.

## Mechanism

The [single-edge tail theorem](work/qbar-edge-tail.md) sharpens the differential criterion at arbitrary weight. For a pure two-sector seed \(K=A/[(1-u)v]+B/[(1-u)w]\), a cyclic differential with only \(d,e,f\) final entries necessarily has \(G_d=B-A\). It has that final-entry form precisely when \(Q=A+B+G_e-G_f\) is cyclic invariant. The computed three-loop source has \(Q=0\). Before integrating all components, this extracts the smaller operation \(G_d=J_4-J_1-I(T_1)+I(O_1)\): the second triangle, middle even, and second odd coefficients cancel from this tail. They still matter to cyclic compatibility and endpoint control. The all-loop prefactor basis is explicitly conjectural in the NMHV source paper; the theorem does not promote it or the periodic equation to a physical proof.

The [relative cut analysis](work/cut-relative-lift.md) places the reduced tail on the interval \(u<t<1/u\), where longitudinal reflection is \(t\mapsto1/t\). An exact dual-twistor calculation identifies the left endpoint pole with the parity-conjugate spurious divisor and fixes its odd-function sign. The other root of that divisor gives a different odd sign from the compact upper-endpoint coefficient, so an all-loop upper-boundary identification still needs an additional continuation or degeneration argument. The same analysis supplies a concrete [two-loop three-particle sewing kernel](work/triple-cut-kernel.md), with a rational on-shell benchmark and a routing-sensitive residue. Equal integrated routings cannot be substituted pointwise on a fixed cut. Reversing ordinary residue order supplies only an orientation sign, and a regular restricted scalar can require a quotient or derivative-supported cut class when the ambient pairing degenerates. These are tests for an actual physical dual map, which remains unconstructed.

The [OPE parity sewing](work/ope-parity-sewing.md) gives an exact coefficientwise operator identity within the published terminal ansatz: if \(R=(1+K_{\rm BES})^{-1}\) and \(\Pi\) is Bessel-mode parity, then \(R_o=(R^{-1}+\Pi R^{-1}\Pi-1)^{-1}\). An auxiliary Gaussian sewing realizes this operation. The CDD exponent is a positive quadratic source distance, and its opposite-rapidity boundary is \(G(+\infty,-\infty)=\cosh(2\pi g)\). Naive parity selection on \(R\) misses a rapidity-dependent \(g^4\) term. These are consequences of the terminal ansatz; the physical amplitude contour implementing the sewing and symbol reversal remains missing. Even the derived positivity condition permits arbitrary late CDD deformations unless further analytic input is imposed.

The complementary [one-gluon soft calculation](work/amplitude-soft-kernel.md) reduces that sector's correlated \(T^2\) coefficient at every loop to its nearest rapidity pole and derives the highest ordinary collinear logarithm explicitly. This sector gives polynomial dependence on \(\tau,\sigma\). It cannot alone implement a general terminal transition through a local pole substitution. Higher-twist exclusion in the correlated limit and the order of the antipode and limit are unresolved.

The non-MPL search now starts from more concrete graph data. The [period attachment obstruction](work/period-attachment-obstruction.md) rules out directly injecting the standard planar Brown–Schnetz K3 core into a local dual-conformal amplitude denominator using only boundary attachments: every embedding retains at least two internal triangles. This excludes only that construction. The [actual four-loop form-factor inventory](work/four-loop-ff-cut-inventory.md) reduces 229 supplied cubic topologies to 76 with nonzero leading color; 27 have empty all-propagator cuts on the open simplex. The remaining 49 include 29 operator-interior graphs and carry their actual numerator expressions. No surviving non-MPL period has been identified, and partial cuts of the excluded maximal-cut graphs remain possible.

## Continuation

The finite bulk source integration and its algebraic descent are complete at maximal-symbol level. Do not repeat them without a concrete new concern. The compact tail-module recursion and the enlarged pole-log presentation are reusable for a source-to-cut comparison or a higher-order input. The mixed MPL lift remains a complementary representation of the same finite source.

The two regulator-logarithm sectors are complete at maximal-symbol level and need not be recomputed. The finite result has been compared to the independent three-loop target through the full cyclic projection, accounting for its single-edge gauge freedom. The next dynamical target is the reduced source operation \(J_4-J_1-I(T_1)+I(O_1)=2\operatorname{rev}C_a\), together with cyclic compatibility and the physical all-loop assumptions. A cut lift must transport the actual relative class and contour; the explicit three-particle kernel supplies a local test. Direct positive-contour auxiliary-leg gluing has already been excluded in the stated class.

The [endpoint-region analysis](work/qbar-endpoint-region.md), provisional global BDS estimate, and full NMHV divisor/endpoint calculation control the displayed nonlinear correction and NMHV endpoint difference under the stated common-cutoff assumptions. These analytic estimates await independent review. Finite Ward–kink matching outside this displayed source remains a physical question; the leading-singularity sign convention stays explicit in the source setup.

The integrated result must be compared with amplitude discontinuities, because the antipode exchanges the two ends of the symbol. A derivative-to-derivative comparison would not prove the required relation. The connection and OPE routes remain alternatives for deriving the all-order physical identification; their notes specify concrete tests and the extra data needed. The completed three-loop source calculation provides a mechanism test under the stated endpoint assumptions; it does not settle the original all-loop proposition.

On the OPE route, seek a physical implementation of the explicit parity-sewn terminal operator and control every contributing sector in the correlated limit. On the obstruction route, retain the physical numerator and sum over all graphs supporting a candidate cut; an elliptic slice of one arbitrary scalar topology is insufficient. The 49 surviving maximal-cut candidates are a bounded starting set, not evidence that a non-MPL component survives.

## Calculation record

The exact computations are deliberately small and address research questions rather than rechecking all published loop results:

* [cluster-dimension.py](work/cluster-dimension.py), with the complete rational orbit bases in [cluster-dimension.json](work/cluster-dimension.json), computes dimensions under the enumerated geometric constraints.
* [connection-rank.py](work/connection-rank.py) computes the two-loop prefix/suffix rank profile \((1,3,6,3,1)\), a benchmark of fourteen states for a minimal graded scalar-symbol representation.
* [physical-connection.py](work/physical-connection.py) derives the two scalar modules from independent integrated formulas and saves the exact matrices and pairing.
* [fishnet_support_rank.py](work/fishnet_support_rank.py) constructs the published one-loop form-factor tensor and obtains tensor rank three and joint slot-support rank six.
* [three-point-source.py](work/three-point-source.py) constructs the two-loop logarithmic remainder and checks its regulated leading collinear symbol.
* [collinear-root.py](work/collinear-root.py), the linked Wolfram source scripts, and [qbar-symbol-pullback.py](work/qbar-symbol-pullback.py) provide the exact collinear kinematics, root rationalization, alphabet matrix, and coefficient pullback.
* [qbar-source-assembly.py](work/qbar-source-assembly.py) assembles the five kernels and decomposes regulator logarithms; [qbar-leading-log.py](work/qbar-leading-log.py) reconstructs the highest-logarithm tensors in a four-letter basis.
* [qbar-leading-integral.py](work/qbar-leading-integral.py) records the exact highest-logarithm primitive and one direct finite-cutoff quadrature. [qbar_linear_integration.py](work/qbar_linear_integration.py) computes finite-cutoff symbols and their endpoint logarithmic decomposition, matching that primitive exactly at finite cutoff.
* [euclidean-lift.py](work/euclidean-lift.py) verifies the explicit invariant lift; the analytic argument and its perturbative assumptions are in the regularity note.
* [qbar-single-log-complete.py](work/qbar-single-log-complete.py) combines all integrated single-logarithm pieces into two exactly zero endpoint tensors. [qbar-q3-descent.py](work/qbar-q3-descent.py) verifies physical-alphabet descent without discarding cover-dependent terms.
* [qbar-left-remainder.py](work/qbar-left-remainder.py) computes regional remainder symbols; the associated exact alphabet and divisor scripts are documented in its note.
* [three-loop-target.py](work/three-loop-target.py) extracts the independent remainder and its tails; [three-loop-projection.py](work/three-loop-projection.py) constructs the required cyclic differential projection and gauge null vector.
* [qbar-finite-gram.py](work/qbar-finite-gram.py) and [qbar-finite-cobracket.py](work/qbar-finite-cobracket.py) reconstruct the finite normal forms and exact alternating-tensor factors.
* [qbar-negative-transverse.py](work/qbar-negative-transverse.py) verifies the new divisor and kernel inputs to the global BDS estimate; [qbar-cyclic-curve.py](work/qbar-cyclic-curve.py) verifies the common conic chart and interval maps.
* [qbar-finite-mixed-hybrid.py](work/qbar-finite-mixed-hybrid.py), with the factor and universal-lift scripts linked in its note, constructs the explicit mixed MPL symbol and zero-cobracket remainder.
* [qbar-pole-difference.py](work/qbar-pole-difference.py) constructs the full pole presentation and normalized norm; [qbar_norm_integration.py](work/qbar_norm_integration.py) integrates the projected finite source, and [qbar-norm-comparison.py](work/qbar-norm-comparison.py) establishes its exact cyclic differential match.
* [qbar_full_integration.py](work/qbar_full_integration.py) computes the unprojected endpoint tensors; [qbar-additional-pole-relation.py](work/qbar-additional-pole-relation.py) and [qbar-shared-fiber-relation.py](work/qbar-shared-fiber-relation.py) prove the additional multiplicative relations and exact descent to the already matched physical tensors.
* [qbar-nmhv-regional-symbol.py](work/qbar-nmhv-regional-symbol.py) pulls the complete independent NMHV coefficient symbols into all five endpoint charts and records their exact source cancellations.
* The full-divisor, nested-pole, and kernel-bound scripts linked in [qbar-nmhv-uniform.md](work/qbar-nmhv-uniform.md) supply the endpoint clearance and deeper cancellation data. [source-cut-gluing.py](work/source-cut-gluing.py) proves the finite auxiliary-gluing obstruction.
* [qbar-edge-tail.py](work/qbar-edge-tail.py) proves the weight-independent tail/gauge criterion and extracts its three-loop specialization from the saved tensors.
* [triple-cut-kernel.py](work/triple-cut-kernel.py) constructs the physical sewing kernel and routing witness; [cut-specialization.py](work/cut-specialization.py) proves the relative-quotient and coalescing-cut diagnostics; [cut-tail-coordinate.py](work/cut-tail-coordinate.py) verifies the compact path and parity-conjugate spurious divisor.
* [ope-parity-sewing.py](work/ope-parity-sewing.py) proves the operator identities and first parity-projection mismatch; [amplitude-soft-kernel.py](work/amplitude-soft-kernel.py) extracts the correlated one-gluon residue data from independent OPE input.
* [period-attachment-obstruction.py](work/period-attachment-obstruction.py) verifies the pinned K3 graph exclusion; [four-loop-ff-cut-inventory.py](work/four-loop-ff-cut-inventory.py) computes exact color support, embedding class, and bridge-cut exclusion from the supplied physical integrand.

Each script has been executed successfully. Reproduction commands and assumptions are in the linked route notes. No claim of physical all-loop completion follows from these calculations.

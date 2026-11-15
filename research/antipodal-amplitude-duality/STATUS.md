# Research status

The exploration began on 2026-11-15 after a full reading of [ENTRY.md](ENTRY.md) and the authoritative [problem](input/26-antipodal-amplitude-duality.md). The requested all-loop proposition remains unresolved. No proof or physical counterexample has been obtained. The findings below are exploratory results with explicit derivations or exact small calculations; they have not undergone a separate independent review.

## Result

| Route | Established within the stated assumptions | Missing physical input |
| --- | --- | --- |
| [Euclidean regularity](work/euclidean-regularity.md) | All-loop finite restriction from an explicit all-negative-invariant lift, local parametric analyticity, and generic infrared cancellation | Standard perturbative Feynman and BDS-like finiteness assumptions; argument awaits independent review |
| [MPL closure](work/mpl-closure.md) | A sufficient rational weight-lowering connection criterion, a necessary global monodromy test, and a precise OPE summation criterion | Physical construction of the filtration or a proof of closure of the coupled OPE sums and boundary periods |
| [Cluster geometry](work/cluster-route.md) | Rational inverse of the positive discriminant map; compatible integrable-symbol spaces; explicit coefficient ambiguity at every loop above one | A principle selecting the coefficients of the independently defined observables |
| [Differential equation](work/differential-route.md) | Exact equivalence to three first-entry/final-entry tail identities; independent two-loop source data and regulated collinear setup | Completed source integration and a relation to reversed amplitude discontinuities, with controlled endpoint terms |
| [Dual connection](work/connection-route.md) | Minus-transpose criterion; explicit two-loop pairing from independent integrated formulas | Identification of the scalar pairing with physical dual loop forms at arbitrary order |
| [OPE](work/obstruction-route.md) | Correlated soft-limit map; explicit late-order ambiguity under the listed two-particle transition axioms | Terminal transition and analytic conditions implementing the duality in the spectral integral |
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

The [left-remainder calculation](work/qbar-left-remainder.md) independently pulls back the 5168-word four-point two-loop remainder to the 84-word three-point remainder in both relevant left regions, with no regulator or longitudinal letters surviving. Exact divisor analysis extends this zero difference to every fixed deeper power-law scaling around the moving channel pole. This establishes leading regional maximal-symbol cancellation, while global uniformity and contour matching remain open.

## Continuation

Compute the finite weight-five source from its regulator-free weight-four coefficient, using the newly identified cyclic and triangle-function relations to control the size of the integral. Its two regulator-logarithm sectors are now complete at maximal-symbol level; they need not be recomputed. All five kernels are logarithmic in the rational coordinate, and the [recursive symbol integration](work/source-integration.md) supplies an executable route for linearized letters.

The [endpoint-region analysis](work/qbar-endpoint-region.md) identifies an unsuppressed left soft region and a nested soft-collinear region for the nonlinear BDS term; the corresponding right tree measure is suppressed, although individual NMHV terms need not be. The leading remainder limits are now computed. The remaining task is a uniform, contour-matched estimate near coalescing strata, or an explicit endpoint correction. Fixed-longitudinal cancellation alone cannot substitute for that step. The leading-singularity sign convention remains explicit in the source setup.

The integrated result must be compared with amplitude discontinuities, because the antipode exchanges the two ends of the symbol. A derivative-to-derivative comparison would not prove the required relation. The connection and OPE routes remain alternatives for deriving the all-order physical identification; their notes specify concrete tests and the extra data needed. Completing this three-loop source calculation would provide a mechanism test, not settle the original all-loop proposition.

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

Each script has been executed successfully. Reproduction commands and assumptions are in the linked route notes. No claim of physical all-loop completion follows from these calculations.

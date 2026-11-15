# Research status

The exploration began on 2026-11-15 after a full reading of [ENTRY.md](ENTRY.md) and the authoritative [problem](input/26-antipodal-amplitude-duality.md). The requested all-loop proposition remains unresolved. No proof or physical counterexample has been obtained. The findings below are exploratory results with explicit derivations or exact small calculations; they have not undergone a separate independent review.

## Result

| Route | Established within the stated assumptions | Missing physical input |
| --- | --- | --- |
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

* Finite Euclidean restriction of the physical amplitude at every loop.
* Weight-\(2L\) MPL representability of both specified coefficients after restriction.
* Equality of their maximal symbols for every \(L\), derived from their independent QFT definitions.

All three remain requirements of the original task. The regularity of the kinematic map does not settle the first two. Matching an allowed alphabet, solving a finite ansatz, or using duality as boundary data does not settle the third. The [source update](work/source-update.md) records recent references and distinguishes reported finite-order evidence from an all-loop theorem.

## Source calculation

Independent four-point NMHV and MHV two-loop data have been downloaded with version and hash records. The [regulated source setup](work/qbar-source.md) calculates rational projected kernels and all 88 leading letters without setting the parity root to zero prematurely. The [triangle calculation](work/qbar-triangle.md) supplies the remaining two projected kernels. At three loops the maximal-symbol source contains

\[
\mathcal R_{4,1}^{(2)}+
(R_4^{(2)}-R_3^{(2)})\mathcal R_{4,1}^{(0)}.
\]

The [three-point subtraction](work/three-point-source.md) is available explicitly. The [remaining root is a rational conic](work/collinear-root.md), with a controlled positive contour. Its [factorized longitudinal alphabet](work/qbar-longitudinal-alphabet.md) contains six kinematic factors and, for the actual two-loop NMHV input, five linear and seven quadratic longitudinal factors. The exact leading pullback of all three odd coefficient symbols vanishes.

The [five-kernel source assembly](work/qbar-source-assembly.md), excluding the nonlinear BDS term and endpoint regions, has 20,831 words. Regulator dependence survives pointwise in 4,796 words. An exact shuffle decomposition extracts the smaller coefficients of \(\log\epsilon\) and \(\log^2\epsilon\). The [highest-logarithm coefficient](work/qbar-leading-log.md) reduces further to elementary logarithms and dilogarithms in the four-letter alphabet \(u,\tau,\tau+u,1+u\tau\).

## Continuation

First evaluate the weight-two highest-logarithm source integral, then the weight-three logarithm coefficient, using a common endpoint cutoff. This is a smaller test of the required integrated regulator cancellation. All five kernels are logarithmic in the rational coordinate; the [recursive symbol integration](work/source-integration.md) gives a route to the full weight-five calculation. Establish whether endpoint regions and the nonlinear BDS term contribute beyond the fixed-longitudinal expansion. A sign convention in the displayed boundary leading singularity must remain explicit when pairing the coefficient data with the projected kernels.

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

Each script has been executed successfully. Reproduction commands and assumptions are in the linked route notes. No claim of physical all-loop completion follows from these calculations.

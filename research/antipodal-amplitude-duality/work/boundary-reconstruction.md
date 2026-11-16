# Boundary reconstruction route

The conditional all-log first-power theorem can become a global symbol theorem if the relevant physical symbol space has an injective first-power map. The published \(\mathcal C\)-space has this property at the computed low weights. This route does not require proving every higher collinear power separately, but it does require independent all-loop space membership and an all-weight injectivity theorem.

The earlier finite-jet ambiguity families do not rule out this route: [recursive physical branch-cut regularity](boundary-physical-constraint.md) excludes them. Their weak-space theorems remain valid within their stated constraints.

## Conditional reduction

Let \(V_{2L}\) be a specified linear space of pure weight-\(2L\) symbols on the simplex. It must be defined independently of the desired equality. Let \(J_{2L}\) extract the maximal length-\((2L-1)\) symbol of the ordinary first-\(v\) coefficient, retaining every power of \(\log v\) and every rational prefactor.

Suppose, at every loop, that:

1. The independently defined form-factor coefficient and the reversed, regularly restricted amplitude coefficient admit the required MPL symbols, and both symbols belong to \(V_{2L}\).
2. The map \(J_{2L}:V_{2L}\to\mathcal J_{2L-1}\) is injective.
3. Their connected-remainder first-power symbols agree by the [all-log sewing theorem](first-power-sewing.md), with its terminal completeness and physical cut/restriction identifications justified.
4. The independently fixed one-loop symbols and the specified normalization conversion agree.

Then the original maximal-symbol identity follows at every loop.

The proof is inductive. Word reversal at even weight extends to a shuffle-algebra automorphism, so it commutes with formal logarithm and exponential in the coupling series. At loop \(L\), the difference between a BDS-like coefficient and its logarithmic coefficient is a polynomial in lower-loop coefficients. Those terms agree by the induction hypothesis. The positive-weight cusp and cosmic constants do not contribute to the length-\(2L\) symbol. Hence the difference

\[
\Delta_L=
\mathcal S_{2L}(\widetilde F_3^{(L)})
-\operatorname{rev}\mathcal S_{2L}(\phi^*\widetilde A_6^{(L)})
\]

has the same maximal first-power image as the connected-remainder difference. Hypothesis 3 gives \(J_{2L}\Delta_L=0\), and hypotheses 1–2 imply \(\Delta_L=0\). The one-loop equality starts the induction.

This reduction keeps the distinction between the BDS-like observable and its connected remainder. In particular, one must not require the individually normalized BDS-like coefficients to have zero leading boundary value, or impose the remainder's logarithmic bound before subtracting the fixed lower-loop framing terms.

## Finite evidence

The [exact published-space calculation](boundary-physical-jet.md) reconstructs the primary \(\mathcal C\) symbols, then imposes \(S_3\) invariance and final entries \(d,e,f\). It finds:

| Weight | Constrained dimension over \(\mathbb Q\) | Leading boundary rank | Maximal first-power rank |
| --- | ---: | ---: | ---: |
| \(2\) | \(1\) | \(1\) | \(1\) |
| \(4\) | \(5\) | \(5\) | \(5\) |
| \(6\) | \(19\) | \(17\) | \(19\) |

The [weight-eight modular certificate](boundary-c8-jet.json) retains all 1495 primary source columns. Its literal symmetry/final-entry constraints together with the maximal first-power map have rank 1251 modulo the prime 65521. This is a rational rank lower bound. Conditional on the primary reported rational symbol-rank upper bound 1251, it proves injectivity on the corresponding rational constrained symbol quotient. The modular constrained dimension 86 is not independently asserted as an exact characteristic-zero dimension.

These are tests of specified published spaces. They do not prove that the independently defined observables belong to those spaces at arbitrary loop order. The primary construction includes empirical coaction reductions, and its observed finite-order stabilization is not an all-loop theorem.

The [recursive corner calculation](boundary-recursive-corner.md) proves more directly that the necessary corner constraints on the earlier weak weight-six space leave a 32-dimensional rational space on which the first jet is injective. Prefix depth three already removes the last kernel. No empirical higher coaction pruning enters that test.

The [intrinsic recursive construction](boundary-recursive-space.md) starts from the first letters and builds the complete modular space with the stated pair restrictions, integrability, and necessary corner conditions. It finds zero first-jet kernels through weight seven after symmetry and final entries are imposed. Completeness permits primitive integral reduction, proving rational injectivity at those weights without a published rank upper bound. The modular invariant dimensions are 1, 2, 6, 13, 32, and 75 at weights 2–7; they are not independently asserted as rational dimensions at every weight. The weight-eight attempt was stopped without a result.

## Physical input still needed

The space-membership hypothesis includes the original problem's global MPL and purity requirements; those cannot be supplied by an MPL theorem for a finite set of OPE states or a single boundary sector. For the amplitude, a regular rational symbol pullback does not automatically establish the required physical hexagon-function lift or the transformed function-level branch conditions.

The terminal hypothesis is also independent. The [CDD analysis](terminal-physical-cdd.md) constructs deformations preserving the stated terminal axioms and real-axis tests. The [quartic image test](boundary-cdd-image.md) excludes the whole two-dimensional homogeneous thermal deformation class using necessary weight-two prefix regularity, with all other source data fixed. The [weight-eight test](boundary-c8-jet.md) also excludes the three-dimensional sextic class within its stated published-space and rational-rank assumptions. These show that global observable constraints provide additional terminal-selection information, but do not establish uniqueness for every deformation, all loop orders, or omitted mixed-sheet states.

The [absolute quartic source calculation](terminal-quartic-selection.md) further selects the new coefficient from necessary prefix regularity, using only source operators and lower-loop framing. It uses no three-loop form-factor target or BFKL generator. Its two-parameter polynomial class and physical source representation remain assumptions.

Finally, injectivity must be proved in an all-weight space, not inferred from finite saturation. A useful algebraic formulation is to characterize leading-boundary-zero prefix functions and show that no nonzero integrable, \(S_3\)-invariant tensor with final entries \(d,e,f\) can have all its relevant tails in that kernel. The intrinsic recursive construction and finite coproduct tables make this a concrete structural question; they do not yet answer it uniformly.

Thus global boundary reconstruction and direct higher-power/state sewing remain alternative routes. The current results establish the first-power input and finite space diagnostics under explicit assumptions, while leaving the physical and all-weight hypotheses open.

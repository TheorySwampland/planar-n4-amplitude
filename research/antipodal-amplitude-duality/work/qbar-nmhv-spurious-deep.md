# Nested spurious-pole symbol

Date: 2026-11-15. The two additional positive-sector NMHV regions at longitudinal widths \(h^3\) and \(h^4\) have zero leading maximal-symbol source. The cancellation includes every regulator logarithm. Their four unsuppressed coefficient tensors are individually identical to the corresponding tensors in the previously computed \(h^2\) spurious chart, despite the additional alphabet collisions resolved by the finer limits.

This supplies the missing local coefficient input for the positive spurious-pole overlap. It does not prove a finite Ward identity or the all-loop antipodal proposition, and it does not determine positive-weight constants invisible to the supplied symbols.

## Geometry

Write \(s=1-u\), \(w=1-u-v\), and take \(\epsilon=h>0\). The exact spurious prefactor denominator has its small root at

\[
\tau_p=\frac h s+\frac{h^2w}{s^2}+h^3a_3+h^4a_4+O(h^5),
\qquad
a_3=\frac{w(1-v)}{s^3},
\qquad
a_4=\frac{w(1-3v+v^2-u^2)}{s^4}.
\]

The [full divisor calculation](qbar-nmhv-pole-clearance.json) finds an active logarithmic divisor associated with letters 52 and 81 whose zero differs from \(\tau_p\) by \(-uw h^3/s^3+O(h^4)\). The active letter-39 divisor has separation \(-uw^2h^4/s^4+O(h^5)\). Consequently, the earlier \(\tau=h/s+h^2T\) limit does not alone control the neighborhoods in which these zeros separate from the simple pole.

The two additional charts are

\[
\tau=\frac h s+\frac{h^2w}{s^2}+h^3T,
\tag{1}
\]

\[
\tau=\frac h s+\frac{h^2w}{s^2}+h^3a_3+h^4T.
\tag{2}
\]

No root discriminant collides at this spurious pole. The root seeds are therefore the same analytic branches as in the outer spurious chart:

\[
(r_1,r_2,\Sigma_1,\Sigma_2,\mathrm{tr}_5)
=\left(u+v,s,\frac{hu^2w}{s},v,huw\right)+o(1,1,h,1,h).
\]

The separate divisor calculation also establishes terminal clearance: after centering through \(h^4\) and refining to width \(h^5\), every other norm or root divisor has a nonzero leading unit independent of the new local coordinate. The exact prefactor pole is the only remaining local divisor. This prevents an uncomputed sequence of ever closer logarithmic zeros from evading the two tests above.

## Source calculation

The convention is unchanged from [the regional calculation](qbar-nmhv-endpoint.md): \(E_i\) denotes the even coefficient, \(G_1\) the supplied first independent odd combination, and \(S_1\) the first triangle coefficient. The common projected measures include \(\epsilon^2d\tau/dT\), with \(R_i=O_i\) and \(\bar R_i=-B_i\).

For either chart, the only unsuppressed measures obey

\[
K_{E_1}=K_{G_1}=-K_{E_4}=-K_{S_1}
=\frac{1}{sw(T-a_j)},
\qquad j=3,4.
\tag{3}
\]

Every other nonzero measure starts at order \(h^2\) in (1), and at order \(h^3\) in (2). The third even and odd measures vanish identically. Thus the full leading source is exactly

\[
\frac{E_1+G_1-E_4-S_1}{sw(T-a_j)}.
\]

The actual downloaded coefficient tensors give

\[
G_1=0,
\qquad E_1-E_4-S_1=0
\]

in both charts. These are sparse tensor identities over \(\mathbb Q\), with the regulator letter retained in every slot. The nonzero component sizes are:

| Component | Word count | Word containing the regulator | Word containing \(T\) |
| --- | ---: | ---: | ---: |
| \(E_1\) | 610 | 317 | 0 |
| \(E_4\) | 796 | 441 | 0 |
| \(S_1\) | 407 | 202 | 0 |

The table is the same for both charts. Comparison after replacing alphabet indices by their rational factors proves that all four component tensors, including \(G_1=0\), are individually identical to their outer \(h^2\)-chart tensors. This equality is recorded as `component_symbol_identical_to_depth2`, not inferred from word counts.

## Local consequence

At the final resolved pole, a pure finite-weight MPL coefficient has a power-log expansion after factoring the algebraic letter monomials. The zero leading coefficient above removes its order-one top-length part. Because the other divisors are units there, further refinements about the exact simple pole introduce no new ratio-dependent leading function. A logarithmic pole measure can add logarithms to the suppressed terms but cannot remove their positive transverse power, provided the common algebraic cutoff and analytic continuation are kept.

This is the local maximal-symbol input needed for a uniform endpoint argument. Contributions proportional to zeta values or other positive-weight periods times shorter functions remain outside the supplied-symbol calculation. A separate finite Ward–kink counterterm is not fixed by this cancellation.

## Reproduction

[qbar-nmhv-spurious-deep-alphabet.wl](qbar-nmhv-spurious-deep-alphabet.wl) computes all 88 leading letters from 124 logarithmic arguments. Root series are retained through sixth order. The largest leading logarithmic-argument valuation is four in (1) and five in (2), so the retained order resolves every argument used by the pullback. The two alphabet files are [depth three](qbar-nmhv-spurious-depth3-alphabet.json) and [depth four](qbar-nmhv-spurious-depth4-alphabet.json).

[qbar-nmhv-spurious-deep.py](qbar-nmhv-spurious-deep.py) pulls back the needed full source coefficients, computes every projected leading measure, and saves the component tensors, zero witnesses, and outer-chart comparisons in [qbar-nmhv-spurious-deep.json](qbar-nmhv-spurious-deep.json). The original source tensors and cyclic map are reused; no completed bulk integral is repeated.

```text
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-nmhv-spurious-deep-alphabet.wl
QBAR_NMHV_SPURIOUS_DEPTH=4 WolframKernel -script research/antipodal-amplitude-duality/work/qbar-nmhv-spurious-deep-alphabet.wl
uv run research/antipodal-amplitude-duality/work/qbar-nmhv-spurious-deep.py
```

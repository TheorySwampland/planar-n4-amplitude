# Linear-letter source integration

An exact implementation of the [symbol recursion](source-integration.md) now integrates longitudinal MPL symbols whose letters are constant or linear in \(\tau\). It keeps the common finite interval \(\delta<\tau<1/\delta\), then takes its leading endpoint expansion. The two complete rational even components of the single-regulator-logarithm source have been integrated in this way. Their remaining cutoff terms provide explicit targets for the other source components.

## Method and scope

[qbar_linear_integration.py](qbar_linear_integration.py) represents each input letter as \(\kappa(q)(\tau-c(q))\), or as a parameter-only \(\kappa(q)\). It applies the differential recursion one symbol weight at a time, factors all resulting rational letters over \(\mathbb Q\), and caches the integrals of repeated prefix words. Multiplicative constants and their logarithms are removed only at maximal-symbol level.

The endpoint operation replaces each polynomial letter by its first nonzero \(\delta\)-coefficient times its \(\delta\) valuation. The resulting tensor is decomposed as

\[
\mathcal S(I)=\sum_k\frac{\log^k\delta}{k!}\mathcal S(C_k)
\]

using shuffle products. Every endpoint tensor is reconstructed exactly from its recorded \(C_k\). This is a formal leading asymptotic expansion in the separate longitudinal cutoff. It does not exchange this limit with the physical transverse regulator \(\epsilon\), and it does not reconstruct function-level zeta terms.

The code operates on pure functions. External rational prefactors multiply the integrated result afterwards; treating them as constant under the full external differential would invalidate the recursion. Algebraic longitudinal letters and higher-order rational poles are not supported by this implementation.

## Finite-cutoff benchmark

For the highest \(\log^2\epsilon\) coefficient, the engine gives 44-word finite-cutoff symbols for each of the two pure integrals multiplying \(1/[(1-u)v]\) and \(1/[(1-u)w]\). These agree exactly, before the cutoff limit, with the symbol of the independent closed primitive in [qbar-leading-integral.md](qbar-leading-integral.md). Both leading endpoint symbols are zero.

The benchmark compares the new integration algorithm against the complete finite-endpoint primitive, rather than merely requiring a vanishing final result. Its data are in [qbar-linear-highest-log.json](qbar-linear-highest-log.json).

## Two single-logarithm components

The [rational-letter reduction](qbar-single-log-even.md) expresses the complete weight-three coefficients \(F_{+,1;1}\) and \(F_{+,4;1}\) using parameter letters and

\[
\tau,\quad1+\tau,\quad\tau+u,\quad1+u\tau.
\]

The extra letter \(1+\tau\) is necessary; the four-letter alphabet sufficient for the highest logarithm does not cover this sector. Define pure integrals

\[
E_1(\delta)=\int_\delta^{1/\delta}
\left(-\frac1\tau+\frac2{\tau+u}\right)F_{+,1;1}(\tau)\,d\tau,
\]

\[
E_4(\delta)=\int_\delta^{1/\delta}
\left(-\frac1\tau+\frac2{\tau+u^{-1}}\right)F_{+,4;1}(\tau)\,d\tau.
\]

Their source prefactors are respectively \(1/[(1-u)v]\) and \(1/[(1-u)w]\). The coefficients are taken from the independently supplied two-loop NMHV tensors, after the already recorded regulator and cyclic conversions.

| Integral | Input weight-three words | Finite-cutoff weight-four words | Leading endpoint words | Word count in \(C_0,C_1,C_2,C_3\) |
| --- | ---: | ---: | ---: | --- |
| \(E_1\) | 192 | 1179 | 129 | 11, 20, 5, 2 |
| \(E_4\) | 157 | 1031 | 113 | 7, 20, 3, 2 |

The full tensors and cutoff coefficients are in [qbar-linear-single-even.json](qbar-linear-single-even.json). There is no fourth power of \(\log\delta\) at this maximal-symbol level.

## Compact endpoint target

Let \(L=\log u\) and \(s=1-u\). The finite, cutoff-independent maximal symbols have the following function representatives:

\[
C_0(E_1)\simeq4\operatorname{Li}_4(u)
+\frac23L^3\bigl(\log s-\log w+\tfrac12\log v\bigr),
\]

\[
C_0(E_4)\simeq-4\operatorname{Li}_4(u)
+\frac13L^3\log v-\frac23L^3\log s.
\]

Here \(\simeq\) means equality of maximal symbols. For example, the terms with one \([1-u]\) and three \([u]\) in the first result equal four times the shuffle of \([u]^{\otimes3}\) and \([1-u]\), minus \(4[1-u]\otimes[u]^{\otimes3}\). The logarithmic shuffle rule and \(\mathcal S(\operatorname{Li}_4(u))=-[1-u]\otimes[u]^{\otimes3}\) give the displayed representative.

The two higher cutoff coefficients simplify to

\[
C_2(E_1)\simeq-4L\log w+2L\log v-4\operatorname{Li}_2(1-u),
\]

\[
C_2(E_4)\simeq2L\log v+4\operatorname{Li}_2(1-u),\qquad
C_3(E_1)=C_3(E_4)\simeq2\log(w/v).
\]

The coefficients of the actual \(\log^2\delta\) and \(\log^3\delta\) terms are \(C_2/2\) and \(C_3/6\). Thus these two even components alone contribute \(\log^3\delta\log(w/v)/(3vw)\) after their external prefactors are included. The remaining even and triangle integrals must be considered before any physical cancellation is asserted. The full \(C_1\) symbols remain in the JSON rather than being replaced by a guessed function representative.

## Remaining calculation

The second triangle component has now been separated as \(F_{s,2;1}=16\mathcal Q_3(a,b)+H\) at symbol level, as established in [qbar-triangle-q3.md](qbar-triangle-q3.md). The complete residual \(H\) uses only linear \(x\)-letters, so its logarithmic-kernel integral has also been evaluated. The implementation accepts general moving finite endpoints for this purpose.

Use the same interval for all pieces,

\[
\frac{uw}{v}+\delta<x<\frac wv-\delta.
\]

The even components can be evaluated with these endpoints by substituting the corresponding rational \(\tau(x)\) endpoint values into the linear-\(\tau\) recursion. This has been done explicitly, rather than identifying the \(x\) and \(\tau\) cutoff parameters. The resulting data are [qbar-linear-single-even-x-cutoff.json](qbar-linear-single-even-x-cutoff.json) and [qbar-linear-triangle-residual.json](qbar-linear-triangle-residual.json).

| Pure integral with common \(x\) cutoff | Finite-cutoff words | Leading endpoint words | Word count in \(C_0,C_1,C_2,C_3\) |
| --- | ---: | ---: | --- |
| Even 1 | 12621 | 1599 | 909, 142, 19, 2 |
| Even 4 | 10083 | 1513 | 847, 136, 19, 2 |
| \(H\) against \(d\log R(x)\) | 5944 | 899 | 491, 79, 14, 2 |

The last row omits its external \(1/(vw)\) prefactor. Every cutoff-logarithm decomposition reconstructs its endpoint tensor exactly. Finite parts in this table are cutoff-scheme dependent for the individual divergent pieces and must not be mixed with the compact \(\tau\)-cutoff finite parts above. The full source could become cutoff independent only after its remaining terms are included.

These other single-logarithm pieces have subsequently been completed. Rational parametrizations of their external pole discriminants make every longitudinal letter linear on a finite cover. Exact tensor descent then reconstructs their endpoint symbols in the physical alphabet without removing any cover-dependent component. The [complete calculation](qbar-single-log-complete.md) combines all pieces and obtains zero for both independent source sectors, including cutoff logarithms and finite symbols.

The cyclic identity eliminates the first triangle coefficient in favor of two even coefficients, and the [weight-four triangle identity](qbar-triangle-q4.md) provides an alternative boundary-function reduction for the \(\mathcal Q_3\) integral. The [endpoint-region analysis](qbar-endpoint-region.md) still identifies physical contributions omitted by the fixed-longitudinal approximation. Completing the bulk regulator sectors does not evaluate the finite weight-five source or prove the all-loop identity.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/qbar_linear_integration.py
uv run research/antipodal-amplitude-duality/work/qbar_linear_integration.py --single-even
uv run research/antipodal-amplitude-duality/work/qbar_linear_integration.py --single-even-x-cutoff
uv run research/antipodal-amplitude-duality/work/qbar_linear_integration.py --triangle-residual
```

The first command constructs and validates the finite-cutoff highest-logarithm result. The second computes the two single-logarithm even components with the original \(\tau\) cutoff. The last two use the common moving \(x\) cutoff. SymPy 1.14.0 is declared in the script metadata for `uv`.

The subsequent `--triangle-q3`, `--even2-cover`, and `--even3-cover` modes and their exact-descent commands are documented in [qbar-single-log-complete.md](qbar-single-log-complete.md).

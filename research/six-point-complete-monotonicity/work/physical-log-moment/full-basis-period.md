# Lower-coaction period correction

The literal lower coaction printed in arXiv:1308.2276v2 has an apparent period inconsistency. The corrected import used in [the complete weight-six adapter](full-basis-fit.md) adds

\[
\delta Q_{\rm ep}^{v}=\frac9{16}\zeta_4,
\qquad
\delta Q_{\rm ep}^{1-v}=-\frac9{16}\zeta_4,
\tag{1}
\]

with all other first entries unchanged. The correction is uniquely forced by the 858 exact integrability equations for all 33 imported odd weight-six functions within this one-parameter correction. It also removes the nonzero constant from the potentially singular \(1-v\) entry at the stated normalization point. All retained primary bytes and the [literal lower adapter](full-basis-even.md) are unchanged.

## Printed entry and boundary

The printed formula for \(Q_{\rm ep}^{v}\) begins

\[
Q_{\rm ep}^{v}
=\frac1{32}\Omega^{(2)}(u,v,w)
+\frac1{16}\Omega^{(2)}(v,w,u)
+\text{HPL and logarithmic terms},
\]

and contains no standalone \(\zeta_4\) term. See the \(Q_{\rm ep}\) subsection of [R63.tex](source/1308.2276v2/R63.tex:6510). Every remaining displayed term vanishes at \((1,1,1)\), whereas \(\Omega^{(2)}(1,1,1)=-6\zeta_4\). Hence the literal value is

\[
Q_{\rm ep}^{v}(1,1,1)=-\frac9{16}\zeta_4,
\qquad Q_{\rm ep}^{1-v}(1,1,1)=+\frac9{16}\zeta_4.
\tag{2}
\]

The paper states \(Q_{\rm ep}^{1-v}=-Q_{\rm ep}^{v}\) and chooses zero finite function value at \((1,1,1)\). The constant in (2) would produce a logarithmic singularity from the \(1-v\) entry. Equation (1) sets both entries at this point to zero. The other potentially singular entries already have zero constant there.

At the level of differential forms, (1) is the addition of

\[
\frac9{16}\zeta_4\,d\log\frac{v}{1-v}.
\]

This is a correction to the printed coaction. It is not asserted as an identity between two finite functions that both satisfy the same boundary normalization: the uncorrected printed coaction is precisely the one with the boundary problem.

## Independent exact constraint

Using the literal lower entries in the 2015 primary A-basis produces integrability residuals that are all constant rational multiples of \(\zeta_4\). The six orientations of \(A_1\), the three of \(A_4\), the three of \(A_{10}\), and \(A_{11}\) pass already; the remaining directions detect the inconsistency. No symbol or nonconstant period-dependent residual remains.

Introduce an unknown \(c\) in place of \(9/16\) in (1). [full-basis-period.py](full-basis-period.py) proves that every original residual has zero coproduct, computes its exact boundary period, and reads the coefficient of this correction directly from the primary A polynomial. The resulting 858 scalar equations have coefficient rank and augmented rank both equal to one, with unique solution

\[
c=9/16.
\]

All equation coefficients and source hashes are in [full-basis-period.json](full-basis-period.json); the literal residuals are retained in [full-basis-adapter-failure.json](full-basis-adapter-failure.json). After applying (1), the full adapter verifies all 26 source integrability relations for each of the 33 A-functions, including every period term. The previously unresolved author names work as \(N_t=N\), \(O_t=O\) without an additional shift.

This reconstruction uses new independent higher-weight integrability information to resolve the source inconsistency. It does not change the established old amplitude coproduct data or the physical ladder normalization.

```sh
uv run python research/six-point-complete-monotonicity/work/physical-log-moment/full-basis-period.py
```

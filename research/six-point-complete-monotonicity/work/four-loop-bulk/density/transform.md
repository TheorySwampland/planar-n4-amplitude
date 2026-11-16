# Exact HPL density transform

The universal binary-HPL discontinuity map is constructed exactly for all 128 input slots: the empty word and every word ending in one of length at most seven. Its output uses real HPLs of length at most six and exact rational polynomials in $\zeta_2,\zeta_3,\zeta_5$. Every branch constant is retained. Applying it to the actual four-loop projections gives [the 261-term density $\mathcal W_{11}$](w11.json) and [the 451-term density $\mathcal W_{22}$](w22.json).

These are exact function expressions, not numerical density samples. Their signs are not asserted here. They are provided to the separate density sign analysis. No amplitude coefficient was recomputed, no old certificate was retested, and no finite positivity scan was performed.

## Convention

Binary HPLs use

\[
H_0(r)=\log r,\qquad H_1(r)=-\log(1-r),\qquad
\frac{d}{dr}H_{a\omega}(r)=f_a(r)H_\omega(r),
\]

where $f_0=1/r$ and $f_1=1/(1-r)$. All output HPLs are real for $0<r<1$, including words ending in zero.

The discontinuity is upper minus lower in the original HPL argument:

\[
\mu_\omega(r)=
\frac{H_\omega(1/r+i0)-H_\omega(1/r-i0)}{2\pi i}.
\]

In particular, $\mu_1=1$. This is the convention of [the coefficient-density representation](../coefficient-density.md). Reversing to the physical variable $w=1-t$ reverses the cut orientation.

## Canonical connection formula

Introduce noncommuting symbols $e_0,e_1$ and the word-generating series

\[
\mathsf H(z;e_0,e_1)=\sum_\omega H_\omega(z)e_\omega,
\qquad
\frac{d\mathsf H}{dz}
=\left(\frac{e_0}{z}+\frac{e_1}{1-z}\right)\mathsf H.
\]

The HPL word convention is left-prefix differentiation; multiplication of these series is concatenation of words. Let

\[
\Phi(e_0,e_1)=\operatorname{Reg}_{z\to1}\mathsf H(z;e_0,e_1)
\]

be the tangentially regularized endpoint series. The local fundamental solution at one has the canonical form $\mathsf F_1(z)=P(z)(1-z)^{-e_1}$, with $P(1)=1$, and

\[
\mathsf H(z)=\mathsf F_1(z)\Phi(e_0,e_1).
\]

Under inversion $z=1/r$, the connection becomes

\[
\frac{d}{dr}\mathsf H(1/r)
=\left(\frac{e_1-e_0}{r}+\frac{e_1}{1-r}\right)\mathsf H(1/r).
\]

Thus put

\[
\widetilde{\mathsf H}(r)=\mathsf H(r;e_1-e_0,e_1),\qquad
\widetilde\Phi=\Phi(e_1-e_0,e_1).
\]

The local regular factor under inversion includes $r^{e_1}$ and still tends to one at $r=1$. Since $1-z=-(1-r)/r$, the two original boundary values satisfy

\[
\mathsf H(1/r\pm i0)
=\widetilde{\mathsf H}(r)\widetilde\Phi^{-1}
e^{\pm i\pi e_1}\Phi.
\]

Subtracting them gives the exact connection formula

\[
\boxed{
\sum_\omega\mu_\omega(r)e_\omega
=\widetilde{\mathsf H}(r)\widetilde\Phi^{-1}
\frac{\sin(\pi e_1)}\pi\Phi.}
\]

This formula fixes the integration constants that the differential recurrences alone leave undetermined. At word length at most seven, only $\Phi$ through length six is needed, because the sine series starts at length one. The required sine terms are

\[
\frac{\sin(\pi e_1)}\pi
=e_1-\frac{\pi^2}{6}e_1^3
+\frac{\pi^4}{120}e_1^5
-\frac{\pi^6}{5040}e_1^7.
\]

All even powers of $\pi$ are retained exactly, using $\pi^2=6\zeta_2$ only as an algebraic reduction.

## Endpoint regularization

[endpoint.json](endpoint.json) contains the regularized endpoint for every binary word through length six. For an admissible word beginning in zero and ending in one, its value is the usual convergent multiple zeta value. Every other word is reduced by shuffle relations:

* A trailing zero is removed using the product with $H_0(1)=0$.
* A leading one is removed using the product with the regularized $H_1(1)=0$.
* Pure powers of either endpoint logarithm have regularized value zero.

The recursion divides by the exact shuffle multiplicity of the word being eliminated. These are tangential regularized constants, not finite limits of divergent HPLs.

All 31 admissible endpoints of weights two through six reduce exactly to $\mathbb Q[\zeta_2,\zeta_3,\zeta_5]$. [The MZV table](mzv-reduction.json) and [its derivation](mzv-reduction.md) retain the complete shuffle, stuffle, duality, and linear regularization relations. The existing local exact reducer is reused; there is no numerical fitting, omitted endpoint period, or substitution by an ordinary or Hurwitz zeta value. Higher-depth MZVs are reduced by proved identities, not silently reinterpreted.

## Finite implementation

[transform.py](transform.py) builds the two endpoint series, inverts $\widetilde\Phi$ in the truncated noncommutative word algebra, multiplies by the sine and endpoint series, and expands $\widetilde{\mathsf H}$. The latter substitution is especially small: for an output prefix $p$, every zero must originate from $e_0$ with a minus sign, while every one can originate from either original letter. Consequently its real-HPL coefficients are integers $\pm1$.

Before expansion, the representation has these fixed bounds:

* 128 input discontinuity slots, including the empty word.
* At most 127 output real-HPL slots, including the empty word, through length six.
* At most 381 polynomial/HPL slots for $\mathcal W_{11}$ and 635 for $\mathcal W_{22}$.

The completed [transform table](transform.json) has 1,851 nonzero scalar entries. Each entry has homogeneous weight $|\omega|-1$, counting HPL length and zeta weights. Exact checks establish every differential recurrence,

\[
\mu_{0\omega}'=-\mu_\omega/r,\qquad
\mu_{1\omega}'=\mu_\omega/r+\mu_\omega/(1-r),
\]

the classical polylogarithms through weight seven, and every all-ones logarithmic power through weight seven. The latter checks include all required $\pi^2,\pi^4,\pi^6$ terms. Nontrivial endpoint constants are also checked explicitly. For example, with $L=H_0+H_1=\log[r/(1-r)]$,

\[
\begin{aligned}
\mu_{11}&=L,\\
\mu_{111}&=\frac{L^2}{2}-\zeta_2,\\
\mu_{011}&=\zeta_2-H_{00}-H_{01},\\
\mu_{101}&=-H_{00}-H_{10}.
\end{aligned}
\]

In particular, merely integrating the differential recurrence with zero constants would give the wrong transform. The construction and both physical density applications took approximately 0.43 seconds. [The run log](transform.log) records the representation sizes and checks.

## Physical density

For the exact source expression

\[
F_{ij}(t)=\sum_{p,\omega}A^{ij}_{p\omega}t^pH_\omega(t),
\]

the implementation applies

\[
\mathcal W_{ij}(r)
=\sum_{p,\omega}A^{ij}_{p\omega}r^{i+j-p}\mu_\omega(r).
\]

The inputs are the unchanged [193-term $F_{11}$](../../four-loop-bulk-line/hpl.json) and [333-term $F_{22}$](../recurrence-projection-2-2.json). Their physical normalization is already $\mathcal E^{(4)}=\mathtt{euvw}[4]/16$. All reversed polynomial powers are nonnegative. Empty-word input terms have zero discontinuity; zeta coefficients multiplying nonempty words are retained.

The output files contain `expression` rows with fields `power`, `word`, and `coefficient`, meaning

\[
\sum_{\text{rows}}r^{\mathtt{power}}
H_{\mathtt{word}}(r)\,\mathtt{coefficient},\qquad H_{\varnothing}=1.
\]

The coefficients are exact symbolic strings in `z2`, `z3`, and `z5`. Trailing-zero words are intentionally retained as real HPLs, allowing the sign-analysis route to choose its own shuffle or positive-log basis. [The provenance manifest](manifest.json) binds the source projections, exact MZV reducer, transformation code, and output artifacts.

## API and reproduction

The module is safe to import without writing outputs. Its `endpoint(word)` function returns the exact regularized endpoint through length six. `discontinuities()` returns the universal transform table, endpoint series, and constant connection series. The JSON files avoid requiring code imports for downstream analysis.

From the repository root:

```sh
uv run research/six-point-complete-monotonicity/work/four-loop-bulk/density/transform.py
```

The script declares its `sympy` dependency and writes only the new density artifacts. The transformation is complete; whether either physical density has a positive representation or nonnegative Mellin moments remains a separate question.

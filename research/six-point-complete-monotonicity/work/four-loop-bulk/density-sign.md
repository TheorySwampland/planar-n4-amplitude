# Positive first mixed density

**The exact four-loop density satisfies \(\mathcal W_{11}(r)>0\) for every \(0<r<1\).** This is stronger than the previous positivity theorem for its moments \(c_{11n}\). The proof combines exact endpoint inequalities with rigorous enclosures of entire compact intervals. No inference from finitely many density values or amplitude coefficients is used. The new derivation has not been independently reviewed.

## Exact function

For the physical normalization \(\mathcal E^{(4)}=\mathtt{euvw}[4]/16\), set

\[
F_{11}(t)=[a b]\mathcal E^{(4)}(1-at,1-bt,1-t),\qquad
J_{11}(t)=t^{-2}F_{11}(t).
\]

The exact radial HPL restriction gives \(J_{11}(t)=\sum_{n\ge0}c_{11n}t^n\). Using upper-minus-lower discontinuity,

\[
\mathcal W_{11}(r)=r^2\frac{\operatorname{Disc}F_{11}(1/r)}{2\pi i},
\qquad
c_{11n}=\int_0^1r^{n-1}\mathcal W_{11}(r)\,dr\quad(n\ge1).
\tag{1}
\]

The [dispersion derivation](coefficient-density.md) fixes this normalization and covers every positive third index. The [exact density record](density/w11.json) has 261 rational-period coefficients multiplying \(r^pH_\omega(r)\), with \(0\le p\le2\) and \(|\omega|\le6\). Its continuation constants are fixed by the [discontinuity transform](density/transform.json); they are not adjustable integration constants. Empty words and trailing zeros are retained.

The proof below uses this complete expression. In particular, it does not assume positivity of individual discontinuity kernels, which is false even for \(\mu_{11}(r)=\log[r/(1-r)]\).

## Positive HPL bound

Let \(A=-\log r\). If \(v\) ends in one, removal of \(q\) trailing zeros gives the exact identity

\[
(-1)^q H_{v0^q}(r)
=\sum_{j=0}^{q}\frac{A^{q-j}}{(q-j)!}
\sum_{\substack{\eta\in v\shuffle0^j\\\eta\text{ ends in }1}}H_\eta(r),
\tag{2}
\]

where shuffle multiplicities are included. Pure-zero words are \(H_{0^q}(r)=(-A)^q/q!\). Thus the complete density can be grouped as 121 real positive-kernel slots \(P_{m,v}(r)A^mH_v(r)\), including \(H_\varnothing=1\), with exact polynomial coefficients. Some coefficient polynomials are negative; positivity follows from their combined bounds, not a coefficientwise sign assertion. [The cone note](density-sign-cone.md) proves (2) and records additional reusable domination inequalities.

For every nonempty binary word \(v\) ending in one,

\[
H_v(r)=\sum_{n\ge1}a_v(n)r^n,
\qquad 0\le a_v(n)\le1.
\tag{3}
\]

Indeed, its nested-sum composition has positive integer exponents. Replacing all exponents by one gives

\[
a_v(n)\le\frac{e_{d-1}(1,1/2,\ldots,1/(n-1))}{n}
\le\frac{\prod_{k=1}^{n-1}(1+1/k)}{n}=1,
\]

where \(d\) is the number of ones. Consequently, for \(0\le r\le b<1\),

\[
0\le H_v(r)-\sum_{n=1}^N a_v(n)r^n
\le\frac{b^{N+1}}{1-b}.
\tag{4}
\]

The coefficients are computed by the exact positive recurrences

\[
a_{0v}(n)=\frac{a_v(n)}n,
\qquad a_{1v}(n)=\frac1n\sum_{k=0}^{n-1}a_v(k).
\]

Equation (4), together with interval arithmetic for the grouped polynomial and logarithmic factors, bounds the entire function over a closed interval.

## Endpoint inequality

Take \(\delta=1/4096\). The [endpoint proof](density-sign-endpoint.md) gives exact polynomials \(P_0,P_1\) and positive-coefficient majorants \(R_0,R_1\) such that

\[
|\mathcal W_{11}(r)-P_0(-\log r)|\le rR_0(-\log r)
\quad(0<r\le1/2),
\]

\[
|\mathcal W_{11}(r)-P_1(-\log(1-r))|
\le(1-r)R_1(-\log(1-r))
\quad(1/2\le r<1).
\tag{5}
\]

In particular, the leading endpoint terms are

\[
\mathcal W_{11}(r)=\frac{13}{640}(-\log r)^5+O((\log r)^4)
\quad(r\to0),
\]

\[
\mathcal W_{11}(r)=\frac{5(\zeta_2-1)}{64}(-\log(1-r))^4
+\frac{12\zeta_3-5\zeta_2}{32}(-\log(1-r))^3
+O((\log(1-r))^2).
\]

The proof uses the full bounds, rather than differentiating or extrapolating these asymptotic expressions. Near zero, it drops certified positive groups and bounds the negative groups using \(H_v(r)\le r/(1-r)\). The resulting rational polynomial \(Q_0(A)\) has all six coefficients of \(Q_0(8+x)\) strictly positive. Since \(-\log r>8\) for \(r\le\delta\), this proves positivity throughout that endpoint region.

At the other endpoint, the explicit lower polynomial is

\[
P_{1,\mathrm{low}}(L)=\frac{L^4}{20}+\frac{123L^3}{640}
+\frac{30359L^2}{20000}+\frac{134691L}{32000}
+\frac{1729560669}{140000000}.
\]

For \(L\ge8\), a monotone-ratio bound absorbs \(e^{-L}R_1(L)\); at the endpoint gate its positive reserve is

\[
P_{1,\mathrm{low}}(8)-\frac{R_1(8)}{2980}
=\frac{2085340701209}{31290000000}>0,
\qquad e^8>2980.
\]

Thus positivity holds also for \(1-r\le\delta\). All period inequalities here use rational enclosures derived from finite zeta sums and integral-test tails. [density-sign-endpoint.json](density-sign-endpoint.json) retains every polynomial, exact coefficient, and source hash.

## Continuous compact certificate

The remaining interval is \([\delta,1-\delta]\). Its two halves are expressed in arguments at most \(1/2\): use the original variable \(r\) on \([\delta,1/2]\), and \(q=1-r\) on the other half. The exact reflected expression is [density-sign-reflected.json](density-sign-reflected.json). It follows recursively from

\[
H_{a v}(1-q)=H_{a v}^{\mathrm{reg}}(1)
-\operatorname{prepend}_{1-a}\bigl(H_v(1-q)\bigr),
\]

with the tangential endpoint constants fixed by the same exact HPL continuation data.

[density-sign-cover.py](density-sign-cover.py) applies (2)–(4) with \(N=64\) and 160-bit Arb arithmetic. Every accepted cell is an enclosure of the **entire closed interval**, including rounding error, the HPL series remainder, all logarithmic factors, and all signed coefficients. The grouped coefficient polynomials are evaluated before their HPL factors. The geometric tail is at most \(2^{-64}\) in either representation.

The completed certificate contains 20 cells in \(r\) and nine in \(q\), with no unresolved cell. Their printed lower bounds exceed \(0.1615\) and \(4.7794\), respectively. Exact rational endpoint bookkeeping verifies that the cells cover both copies of \([\delta,1/2]\) with no gap. All cells, enclosures, parameters, input hashes, and coverage checks are in [density-sign-cover.json](density-sign-cover.json). The interval construction took about 0.29 seconds. This closes the compact interval and, together with (5), proves the theorem on all of \((0,1)\).

## Consequence

Equation (1) gives every Hausdorff inequality, not only the positivity of the moments:

\[
\boxed{(-1)^m\Delta^m c_{11n}
=\int_0^1r^{n-1}(1-r)^m\mathcal W_{11}(r)\,dr>0,
\qquad n\ge1,\ m\ge0.}
\]

Here \(\Delta c_{11n}=c_{11,n+1}-c_{11n}\). The strict inequalities follow from the strictly positive density on the whole interval.

There is also a stronger continuous-variable conclusion. The dispersion relation analytically continues to every real \(t<1\). With \(t=1-w\),

\[
\boxed{H_4(1,1,w)
=-\mathcal E^{(4)}_{uvw}(1,1,w)
=\int_0^1\frac{\mathcal W_{11}(r)}{(1-r+rw)^2}\,dr,
\qquad w>0.}
\]

The endpoint bounds ensure integrability, and the denominator is bounded away from zero locally in \(w>0\). Differentiating under the integral gives

\[
(-1)^m\partial_w^mH_4(1,1,w)
=(m+1)!\int_0^1\frac{r^m\mathcal W_{11}(r)}{(1-r+rw)^{m+2}}\,dr>0.
\]

Thus this boundary-line bulk kernel is CM on the entire positive \(w\)-axis. The theorem does not establish positivity of \(\mathcal W_{ij}\) for arbitrary pairs, the three-variable bulk claim, or the full four-loop amplitude claim.

## Reproduction

```sh
uv run --with sympy python research/six-point-complete-monotonicity/work/four-loop-bulk/density-sign-endpoint.py
uv run --with python-flint --with sympy python research/six-point-complete-monotonicity/work/four-loop-bulk/density-sign-cover.py
```

The exact density transform and endpoint-constant construction have separate provenance in the retained density artifacts. The four-point diagnostic is not an input to this proof, and no prior coefficient certificate is rerun.

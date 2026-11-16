# Positive second mixed density

**The exact four-loop density \(\mathcal W_{22}(r)\) is strictly positive for every \(0<r<1\).** This second bounded case tests the proposed uniform density mechanism without extending to additional normal pairs. It uses the already exact density expression, analytic endpoint bounds, and the same continuous-interval engine as the [\(\mathcal W_{11}\) proof](density-sign.md). No amplitude-coefficient scan or inference from sampled density values is used. The derivation remains pending independent review.

## Exact object and endpoint

For the physical amplitude normalization,

\[
F_{22}(t)=[a^2b^2]\mathcal E^{(4)}(1-at,1-bt,1-t),\qquad
J_{22}(t)=t^{-4}F_{22}(t)=\sum_{n\ge0}c_{22n}t^n.
\]

The exact density is

\[
\mathcal W_{22}(r)=r^4\frac{\operatorname{Disc}F_{22}(1/r)}{2\pi i},
\qquad c_{22n}=\int_0^1r^{n-1}\mathcal W_{22}(r)\,dr\quad(n\ge1).
\]

[density/w22.json](density/w22.json) retains all 451 polynomial-times-HPL terms, with polynomial degree at most four and HPL weight at most six. Empty and trailing-zero words, and all continuation periods, are included.

The [exact endpoint analysis](density22-sign-endpoint.md) gives

\[
\mathcal W_{22}(r)=\frac{13}{2560}(-\log r)^5+O((\log r)^4)
\quad(r\to0),
\]

\[
\mathcal W_{22}(r)=\frac{5(12\zeta_2-19)}{512}(-\log(1-r))^4
+O((\log(1-r))^3)
\quad(r\to1).
\]

Both leading coefficients are positive. The proof retains the full endpoint polynomials and controlled remainders, rather than using these leading terms alone. It proves positivity on

\[
0<r\le\delta_0:=1/4096,
\qquad
0<1-r\le\delta_1:=1/262144.
\]

At the first endpoint, the grouped rational lower polynomial has all coefficients strictly positive after shifting \(A=-\log r\) by eight. At the other endpoint, the gate \(B=-\log(1-r)\ge12\) gives the exact positive reserve

\[
P_{1,\mathrm{low}}(12)-\frac{R_1(12)}{160000}
=\frac{1388449192621}{35840000000}>0,
\qquad e^{12}>160000.
\]

The monotonicity of the corresponding exponential-to-polynomial ratio extends this gate to every \(B\ge12\). All coefficients and rational period bounds are retained in [density22-sign-endpoint.json](density22-sign-endpoint.json).

## Compact interval

The exact reflected expression [density22-sign-reflected.json](density22-sign-reflected.json) has 604 terms in \(q=1-r\). Thus both halves of the remaining compact interval can use HPL arguments at most \(1/2\).

The [shared grouped-HPL bound](density-sign.md#positive-hpl-bound) removes trailing zeros, retains the full coefficient cancellations, and encloses each ending-one HPL by a positive Taylor polynomial plus its geometric tail. The bound \(0\le a_\omega(n)\le1\) makes the order-64 remainder uniformly at most \(2^{-64}\) on each half. Arb arithmetic at 160 bits encloses the rational-period coefficients, logarithms, polynomial factors, series operations, and rounding errors.

[density22-sign-cover.py](density22-sign-cover.py) accepts 35 closed cells in \(r\in[\delta_0,1/2]\) and 46 in \(q\in[\delta_1,1/2]\), with no unresolved cell. Each is an enclosure of the entire interval. Exact rational endpoint checks certify complete coverage, and every density enclosure has a strictly positive lower bound. [density22-sign-cover.json](density22-sign-cover.json) retains all 81 cells, their enclosures, input hashes, and parameters. The construction took about 0.60 seconds. This proves positivity on \([\delta_0,1-\delta_1]\); the endpoint bounds complete the theorem.

## Reusable comparison

The two proved densities have different endpoint strengths:

\[
\lim_{r\to0}\frac{\mathcal W_{22}(r)}{\mathcal W_{11}(r)}=\frac14,
\qquad
\lim_{r\to1}\frac{\mathcal W_{22}(r)}{\mathcal W_{11}(r)}
=\frac{12\zeta_2-19}{8(\zeta_2-1)}\in(0,1/4).
\]

These limits constrain a possible uniform pointwise comparison; they do not establish one. The simple coefficientwise positive-HPL cone fails to certify \(\mathcal W_{22}-c\mathcal W_{11}\) for **every** constant \(c\): for example, its \(H_{1101}\) coefficient has endpoint value \(-3/32\) at \(r=0\), while the corresponding \(\mathcal W_{11}\) coefficient vanishes. Further exact incompatible coefficient bounds are in [density-sign-cone-comparison.json](density-sign-cone-comparison.json). This is a failure of that coefficient cone, not a negative density comparison.

The successful endpoint proof adds a useful operation to the cone. For \(A\ge A_0\), \(p>0\), and \(k\ge d\), if \(A_0\ge(k-d)/p\), then

\[
\boxed{e^{-pA}A^k\le e^{-pA_0}A_0^{k-d}A^d.}
\]

It follows by differentiating \(e^{-pA}A^{k-d}\). The \(22\) density has a negative power-suppressed \(rA^6\) sector that cannot be dropped as positive, unlike the corresponding grouped \(11\) term. With \(A_0=\log4096\in(8,9)\), the displayed inequality gives

\[
r^pA^6\le9\delta_0^pA^5\qquad(p\ge1),
\]

which absorbs that sector into the retained positive degree-five endpoint polynomial. This mechanism and the ending-one HPL tail bound are independent of the normal pair. A uniform all-pair theorem would still need bounds on the grouped coefficient sizes as \(i,j\) vary; the two successful finite pairs do not supply those bounds.

## Consequence and scope

All Hausdorff inequalities for this second pair are strict:

\[
(-1)^m\Delta^m c_{22n}
=\int_0^1r^{n-1}(1-r)^m\mathcal W_{22}(r)\,dr>0
\qquad(n\ge1,\ m\ge0).
\]

The dispersion relation also gives, for every \(w>0\),

\[
K_{22}(w):=J_{22}'(1-w)
=\int_0^1\frac{\mathcal W_{22}(r)}{(1-r+rw)^2}\,dr.
\]

Hence \(K_{22}\) is strictly CM on the entire positive axis. Its amplitude normalization is

\[
4K_{22}(w)=-\partial_u^2\partial_v^2\partial_w
\mathcal E^{(4)}(1,1,w)
=\partial_u\partial_vH_4(1,1,w).
\]

The uniform conjecture \(\mathcal W_{ij}\ge0\) is neither proved nor refuted by these two cases. No pair beyond \((1,1)\) and \((2,2)\) is tested in this batch, and the full three-variable bulk theorem remains open.

## Reproduction

```sh
uv run --with sympy python research/six-point-complete-monotonicity/work/four-loop-bulk/density22-sign-endpoint.py
uv run --with python-flint --with sympy python research/six-point-complete-monotonicity/work/four-loop-bulk/density22-sign-cover.py
```

These commands reuse the exact density transform and the interval engine. They do not rerun the \(11\) theorem or any previous amplitude-coefficient certificate.

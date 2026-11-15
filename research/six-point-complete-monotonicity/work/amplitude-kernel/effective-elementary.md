# Elementary coefficient grouping

Date: 2026-11-15. This note supplies the elementary harmonic grouping used in the [completed effective-counterterm CM theorem](effective-cm.md). Its scope is the elementary part of the coefficient identity in [effective-series.md](effective-series.md); the scalar-hexagon term \(D_{ijk}\) and the pair-moment lower bounds are supplied by the other components of that proof. No coefficient-box scan is used.

For a nonnegative integer \(n\), define

\[
h_n=H_n,\qquad a_n=\frac1{n+1},\qquad
\delta_n=\zeta_2-H_n^{(2)},
\qquad
T_n=\sum_{r=1}^n\frac{H_{r-1}}{r^2}.
\]

Empty sums vanish. Introduce one additional tail,

\[
\boxed{\quad
\xi_n=H_n^{(3)}-T_n-h_n\delta_n.
\quad}
\]

The notation \(H_n^{(3)}\) means the harmonic sum of inverse cubes, while \(h_n^3\) below means an ordinary cube.

## A bounded harmonic tail

The identity \(\zeta(2,1)=\zeta_3\), together with rearrangement of absolutely convergent positive sums, gives

\[
H_n^{(3)}-T_n
=\sum_{r>n}\left(\frac{H_{r-1}}{r^2}-\frac1{r^3}\right)
=h_n\delta_n+\sum_{r>n}\left(\frac{\delta_r}{r}-\frac1{r^3}\right).
\]

Therefore

\[
\boxed{\quad
\xi_n=\sum_{r>n}\left(\frac{\delta_r}{r}-\frac1{r^3}\right),
\qquad 0\le\xi_n\le a_n.
\quad}
\]

At \(n=0\), the defining finite expression gives \(\xi_0=0\). If \(n\ge1\), every summand is positive: \(r\ge2\), and the integral bound \(\delta_r\ge1/(r+1)\) gives

\[
\frac{\delta_r}{r}-\frac1{r^3}
\ge\frac1{r(r+1)}-\frac1{r^3}>0.
\]

For the upper bound, use \(\delta_r\le1/r\) and

\[
\frac1{r^2}-\frac1{r^3}\le\frac1{r(r+1)}.
\]

The latter sequence telescopes upon summation. These estimates also give the optional lower bound

\[
\xi_n\ge\max\left\{0,\ a_n-(\zeta_3-H_n^{(3)})\right\}.
\]

The ordinary quadratic tail obeys

\[
a_n\le\delta_n\le a_n+a_n^2.
\]

Both estimates follow directly by comparing the decreasing function \(x^{-2}\) with its integrals over adjacent unit intervals.

## Cumulative univariate coefficient

The definition of \(v_i\) in the coefficient note can be expressed using finite harmonic products. For \(N=i+1\),

\[
\boxed{
v_i=H_N^3+2H_NH_N^{(2)}+H_N^{(3)}-T_N+\zeta_2H_N.
}
\]

For example, expanding the cube into strictly nested harmonic sums gives

\[
\sum_{r=1}^N\left[
\frac4{r^3}+\frac{4H_{r-1}}{r^2}
+\frac{2H_{r-1}^{(2)}+3H_{r-1}^2+\zeta_2}{r}
\right]
=H_N^3+2H_NH_N^{(2)}+H_N^{(3)}-T_N+\zeta_2H_N.
\]

Rewriting everything in terms of the unshifted index \(i\) yields

\[
v_i=h_i^3+3\zeta_2h_i-h_i\delta_i+\xi_i
+a_i(3h_i^2+3\zeta_2-2\delta_i)
+4a_i^2h_i+4a_i^3.
\]

The boundary correction in the coefficient note adds \(3a_i\delta_i\). This is why the unshifted variables are convenient.

## Symmetric formula

Let

\[
E_{ijk}=B_{ijk}-D_{ijk}
=\sum_{\rm cyc(i,j,k)}
\left[(H_{i+1}+3a_i)f_{jk}+v_i+3a_i\delta_i\right].
\]

The completed logarithmic coefficient has the simple tail form

\[
f_{jk}=\frac12\left[(h_j-h_k)^2+\delta_j+\delta_k\right],
\qquad H_{i+1}+3a_i=h_i+4a_i.
\]

Define the homogeneous cubic polynomial

\[
\mathcal P_3(h_i,h_j,h_k)
=h_i^3+h_j^3+h_k^3
+\frac12\sum_{\rm cyc}h_i(h_j-h_k)^2.
\]

Then the exact elementary coefficient is

\[
\boxed{
\begin{aligned}
E_{ijk}={}&\mathcal P_3+3\zeta_2(h_i+h_j+h_k)\\
&+\frac12\sum_{\{p,q\}\subset\{i,j,k\}}
(\delta_p-\delta_q)(h_q-h_p)
+\xi_i+\xi_j+\xi_k\\
&+\sum_{\rm cyc(i,j,k)}a_i
\left[3h_i^2+2(h_j-h_k)^2+3\zeta_2
+\delta_i+2\delta_j+2\delta_k\right]\\
&+4\sum_{p\in\{i,j,k\}}(a_p^2h_p+a_p^3).
\end{aligned}
}
\]

The pair sum is over the three positions, including multiplicities if indices coincide. Its summand is symmetric under exchanging the two indices. All terms in this formula are nonnegative: \(h_n\) increases with \(n\), while \(\delta_n\) decreases, so the pairwise product has the displayed positive sign.

To check the nontrivial mixed tail algebra, the terms not carrying an explicit \(a_i\) reduce to

\[
-\sum_i h_i\delta_i
+\frac12\sum_{\rm cyc}h_i(\delta_j+\delta_k)
=\frac12\sum_{\{p,q\}}(\delta_p-\delta_q)(h_q-h_p).
\]

The cubic part can alternatively be written in a form suited to comparison with pairwise moment polynomials:

\[
\mathcal P_3
=\sum_i h_i^3+\frac12\sum_{i\ne j}h_i^2h_j-3h_ih_jh_k.
\]

Here the last product contains each of the three positions once. The negative triple-product term should be retained when comparing with \(A_{ij}+A_{jk}+A_{ki}\); replacing it by zero loses a potentially useful part of the compensation.

## Uniform error bound

The exact expression separates the main cubic and linear terms from explicit harmonic tails. For two indices \(p\le q\), write \(d=h_q-h_p\ge0\). Then

\[
\delta_p-\delta_q=\sum_{r=p+1}^q\frac1{r^2}
\le a_p\sum_{r=p+1}^q\frac1r=a_pd,
\]

and also \(\delta_p-\delta_q\le\delta_p\). Hence

\[
0\le(\delta_p-\delta_q)(h_q-h_p)
\le d\min\{\delta_p,a_pd\}.
\]

The quadratic alternative \(a_pd^2\) is sharp for adjacent indices. The alternative \(\delta_pd\) is often better for strongly separated indices.

Together with \(0\le\xi_i\le a_i\) and \(\delta_i\le a_i+a_i^2\), this yields a fully elementary upper bound on the subtracted coefficient:

\[
\begin{aligned}
E_{ijk}\le{}&\mathcal P_3+3\zeta_2\sum_i h_i
+\frac12\sum_{\{p,q\}}a_{\min(p,q)}(h_p-h_q)^2+\sum_i a_i\\
&+\sum_{\rm cyc}a_i\left[
3h_i^2+2(h_j-h_k)^2+3\zeta_2
+a_i+a_i^2+2(a_j+a_j^2)+2(a_k+a_k^2)
\right]\\
&+4\sum_i(a_i^2h_i+a_i^3).
\end{aligned}
\]

The sharper minimum bound may replace the pair term in this display whenever exact \(\delta\) tails are retained. The equality formula is preferable when the pairwise moment expression contains matching harmonic tails; the upper bound is an available fallback, not an asserted proof that the pair moments dominate it.

## Role in the completed comparison

The all-index inequality assembled in [effective-cm.md](effective-cm.md) is

\[
A_{ij}+A_{jk}+A_{ki}\ge E_{ijk}+D_{ijk}.
\]

This note removes the nested sums from \(v_i\) except for a single explicitly bounded tail, and makes the symmetric cubic and tail contributions visible. Combined with the scalar bound, the pair-moment estimates, and the exhaustive index partition recorded in the theorem, these formulas establish complete monotonicity of \(-C_{\rm eff}\) on the unit cube. The present component does not separately provide the scalar or pair-moment bounds.

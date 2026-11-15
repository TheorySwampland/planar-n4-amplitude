# Boundary sign of the effective counterterm

Date: 2026-11-15. This note studies the exact \(-C_{\rm eff}\) defined in [the common-kernel note](../amplitude-kernel.md). It gives analytic necessary-sign tests in one- and two-variable small limits. Both tests pass, including every fixed derivative order in their stated asymptotic regimes. It does not prove complete monotonicity on an open neighborhood uniformly in derivative order, or on the full simplex.

The only source input beyond the established kernel identities is the explicit two-loop pentaladder formula and its differential equation in [arXiv:1010.3679v2](../two-loop/source/1010.3679v2/diffeqsrev1v5.tex), equations labelled `twolooppl`, `H0`, `Hu`, `Hv`, and `g`. No numerical calculation is used.

## Pentaladder boundary

Fix \(0<u<1\), and put

\[
t=-\log u,\qquad s=-\log v,\qquad
L_2(u)=\operatorname{Li}_2(1-u),\qquad
f(u)=L_2(u)+\frac{t^2}{2}.
\]

The exact source formula gives

\[
\Psi^{(2)}(u,v)
=\frac{f(u)}2s^2+\beta(u)s+\chi(u)
+O\bigl(v(1+s)^M\bigr),
\qquad
\beta(u)=H_{001}(1-u)+H_{101}(1-u),
\]

for a finite logarithmic degree \(M\). The undisplayed \(\chi\) is not needed for the sign tests below. The remainder is uniform with its fixed derivatives when \(u\) ranges over a compact subinterval of \((0,1)\), with the usual change in powers of \(v\) under differentiation.

The two displayed coefficients can also be reconstructed directly. The pentaladder equation is

\[
(1-u-v)uv\,\Psi^{(2)}_{uv}
=\Psi^{(1)}(u,v),
\qquad
\Psi^{(1)}=\log u\log v+L_2(u)+L_2(v)-\zeta_2.
\]

At leading power in \(v\), the right side is \(ts+L_2(u)\). If \(a(u)s^2+b(u)s\) denotes the logarithmic part of \(\Psi^{(2)}\), then

\[
a'(u)=-\frac{t}{2u(1-u)}=\frac12f'(u),
\qquad
b'(u)=-\frac{L_2(u)}{u(1-u)}=\beta'(u).
\]

The source formula, or its previously established joint-origin coefficients, fixes the two integration constants to zero. In particular, \(a\sim t^2/4+\zeta_2/2\) and \(b\sim\zeta_2t-\zeta_3\) at small \(u\).

For the explicit function \(N\) in the common-kernel note,

\[
N(u,v)
=\frac{t}{6}s^3-\frac{t^2}{4}s^2
+\left(\frac{t^3}{6}+\zeta_2t\right)s+n_0(u)
+O\bigl(v(1+s)^M\bigr).
\]

This follows immediately from the polylogarithm inversion expansion of \(A_4(v)\). Consequently, with \(J=\Psi^{(2)}+3N\),

\[
J(u,v)=j_3s^3+j_2s^2+j_1s+j_0+O\bigl(v(1+s)^M\bigr),
\]

\[
j_3=\frac t2,\qquad
j_2=\frac f2-\frac{3t^2}{4},\qquad
j_1=\beta+\frac{t^3}{2}+3\zeta_2t.
\]

Let \(R(u,v)\) denote one summand in the common numerator of \(C_{\rm R}\):

\[
R(u,v)=u(1-u)G_u+v(1-v)G_v-(u+v)G,
\qquad G=\frac{J}{1-u-v}.
\]

At leading power in \(v\), differentiation of the factor \(1/(1-u)\) cancels the explicit \(-uG\) term, leaving

\[
R(u,v)\big|_{v^0}
=u\partial_uJ-\frac{\partial_sJ}{1-u}.
\]

Thus

\[
\begin{aligned}
R(u,v)\big|_{v^0}={}&-\frac12s^3
-\frac{(1+3u)t}{2(1-u)}s^2\\
&+\left[\frac{t^2-2L_2(u)}{1-u}-\frac32t^2-3\zeta_2\right]s
+r_0(u).
\end{aligned}
\]

This polynomial is sufficient to control every logarithm displayed below; no undetermined constant enters those coefficients.

## Two small variables

Let \(r=-\log w\), keeping \(u\) fixed. The scalar-hexagon kernel gives

\[
\Phi_6(u,v,w)\big|_{v^0w^0}
=\frac{t sr+L_2(u)(s+r)+\phi_0(u)}{1-u}.
\]

Indeed the coefficient of \(-\log w\) is the rational one-loop moment

\[
I_0(u,v)=\frac{\Psi^{(1)}(u,v)}{1-u-v}
=\frac{ts+L_2(u)}{1-u}+O\bigl(v(1+s)^M\bigr).
\]

The positive parameter formula shows at most one logarithm in either small variable separately, and symmetry in \(v,w\) fixes the second linear coefficient. This establishes the displayed logarithmic polynomial without requiring \(\phi_0\).

The joint-origin expansion already proved in [origin.md](origin.md) supplies the remaining rational pair:

\[
R(v,w)\big|_{v^0w^0}
=-\frac12(s^3+r^3+s^2r+sr^2)-5\zeta_2(s+r)+2\zeta_3.
\]

Combining \(C\) and \(C_{\rm b}\), their numerator has logarithmic part

\[
\begin{aligned}
16uvw(C+C_{\rm b})\big|_{v^0w^0}={}&
s^3+r^3+\frac12sr(s+r)-t sr\\
&+\frac{(1+3u)t}{2(1-u)}(s-r)^2
+\left[\frac{t^2}{2}+7\zeta_2+L_2(u)\right](s+r)
+d_0(u).
\end{aligned}
\]

Adding \(R(u,v)+R(u,w)+R(v,w)\) cancels all cubic terms and the pure squares. The result is

\[
\boxed{
-16uvwC_{\rm eff}\big|_{v^0w^0}
=A(u)sr+B(u)(s+r)+D(u),
}
\]

where

\[
\boxed{
A(u)=\frac{2(1+u)(-\log u)}{1-u},
\qquad
B(u)=\zeta_2+
\frac{(1+u)\operatorname{Li}_2(1-u)-u\log^2u}{1-u}.
}
\]

The constant function \(D(u)\) is not determined here. In particular, the formula is not a CM certificate for the entire leading-power boundary model.

Both displayed coefficients, after including the common factor \(1/u\), are CM. First, with \(\ell(u)=-\log u/(1-u)\),

\[
\frac{A(u)}u=2\left[\frac{\ell(u)}u+\ell(u)\right].
\]

Both terms are CM on the positive half-line, since \(\ell(u)=\int_0^1dt/(1-t+ut)\).

Second, for \(z=1-u\),

\[
\frac{B(u)}u=\sum_{n\ge0}b_nz^n,
\qquad
b_n=\zeta_2+H_{n+1}^{(2)}+\frac1{(n+1)^2}-\frac{2H_n}{n+1}>0.
\]

Here the harmonic-number convention is \(H_0=0\). For \(n\ge1\), the elementary estimate \(H_n\le(n+1)/2\) makes the last term at most one, while \(H_{n+1}^{(2)}\ge1\). The coefficient at \(n=0\) is \(\zeta_2+2\). Thus positivity holds without a Taylor cutoff. The logarithmic part

\[
\frac{A(u)sr+B(u)(s+r)}{uvw}
\]

is CM on \((0,1)^3\). The leading coefficient is strictly positive after every fixed number of \(u\) derivatives with the CM sign.

## One small variable and a collinear face

Keep \(u,v\) positive with \(u+v<1\), and send \(w\to0\). Apply the one-small-variable formula for \(R(u,w)\) and \(R(v,w)\). The remaining \(R(u,v)\) has no \(\log w\). The cubic and quadratic powers of \(r=-\log w\) again cancel exactly. The leading term is

\[
\boxed{
-16uvwC_{\rm eff}
=D_1(u,v)\,r+O(1),
}
\]

\[
\boxed{
D_1(u,v)=B(u)+B(v)-2\zeta_2
+t_ut_v\left[\frac{1+3u}{1-u}+\frac{1+3v}{1-v}\right].
}
\]

In this calculation the scalar-hexagon contribution has logarithmic coefficient \(\Psi^{(1)}(u,v)\), because \(\epsilon\to1-u-v\). Its dilogarithms are essential to the displayed cancellation.

The function \(D_1/(uv)\) is CM on the unit square. To see this, the same Taylor calculation gives

\[
\frac{B(u)-\zeta_2}{u}
=\sum_{n\ge0}\left[
H_{n+1}^{(2)}+\frac1{(n+1)^2}-\frac{2H_n}{n+1}
\right](1-u)^n,
\]

and every bracket is strictly positive by the estimate just used. The cross-logarithmic terms factor into products of

\[
\frac{t_u(1+3u)}{u(1-u)}=\frac{\ell(u)}u+3\ell(u)
\]

and \(t_v/v\), plus the exchange \(u\leftrightarrow v\). These factors are CM in the relevant domains.

Consequently this boundary test also gives the required signs for every fixed independent derivative order. It remains positive as \(u+v\to1\), with \(u,v\) bounded away from zero and one. The common integral for \(G\) is smooth across \(1-u-v=0\), so the apparent rational denominators in the closed formula do not create a singularity there. The kernel expansion at small \(w\) is uniform on such compact \((u,v)\) sets, allowing a controlled simultaneous approach to the collinear face with \(0<w<1-u-v\).

## Scope of the asymptotic sign

For the two-small-variable test, a safe regime is \(v=\rho x^p\), \(w=\sigma x^q\), with fixed \(p,q,\rho,\sigma>0\), while \(u\) remains in a compact subinterval of \((0,1)\). Normal-crossing power-log remainders then stay negligible after every fixed collection of independent derivatives. The strictly positive signed derivatives of \(A(u)/u\) imply the required signs eventually along each such path. Unrestricted joint limits with super-exponentially separated logarithms are not covered by this comparison.

For the one-small-variable test, the strictly positive signed derivatives of \(D_1/(uv)\) imply the analogous eventual signs as \(w\to0\), uniformly over compact subsets of the indicated \((u,v)\) region, including a compact portion of its collinear face.

In both cases the smallness threshold may depend on the derivative multiindex. The argument does not interchange the asymptotic limit with the quantifier over all derivative orders. It provides no counterexample to separate CM of \(-C_{\rm eff}\), and it does not prove that separate CM statement globally.

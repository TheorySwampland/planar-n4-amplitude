# Centered Mellin face kernel

This note gives an alternative positive kernel for the face \(w=1\) of the centered scalar Mellin integral. The [main ladder note](../ladder-kernel.md) establishes the physical identification and the stronger full-octant theorem. This auxiliary boundary derivation is retained as a potentially reusable mechanism and awaits independent review.

Let

\[
J_s(u,v)=\frac{(u/v)^s}{B(s)}I_s(u,v,1),\qquad B(s)=\Gamma(1+s)\Gamma(1-s),
\]

\[
I_s(u,v,1)=\int_0^\infty\!\int_0^\infty
\frac{(X/Y)^s K(X,Y;1)}{1+uX+vY}\,dX\,dY,
\qquad
K(X,Y;1)=\frac{\log\!\left(\frac{(1+X)(1+Y)}{XY}\right)}{1+X+Y}.
\]

For real \(|s|<1\) the integral converges. The result extends analytically in \(s\) near zero.

## Exact positive representation

The result is

\[
\boxed{
J_s(u,v)=\int_0^1d\lambda\int_0^1dr\int_0^1dq\,
\frac{(r/q)^s}{[r+\lambda u(1-r)][q+\lambda v(1-q)]}.
}
\]

Every parameter measure is positive. The denominators are affine in the external variables with nonnegative coefficients. The Mellin argument \(r/q\) has no external-variable dependence. Consequently every even Taylor coefficient \([s^{2k}]J_s\) is completely monotone in \((u,v)\) on the entire positive quadrant:

\[
[s^{2k}]J_s
=\frac1{(2k)!}\int_0^1d\lambda\,dr\,dq\,
\frac{\log^{2k}(r/q)}{[r+\lambda u(1-r)][q+\lambda v(1-q)]}.
\]

In particular, \(4[s^2]J_s\) has a positive CM kernel.

## Derivation

Define

\[
L_s(u)=\int_0^1\frac{a^s\,da}{[1-(1-u)a]^{1+s}}.
\]

The generalized face Feynman-parameter identity is

\[
\int\frac{(X/Y)^sK(X,Y;1)}{(1+uX+vY)^2}\,dX\,dY
=B(s)L_s(u)L_{-s}(v).
\]

It implies

\[
(1+u\partial_u+v\partial_v)J_s=(u/v)^sL_s(u)L_{-s}(v).
\]

The Mellin prefactor \((u/v)^s\) is annihilated by \(u\partial_u+v\partial_v\), so no additional term appears.

For completeness, the same identity follows directly from the supplied exact face series. Write \(U=1-u\), \(V=1-v\), \(N=m+n\), and

\[
a_{mn}(s)=\frac{(1+s)_m(1-s)_n}{m!n!(N+1)}
[\psi_1(m+1+s)+\psi_1(n+1-s)].
\]

The coefficient of \(U^mV^n\) after applying the Euler operator to the uncentered series is

\[
(N+1)a_{mn}-(m+1)a_{m+1,n}-(n+1)a_{m,n+1}
=\frac{(1+s)_m(1-s)_n}{m!n!(m+1+s)(n+1-s)},
\]

using \(\psi_1(x+1)=\psi_1(x)-x^{-2}\). This is exactly the product of the series coefficients of \(L_s(u)\) and \(L_{-s}(v)\).

Now set

\[
r=\frac{ua}{1-(1-u)a}.
\]

The interval \(a\in(0,1)\) maps to \(r\in(0,1)\), and direct substitution gives

\[
u^sL_s(u)=A_s(u),\qquad
A_s(u)=\int_0^1\frac{r^s\,dr}{r+u(1-r)}.
\]

Thus

\[
\frac{d}{d\lambda}[\lambda J_s(\lambda u,\lambda v)]
=A_s(\lambda u)A_{-s}(\lambda v).
\]

The lower endpoint vanishes. Indeed, the Mellin prefactor remains \((u/v)^s\) under common scaling, and pointwise

\[
\frac{\lambda}{1+\lambda(uX+vY)}\longrightarrow0,
\qquad
\frac{\lambda}{1+\lambda(uX+vY)}\le\frac1{1+uX+vY}
\quad(0<\lambda\le1).
\]

The right-hand side dominates the absolute Mellin integrand at any fixed \(s\) with \(|\operatorname{Re}s|<1\). Dominated convergence proves \(\lambda J_s(\lambda u,\lambda v)\to0\). Integrating the differential identity from zero to one and inserting the two \(A\) integrals proves the boxed representation.

Differentiation in \(u,v\) is locally dominated: the factors \(\lambda(1-r)/[r+\lambda u(1-r)]\) and its \(v,q\) analogue are bounded by \(1/u\) and \(1/v\). Mellin differentiation is controlled by taking a slightly larger strip \(|\operatorname{Re}s|<\rho<1\), which dominates every fixed power of \(|\log(r/q)|\). Hence the positive representation proves all derivative orders, not a finite Taylor truncation.

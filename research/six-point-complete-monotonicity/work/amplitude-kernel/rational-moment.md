# Source-normalized identification of the rational ladder integral

Let S(A,B)=A+B+AB,

\[
W(A,B)=\int_0^A\!\int_0^B\frac{da\,db}{a+b+ab},
\qquad
I_W(u,v)=\int_0^\infty\!\int_0^\infty
\frac{W(A,B)}{S(A,B)(1+uA)(1+vB)}\,dA\,dB.
\]

The exact whole-function identity is

\[
\boxed{(1-u-v)I_W(u,v)=\Psi^{(2)}(u,v)=\Omega^{(2)}(u,v,0).}
\]

This proof uses the already established physical odd-ladder integral and its exact differential relation to Ω. It does not infer the identity from a differential equation and one numerical boundary value.

## Exact two-rung pushforward

The normalized physical scalar odd ladder is H2=−O^(2)/√Δ. Its source-normalized recursion gives the positive kernel integral with two rung measures μ=dxdy/[x(1+x)(1+y)]. For the first rung set a=A1=y1/[x1(1+y1)], b=B1=y1. Then

\[
d\mu_1=\frac{da\,db}{S(a,b)},\qquad
Q_1=\frac{S(a,b)}{(1+a)(1+b)}.
\]

For the second rung, the final A=A2 and B=B2 obey

\[
B=b+(1+b)y_2,\qquad
A=a+\frac{S(a,B)}{x_2(1+B)}.
\]

Therefore y2=(B−b)/(1+b), x2=S(a,B)/[(A−a)(1+B)], and the Jacobian gives

\[
d\mu_2=\frac{dA\,dB}{S(A,B)},\qquad A>a,\ B>b.
\]

Tonelli now yields

\[
H_2(u,v,w)=\int_0^\infty\!\int_0^\infty
\frac{W(A,B)}{S(A,B)},k(q,w)\,dA\,dB,
\qquad q=(1+uA)(1+vB),
\]

with k(q,w)=log(q/w)/(q−w). Thus I_W is exactly the coefficient of the leading log(1/w) in the already identified physical scalar kernel.

## Exact source relation and loop indexing

Define

\[
V=-u(1-u)\partial_u-v(1-v)\partial_v+c(1-w)\partial_w,
\qquad c=1-u-v,
\]

\[
\mathcal D_1=w[-V+c].
\]

For every L≥1, arXiv:1806.01361v2, source labels `OdefL`, `OmfromOL`, `xdxplusydy`, gives

\[
H_L=-\partial_w\Omega^{(L+1)},\qquad
\Omega^{(L)}=\mathcal D_1H_L.
\]

Equivalently,

\[
\boxed{w\partial_w[V\Omega^{(L+1)}]=\Omega^{(L)}.}
\]

There is no loop-order shift beyond the explicitly displayed L+1. To check the operator relation, use ∂wV=−c∂w and H_L=−Ω^(L+1)_w:

\[
\mathcal D_1H_L=w[V\Omega^{(L+1)}_w-c\Omega^{(L+1)}_w]
=w\partial_w[V\Omega^{(L+1)}].
\]

This all-loop relation follows from the source’s exact finite-coupling identity, coefficient by coefficient; it is stronger than relying only on the original two-loop differential equation.

## Controlled soft endpoint

Write ρ2(A,B)=W(A,B)/S(A,B). For u,v>0 one has q≥1. Since

\[
\frac1q\le k(q,1),\qquad \frac{\log q}{q}\le k(q,1),
\]

both

\[
I_W=\int\rho_2/q,\qquad J_W=\int\rho_2\log q/q
\]

are finite, bounded by the known finite H2(u,v,1). For 0<w<1/2,

\[
H_2=I_W\log(1/w)+J_W+R(w),
\quad
0\le R(w)\le2w[J_W+I_W\log(1/w)].
\]

The derivative endpoint is even simpler. With z=w/q,

\[
-w\partial_wk(q,w)=\frac1q\frac{1-z+z\log z}{(1-z)^2}.
\]

The fraction lies between zero and one for 0<z<1, and tends to one at z=0. Dominated convergence therefore gives

\[
\lim_{w\to0^+}(-w\partial_wH_2)=I_W.
\]

Homogeneity of k implies −qkq=k+wkw, which is between zero and k. Consequently

\[
|uH_{2,u}|\le H_2,\qquad |vH_{2,v}|\le H_2.
\]

The expansion above proves wH2,wH2,u,wH2,v→0. Hence the exact source relation has the controlled limit

\[
\lim_{w\to0^+}\Omega^{(2)}(u,v,w)
=\lim_{w\to0^+}\mathcal D_1H_2
=cI_W.
\]

These bounds are locally uniform in positive u,v by comparing the positive kernel with its value at a fixed smaller positive point.

## Physical boundary normalization

The author-defined boundary is the pentabox ladder Ψ, with no freely adjustable constant:

\[
\Psi(u,v,g^2)=\Omega(u,v,0,g^2).
\]

This is explicit in arXiv:1806.01361v2 at source label `result penta` (around line 1443), restated around line 1828 and around line 3035. At two loops it is also the boundary condition in arXiv:1111.1704v2, section 4.1, below `Omega2fromtPhi6`. Therefore the limit above proves the boxed identity with the physical normalization throughout the positive quadrant. At c=0 both sides vanish; the ratio Ψ2/c has the positive removable continuation I_W.

As a consistency value, Ψ2(1,1)=−7ζ4/4 implies I_W(1,1)=7ζ4/4, but this value is not used to establish the identity.

## Immediate family extension

The same endpoint argument works with the source-normalized positive measure of H_L at every L. If

\[
H_L=\int d\rho_L\,k((1+uA_L)(1+vB_L),w),
\]

then

\[
\frac{\Psi^{(L)}(u,v)}{1-u-v}
=\int\frac{d\rho_L}{(1+uA_L)(1+vB_L)}.
\]

Thus the scalar ratio is CM on the full positive quadrant, with its removable continuation across u+v=1. Multiplication by 1−u−v proves CM of Ψ^(L) itself on u,v>0,u+v<1. This subsidiary ladder statement does not establish the amplitude conjecture.

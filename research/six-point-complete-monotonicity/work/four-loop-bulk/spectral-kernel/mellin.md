# Transverse complete monotonicity of the centered Mellin cut

This note proves positivity of every integrated transverse Taylor coefficient of every even centered Mellin cut density. The proof constructs a positive Laplace density in u,v; it does not infer the result from complete monotonicity of the original uncut function. No assertion of complete monotonicity in the cut parameter τ is made for the higher Mellin moments.

## Cut density and normalization

Let S=A+B+AB, q=(1+uA)(1+vB), and B(s)=Γ(1+s)Γ(1−s). For the centered one-ratio family define

\[
\mathcal R_s(u,v;\tau)=\frac1{B(s)}\int_{A,B>0}
\frac{(B/A)^s}{S(q+\tau)}\,dA\,dB,
\qquad \tau\ge0.
\]

For τ>0 this is exactly the normalized negative-w discontinuity of its original divided-logarithm kernel:

\[
-\frac{\operatorname{Disc}_w}{2\pi i}
\frac{\log(q/w)}{q-w}\bigg|_{w=-\tau}=\frac1{q+\tau}.
\]

Write R_(2m)=[s^(2m)]Rs. Then for every m,i,j≥0 and every u,v>0, τ≥0,

\[
\boxed{(-1)^{i+j}\partial_u^i\partial_v^j\mathcal R_{2m}(u,v;\tau)\ge0.}
\]

In particular all coefficients [x^iy^j]R_(2m)(1−x,1−y;τ) are nonnegative, uniformly in the two integer indices and in τ. This includes τ=(1−r)/r for every 0<r≤1.

## Bessel transform before Mellin extraction

For X,Y>0 and τ≥0,

\[
\frac1{XY+\tau}=\int_{a,b>0}e^{-Xa-Yb}J_0(2\sqrt{\tau ab})\,da\,db.
\]

For small τ/(XY) the identity follows from the Bessel series and gamma integrals; analytic continuation, or successive elementary Laplace transforms of J0, gives the full positive τ axis. Although this Bessel integrand has both signs, |J0(t)|≤1 for real t, so its absolute integral is bounded by 1/(XY).

Insert it with X=1+uA,Y=1+vB, set the external Laplace rates R=Aa,T=Bb, and reciprocate A=1/x,B=1/y. Then

\[
\mathcal R_s(u,v;\tau)=\int_{R,T>0}e^{-uR-vT}\,\varrho_s(R,T;\tau)\,dR\,dT,
\]

\[
\varrho_s=\frac1{B(s)}\int_{x,y>0}
\frac{(x/y)^s e^{-Rx-Ty}}{1+x+y}
J_0(2\sqrt{\tau RTxy})\,dx\,dy.
\]

At this stage the density is not asserted positive. Insert 1/(1+x+y)=∫₀∞e^(−λ)e^(−λx−λy)dλ and evaluate the normalized bilinear Bessel transform.

## Exact normalized Bessel–Mellin integral

For a,b>0,h≥0, put p=ab, d=log(b/a), z=h/p. Then

\[
\boxed{
\frac1{B(s)}\int_{x,y>0}(x/y)^s e^{-ax-by}J_0(2\sqrt{hxy})dxdy
=\frac{e^{sd}}p\,{}_2F_1(1+s,1-s;1;-z).}
\]

Indeed the nth Bessel term integrates to

\[
\frac{e^{sd}}p\frac{(1+s)_n(1-s)_n}{(n!)^2}(-z)^n.
\]

The termwise proof is absolutely convergent for |z|<1. Both sides are analytic in a connected neighborhood of the positive h axis, so it extends to h≥0. For the integral, local complex-h domination follows from the exponential bound on J0 and the inequality 2√(xy)≤εx+ε⁻¹y; the positive real axis admits such neighborhoods. The Mellin strip |Re s|<1 controls the zero endpoints.

Euler's hypergeometric transformation gives

\[
{}_2F_1(1+s,1-s;1;-z)=\frac{f_s(z)}{1+z},
\qquad f_s(z)={}_2F_1(-s,s;1;-z).
\]

The remaining sign problem is therefore entirely in the even Taylor coefficients of fs.

## Positive s² Volterra equation

The Gauss equation reduces exactly to

\[
\boxed{(z f_s')'=\frac{s^2}{1+z}f_s,\qquad f_s(0)=1,\quad zf_s'(0)=0.}
\]

Integrating twice gives

\[
f_s=1+s^2\mathcal Kf_s,
\qquad
(\mathcal Kg)(z)=\int_0^z\frac{dt}{t}\int_0^t\frac{g(q)}{1+q}dq.
\]

The operator K is positive. Let f_(2m)=K^m1. Then

\[
f_{2m}\ge0,\qquad
f_{2m}'(z)=\frac1z\int_0^z\frac{f_{2m-2}(q)}{1+q}dq\ge0.
\]

Since (K1)'=log(1+z)/z≤1, monotonicity gives f_(2m)'≤f_(2m−2), and induction gives

\[
0\le f_{2m}(z)\le\frac{z^m}{m!}.
\]

Thus the Neumann series converges locally uniformly for every finite z and complex s, and identifies the regular hypergeometric solution. All even coefficients are nonnegative at every z≥0. More explicitly,

\[
f_{2m}(z)=H_{0,-1,0,-1,\ldots,0,-1}(z)
\]

with m repetitions and kernels dt/t,dt/(1+t). For example f0=1 and f2=−Li2(−z)>0.

## Positive integrated Laplace density

For fixed R,T,λ>0 define

\[
a=R+\lambda,\quad b=T+\lambda,\quad
p=(R+\lambda)(T+\lambda),\quad
z=\frac{\tau RT}{p},\quad d=\log\frac{T+\lambda}{R+\lambda}.
\]

The exact spectral Laplace density is

\[
\varrho_s(R,T;\tau)=\int_0^\infty
\frac{e^{-\lambda}e^{sd}f_s(z)}{p+\tau RT}\,d\lambda.
\]

Consequently

\[
\boxed{
\varrho_{2m}(R,T;\tau)=\int_0^\infty
\frac{e^{-\lambda}}{p+\tau RT}
\sum_{j=0}^m\frac{d^{2m-2j}}{(2m-2j)!}f_{2j}(z)\,d\lambda\ge0.}
\]

Every summand has a nonnegative even power of the real logarithm and a nonnegative Volterra coefficient. Therefore

\[
\boxed{
\mathcal R_{2m}(u,v;\tau)=\int_{R,T>0}
 e^{-uR-vT}\varrho_{2m}(R,T;\tau)\,dR\,dT}
\]

is the required positive representation. Its transverse Taylor coefficients at u=v=1 are the exact positive moments

\[
\boxed{
[x^iy^j]\mathcal R_{2m}(1-x,1-y;\tau)
=\frac1{i!j!}\int_{R,T>0}R^iT^j e^{-R-T}
\varrho_{2m}(R,T;\tau)\,dR\,dT\ge0.}
\]

This handles the integrated density even though the individual Taylor coefficient of 1/(q+τ) need not have a fixed sign before parameter integration.

## Scalar case and scope in τ

At m=0 the formula simplifies to

\[
\varrho_0(R,T;\tau)=\int_0^\infty
\frac{e^{-\lambda}}{(R+\lambda)(T+\lambda)+\tau RT}\,d\lambda.
\]

It is itself CM in τ. Hence the scalar-hexagon cut density R0 is jointly CM in u,v,τ.

For higher even moments the factor f_(2j)(τRT/p) is increasing in its argument, while the rational denominator decreases. This proof makes no claim about their combined τ derivatives. Only transverse u,v complete monotonicity is established uniformly for every τ≥0.

## Convergence and differentiation

For |Re s|≤δ<1, the original cut integral is bounded in absolute value by the τ=0 rational Mellin integral, because q+τ≥q. That integral has finite nearby Mellin moments; equivalently its reciprocal-parameter form has endpoint bounds x^(±δ),y^(∓δ) with strict integrability margins. The Bessel substitutions preserve absolute domination since |J0|≤1. This justifies Fubini before the normalized transform is evaluated.

All logarithmic coefficients are controlled by the same two nearby absolute Mellin exponents, so coefficient extraction commutes with the displayed integrals. For any fixed transverse derivative order, powers of R,T are dominated by the exponential at a strictly smaller positive u,v point. The positive final density is finite there by the original convergent integral. Thus all signed derivatives exist and differentiation under the positive Laplace integral is justified.

The result is a newly derived spectral-kernel theorem, pending independent review. It is not a statement about cut-density positivity for arbitrary CM functions or arbitrary positive rung weights.

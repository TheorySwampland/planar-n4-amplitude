# Complete-monotonicity structure

Status: elementary structural deductions, 2026-11-15. These deductions constrain a proof or a counterexample search; they do not settle the amplitude conjecture. The target and normalization are those in [the authoritative problem](../input/38-six-point-complete-monotonicity.md). Write

\[
f_L(u,v,w)=(-1)^L\mathcal E^{(L)}(u,v,w),\qquad
g_{L,\alpha}=(-1)^{|\alpha|}\partial^\alpha f_L.
\]

## Domain geometry

The specified domain has the equivalent description

\[
P=\{(u,v,w)>0:\ u+v+w+2\sqrt{uvw}<1\}.
\]

Indeed, the additional condition \(1-u-v-w>0\) fixes the sign when taking the square root of the discriminant inequality. The defining left-hand side is strictly increasing in each positive coordinate. Therefore \(P\) is downward closed: every positive point coordinatewise below a point of \(P\) also belongs to \(P\). Every axis-aligned box whose upper corner lies in \(P\) lies in \(P\).

The domain is not convex. The points

\[
p=(0.9,0.001,0.08),\qquad q=(0.001,0.9,0.08)
\]

both have \(u+v+w=0.981\) and \(4uvw=0.000288<0.019^2=0.000361\), hence are in \(P\). Their midpoint has the same coordinate sum but \(4uvw=0.06494408>0.000361\), hence is outside.

For fixed positive \(u,v\) with \(u+v<1\), the allowed interval is

\[
0<w<W(u,v),\qquad
W(u,v)=\left(\sqrt{(1-u)(1-v)}-\sqrt{uv}\right)^2.
\]

This follows by solving \(t^2+2\sqrt{uv}\,t+u+v-1<0\) for \(t=\sqrt w\). The upper endpoint lies on \(\Delta=0\). Equivalently, write \(u=\sin^2 A\), \(v=\sin^2 B\) with \(A+B<\pi/2\); then \(W=\cos^2(A+B)\).

## Finite-difference certificate

The derivative claim has an exactly equivalent formulation using function values. For a smooth real function \(f\), define

\[
\Delta_{h,u}f(u,v,w)=f(u+h,v,w)-f(u,v,w)
\]

and analogously in the other coordinates. If the upper corner \((u+ih_u,v+jh_v,w+kh_w)\) lies in \(P\), then complete monotonicity implies

\[
(-1)^{i+j+k}\Delta_{h_u,u}^{i}\Delta_{h_v,v}^{j}\Delta_{h_w,w}^{k}f(u,v,w)\ge0.
\]

Proof: repeated application of the fundamental theorem of calculus expresses this signed finite difference as the integral of \((-1)^{i+j+k}\partial_u^i\partial_v^j\partial_w^k f\) over a product of \(i+j+k\) intervals. All sampled and integrated points lie in the lower box. Conversely, divide by \(h_u^i h_v^j h_w^k\) and let the positive steps tend to zero to recover the derivative sign. The zeroth-order case includes positivity of \(f\) itself.

Consequently, an interval-certified negative finite difference would refute the conjecture without numerical differentiation or a coproduct implementation. The explicit finite sum has \((i+1)(j+1)(k+1)\) terms, with binomial weights. High orders require enough precision to control cancellation; a negative floating-point result alone is not a certificate.

## Local Taylor formulation

On every open box contained in \(P\), reflection in an upper corner turns the problem into absolute monotonicity. In particular, if \(b\in P\), then

\[
F_b(x,y,z)=f(b_u-x,b_v-y,b_w-z),\qquad 0<x<b_u,\ 0<y<b_v,\ 0<z<b_w,
\]

has all partial derivatives nonnegative exactly when \(f\) has the required signs on that box. For an analytic amplitude, its Taylor expansion about any interior point \(q\) therefore has the local form

\[
f(q-h)=\sum_{\alpha\ge0}c_\alpha(q)h^\alpha,
\qquad c_\alpha(q)=\frac{(-1)^{|\alpha|}}{\alpha!}\partial^\alpha f(q)\ge0.
\]

Conversely, nonnegative coefficients of a genuinely convergent expansion give the signs in its positive convergence box, because termwise differentiated monomials remain nonnegative. A family of such boxes covering \(P\) is a proof strategy. Positivity of a finite Taylor truncation, or an expansion whose convergence region is unspecified, is not enough.

This local formulation does not justify a global positive Laplace measure. In particular, \(1-u\) is completely monotone on \(P\), but its logarithm has negative second \(u\)-derivative. A positive Laplace transform on the full positive orthant would be log-convex on every coordinate line, so this example cannot have such a representation agreeing on \(P\). Similarly, \((1-u)(1-v)\) is completely monotone on \(P\), but its \((u,v)\) Hessian is \(\begin{pmatrix}0&1\\1&0\end{pmatrix}\), which is indefinite. Thus general positive-semidefinite Hessian or Hankel-moment tests would impose additional hypotheses, not necessary consequences of the present bounded-domain conjecture.

## Boundary reduction by derivative support

Let \(f\) be smooth on \(P\). Suppose all its signed derivatives involving all three variables are nonnegative. For \(i,j\ge1\), put

\[
g_{ij0}=(-1)^{i+j}\partial_u^i\partial_v^j f.
\]

Then

\[
\partial_w g_{ij0}=-g_{ij1}\le0.
\]

It follows that

\[
g_{ij0}(u,v,w)\ge\lim_{t\uparrow W(u,v)}g_{ij0}(u,v,t),
\]

whenever the indicated one-sided limit exists, allowing an extended real value. Nonnegative upper-boundary traces of all these ambient derivatives therefore settle the two-variable-support sector. Once that sector is established, the same argument reduces one-variable-support derivatives to their upper endpoints in a different coordinate. Once first-derivative signs are established, positivity of \(f\) reduces similarly to its upper boundary.

This was an initial support-by-support route considered at two loops. It requires the sign of ambient derivative traces at \(\Delta=0\). The completed [two-loop proof](two-loop.md) instead obtains a positive mixed-derivative kernel and transports pure derivative signs from the simpler cube boundary. The general boundary reduction remains useful, but knowing only the restricted boundary function \(f(u,v,W(u,v))\) does not provide the necessary ambient traces: for example,

\[
\partial_u[f(u,v,W(u,v))]
=f_u(u,v,W)+f_w(u,v,W)W_u.
\]

Higher derivatives introduce further normal derivatives and derivatives of \(W\). These chain-rule terms must be handled explicitly. The vanishing adjacent-collinear limit of the remainder concerns a smaller limiting set and does not supply the full \(\Delta=0\) boundary data.

## Sufficient all-loop mechanism

Define formal logarithm coefficients by

\[
\log\mathcal E(u,v,w;-t)=\sum_{n\ge1}t^n h_n(u,v,w),\qquad
h_n=(-1)^n\left(R_6^{(n)}-\frac{\gamma_K^{(n)}}8Y\right).
\]

If every \(h_n\) were completely monotone on \(P\), the requested statement would follow. Indeed,

\[
f_L=\sum_{m_1+2m_2+\cdots+Lm_L=L}
\prod_{n=1}^L\frac{h_n^{m_n}}{m_n!}.
\]

Products and nonnegative sums preserve all mixed derivative signs by the multivariate Leibniz rule. This is a coefficientwise formal identity and requires no coupling-series convergence. It is only a sufficient criterion: complete monotonicity of the amplitude does not imply this stronger condition on its logarithm. It must not replace the stated target.

The exploration has proved this stronger condition for the first two logarithmic coefficients on the larger simplex: see [one loop](one-loop.md) and [the two-loop logarithm](two-loop-log.md). It has subsequently [refuted the condition for $h_3$](three-loop-mixed.md) by an exact small-origin expansion. Thus this particular sufficient all-loop route cannot establish the physical amplitude conjecture. Bell-polynomial identities remain useful, but the amplitude's product terms must compensate for derivatives of connected logarithmic coefficients with the wrong sign.

A second sufficient mechanism is a representation of each \(f_L\) as a nonnegative sum or convergent positive integral of products of kernels

\[
(A(\xi)+B_u(\xi)u+B_v(\xi)v+B_w(\xi)w)^{-p},\qquad
A,B_u,B_v,B_w\ge0,\quad p>0.
\]

For one such kernel, an \(\alpha\)-derivative is

\[
(-1)^{|\alpha|}\partial^\alpha Q^{-p}
=(p)_{|\alpha|}B_u^{\alpha_u}B_v^{\alpha_v}B_w^{\alpha_w}Q^{-p-|\alpha|}\ge0.
\]

This makes the integral approach constructive, but its hard step is obtaining the representation for the fixed infrared-finite normalized amplitude. The supplied [Henn–Raman paper](../input/arxiv-2407.05755v3/source/main_v6.tex), section on Feynman parametrization, supplies this mechanism for appropriate convergent scalar integrals in independent Euclidean invariants. It does not transfer automatically through rational cross-ratio changes, numerator factors, infrared subtraction, or division by a reference amplitude.

## Next direction

The two-loop positive-kernel construction now supplies a model for seeking analogous derivative representations at higher loops. A boundary reduction there would require the appropriate ambient jets, unless the derivative inequalities extend to a region with a simpler boundary as they do at two loops. For higher-loop data evaluators, finite differences offer a route to falsification requiring only amplitude values. No structural argument above establishes either an all-loop proof or a counterexample.

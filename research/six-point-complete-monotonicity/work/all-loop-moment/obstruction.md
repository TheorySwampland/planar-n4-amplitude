# Kinematic obstruction to one random CM field

Research date: 2026-11-15. The physical amplitude cannot be represented, even locally and through two loops, as the ordinary moments of a single nonnegative random completely monotone kinematic field with a fixed positive probability law. This includes a Gaussian quadratic field built from a positive matrix-valued CM kernel. The obstruction uses exact one- and two-loop functions, not a numerical moment test. It does not refute coefficientwise complete monotonicity of the amplitude, a positive coupling-Laplace representation at each separate kinematic point, or a graded random-interaction construction. The derivation awaits independent review.

## Proposed sufficient representation

Write the physical loop-signed coefficients as

\[
f_L(u,v,w)=(-1)^L\mathcal E^{(L)}(u,v,w),\qquad f_0=1.
\]

A tempting sufficient mechanism is a fixed probability space and a nonnegative field $X(u,v,w;\omega)$ such that

\[
\boxed{f_L=\frac1{L!}\mathbb E[X^L],}
\tag{1}
\]

with almost every sample path CM. Products of nonnegative CM functions are CM, so locally dominated derivatives would prove every desired derivative sign at every fixed loop. Formally this is $\mathcal E(a)=\mathbb E\exp(-aX)$; the moment identities, rather than convergence of that exponential series, are what matter here.

For the contradiction it suffices to assume (1) for $L=1,2$, finite first and second moments, and continuous sample paths with nonnegative mixed second finite differences in each coordinate pair. Smooth pathwise CM fields satisfy these weaker conditions. No exchange of a derivative with an expectation is needed below.

## One-loop separability

The exact [one-loop formula](../one-loop.md) is

\[
f_1(u,v,w)=\frac12\{g(u)+g(v)+g(w)\},
\quad g(x)=\operatorname{Li}_2(1-x)+\frac12\log^2x.
\tag{2}
\]

Choose any open rectangular box whose closure lies in $P$. Such a box exists around every interior point. For a coordinate increment $h>0$, let $\delta_{u,h}F=F(u+h,v,w)-F(u,v,w)$, and define the other increments analogously. On every rectangle in that box,

\[
\delta_{u,h}\delta_{v,k}f_1=0.
\]

The corresponding sample-path difference of $X$ is nonnegative, while its expectation is zero by (1)–(2). Hence it vanishes almost surely. Apply this argument to all three coordinate pairs and the countable collection of rectangles with rational endpoints in the box. Outside a single null set, every such mixed difference is zero. Continuity extends the identity to all rectangles in the box.

It follows that, samplewise on this box,

\[
\boxed{X(u,v,w;\omega)=A(u;\omega)+B(v;\omega)+C(w;\omega).}
\tag{3}
\]

For example one can fix a base point and define the three terms by coordinate restrictions, assigning the additive constant to any one term. The terms in this decomposition need not be individually nonnegative; only additivity is used next.

## Two-loop contradiction

The square of (3) is a sum of functions depending on at most two of the three variables. Therefore

\[
\delta_{u,h}\delta_{v,k}\delta_{w,\ell}X^2=0
\]

samplewise. Finite second moments justify taking the finite sum of expectations, so (1) would require

\[
\boxed{\partial_u\partial_v\partial_w f_2=0.}
\tag{4}
\]

The actual two-loop amplitude violates (4) strictly. Let

\[
h_2=[a^2]\log\mathcal E=f_2-\frac12 f_1^2.
\]

The exact [two-loop logarithmic identity](../two-loop-log.md) gives

\[
\partial_{uvw}h_2
=-\frac14\left(\Phi_{6,uv}+\Phi_{6,uw}+\Phi_{6,vw}\right).
\]

Since $f_1$ is separable, $\partial_{uvw}f_1^2=0$. The scalar hexagon's positive projective integral makes all three displayed second derivatives strictly positive. Consequently

\[
\boxed{
\partial_{uvw}f_2
=-\frac14\left(\Phi_{6,uv}+\Phi_{6,uw}+\Phi_{6,vw}\right)<0
}
\tag{5}
\]

on the positive cube, in particular on the chosen box in $P$. Its finite triple differences are strictly negative as well, by integrating (5) over a positive rectangle. This contradicts the zero finite differences implied by (1).

Thus no representation of the stated kind exists on any nonempty open subset of $P$. The conclusion is local and does not impose a global Bernstein theorem on a bounded domain.

## Matrix specialization

For a finite positive matrix $A(u,v,w)$ and a standard real Gaussian vector $Z$, the field $X=Z^TAZ$ gives

\[
\mathbb E e^{-aX}=\det(I+2aA)^{-1/2}.
\]

If every signed mixed derivative of $A$ is positive semidefinite, then $X$ is pathwise CM. The preceding obstruction applies. Equivalently, $f_1=\operatorname{Tr}A$ is separable, while $\partial_{uv}A$ is positive semidefinite with trace zero. Thus $\partial_{uv}A=0$, and cyclically. The matrix itself is additive in the three variables, so

\[
f_2=\frac12(\operatorname{Tr}A)^2+\operatorname{Tr}A^2
\]

has zero full-support triple derivative. The same trace argument applies to a suitably smooth positive trace-class operator kernel whenever the indicated traces exist.

Noncommutativity can produce wrong-sign mixed derivatives of connected logarithmic coefficients in other examples. It does not remove this physical obstruction, which occurs one loop earlier and follows from the exact separable first coefficient.

## Remaining moment route

Positive Hankel matrices of the numbers $L!f_L$ at a fixed kinematic point do not test the pathwise kinematic conditions used here. Passing finitely many such tests is therefore consistent with the obstruction, and cannot establish a common CM random field.

The argument also does not exclude a formal graded construction

\[
\mathcal E(a)=\mathbb E\exp\left(\sum_{L\ge1}(-a)^L X_L\right),
\]

where each $X_L$ is a nonnegative pathwise CM field. Its coefficient is an expectation of a positive Bell polynomial in the $X_L$. A new $X_2$ can have genuine three-variable dependence even when the expectation of $X_1$ is separable. Such a construction needs an amplitude-preserving origin or recursion; introducing unknown fields at every loop is not by itself a solution of the amplitude problem.

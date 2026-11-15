# Cubic joint Mellin direction

Date: 2026-11-15. The degree-three joint parameter direction survives integration: it cannot be a constant linear combination of the three old cubic one-ratio functions. An exact large-diagonal beta-integral limit proves this without numerical dimension fitting. It also fixes the coefficient that a proposed collapse to \(\zeta_3\Phi_6\) would require. No purity, primitive-class identification, or amplitude-span claim follows from this calculation. The new derivation awaits independent review.

## Ray normalization

Use the family in [joint-mellin.md](../joint-mellin.md), and write

\[
\mathcal J(s,t)=\sum_{p,q\ge0}J_{pq}s^pt^q.
\]

Let \(K_n^A=[r^n]J_r(u,v,w)\) denote the established one-ratio family with weight \((\alpha_3/\alpha_5)^r\), and let \(B,C\) denote its cyclic orientations \((v,w,u)\), \((w,u,v)\). The exact restrictions are

\[
\mathcal J(s,0)=J_{-s}^{C},\qquad
\mathcal J(0,t)=J_t^{A},\qquad
\mathcal J(s,-s)=J_s^{B}.
\]

Consequently

\[
J_{10}=-K_1^C,\quad J_{01}=K_1^A,\quad
K_1^A+K_1^B+K_1^C=0,
\]

\[
J_{20}=K_2^C,\quad J_{02}=K_2^A,\quad
J_{11}=K_2^A+K_2^C-K_2^B.
\]

The established normalization is \(K_2^i=-P_i/(4\sqrt\Delta)\). At degree three,

\[
J_{30}=-K_3^C,\quad J_{03}=K_3^A,\qquad
J_{12}-J_{21}=K_3^A+K_3^B+K_3^C.
\]

The last relation leaves precisely one new direction modulo the old rays.

## Cubic parameter complement

Set \(X=\log(\alpha_1/\alpha_3)\), \(Y=\log(\alpha_3/\alpha_5)\). The old cubic span is

\[
\operatorname{span}\{X^3,Y^3,(X+Y)^3\}.
\]

A complement is

\[
\boxed{
p(X,Y)=(X-Y)(2X+Y)(X+2Y)
=2X^3+3X^2Y-3XY^2-2Y^3.
}
\]

Its mixed cubic coefficients are opposite, whereas the two mixed coefficients in every old-span polynomial are equal. Thus it is outside that three-dimensional span. It is invariant under the cyclic map \((X,Y)\mapsto(Y,-X-Y)\), and also under \((X,Y)\mapsto(-X,X+Y)\), which exchanges \(\alpha_1,\alpha_3\). Hence it is invariant under the full permutation group of the three odd parameters. The polynomial \(XY(X+Y)\) would not be a new complement: it is already \(((X+Y)^3-X^3-Y^3)/3\).

For \(A=X+Y=\log(\alpha_1/\alpha_5)\), \(B=Y\),

\[
p=2A^3-3A^2B-3AB^2+2B^3.
\]

The corresponding normalized Mellin combination is

\[
J_p=12J_{30}-6J_{21}-6J_{12}+12J_{03}.
\]

For the raw unnormalized integral, this differential combination inserts exactly the polynomial \(p\). The normalized family additionally contains its explicit gamma-factor counterterms.

## Exact large-diagonal limit

Let \(u=v=w=R\to+\infty\), and put

\[
(\sigma_1,\sigma_2,\sigma_3)=(s,t,-s-t),
\qquad \mathcal B(s,t)=\prod_{a=1}^3\Gamma(1+\sigma_a).
\]

Choose the positive projective section \(\alpha_1+\alpha_3+\alpha_5=1\), and rename

\[
(p_1,p_2,p_3)=(\alpha_1,\alpha_3,\alpha_5),\qquad
(q_1,q_2,q_3)=(\alpha_4,\alpha_6,\alpha_2).
\]

The common Feynman polynomial is then

\[
F_R=C(p)+p\mathbin{\cdot}q+R E(q),
\quad
C(p)=p_1p_2+p_2p_3+p_3p_1,
\quad E(q)=q_1q_2+q_2q_3+q_3q_1.
\]

Rescale \(q=R^{-1/2}Q\). The even-parameter measure contributes \(R^{-3/2}\), and the denominator becomes \(C(p)+E(Q)+R^{-1/2}p\cdot Q\). Therefore

\[
R^{3/2}\mathcal J(s,t;R,R,R)
\longrightarrow
\frac2{\mathcal B(s,t)}
\int_{\sum p_a=1}\!\prod_ap_a^{\sigma_a}\,dp
\int_{Q_a>0}\frac{d^3Q}{[C(p)+E(Q)]^3}.
\]

Both integrals can be evaluated elementarily. First,

\[
\int_{Q_a>0}\frac{d^3Q}{[C+E(Q)]^3}
=\frac{\pi^2}{8C^{3/2}}.
\]

For example, integrate \(Q_1\) to obtain \(1/[2(Q_2+Q_3)(C+Q_2Q_3)^2]\), scale out \(C\), and put \(Q_2=r e^h\), \(Q_3=r e^{-h}\). The remaining factors are \(\frac12\int_0^\infty dr/(1+r^2)^2\int_{-\infty}^{\infty}dh/\cosh h=\pi^2/8\).

For the odd triangle, projective homogeneity allows the section \(p_3=1\). Its exact integral is

\[
\begin{aligned}
T(s,t)
&=\int_0^\infty\!\int_0^\infty
\frac{x^sy^t\,dx\,dy}{(xy+x+y)^{3/2}}\\
&=B(1+s,\tfrac12-s)\,B(\tfrac12+s+t,\tfrac12-t)\\
&=\frac{\Gamma(\tfrac12-s)\Gamma(\tfrac12-t)
\Gamma(\tfrac12+s+t)}{\Gamma(\tfrac32)}.
\end{aligned}
\]

The two beta integrals follow by integrating \(x\) first, then \(y\). In particular \(T(0,0)=2\pi\). Combining the constants gives

\[
\boxed{
R^{3/2}\mathcal J(s,t;R,R,R)
\longrightarrow\frac{\pi^3}{2}\,Q(s,t),
\qquad
Q(s,t)=\prod_{a=1}^3
\frac{\Gamma(\tfrac12-\sigma_a)}
{\Gamma(\tfrac12)\Gamma(1+\sigma_a)}.
}
\]

This limit is locally uniform in a complex neighborhood of \((0,0)\). Indeed the denominator before the limit is bounded below by \(C+E\). For \(|\Re s|,|\Re t|\le\delta<1/8\), the absolute numerator is bounded by the sum of its values at the four real corners of that square. Each resulting integral is finite by the beta formula, since all three \(\Re\sigma_a<1/2\). The gamma normalization is bounded and holomorphic there. Dominated convergence and Cauchy's coefficient formula therefore justify taking any fixed Mellin coefficient in the limit.

## Noncollapse and its scope

The polygamma values at \(1/2\) and 1 give

\[
\log Q
=\zeta_2\sum_a\sigma_a^2
+\frac83\zeta_3\sum_a\sigma_a^3+O((s,t)^4)
=2\zeta_2(s^2+st+t^2)-8\zeta_3st(s+t)+O((s,t)^4).
\]

Since \(Q\) has no linear term, its cubic term equals the cubic term of its logarithm. Hence

\[
\boxed{
J_{21}(R,R,R)=J_{12}(R,R,R)
\sim-4\pi^3\zeta_3R^{-3/2}.
}
\]

On every symmetric diagonal, simultaneous permutation of \(p_a,q_a\) leaves the full measure invariant. Each old one-ratio ray is therefore even in its Mellin parameter, so

\[
K_3^A(R,R,R)=K_3^B(R,R,R)=K_3^C(R,R,R)=0
\]

exactly for every \(R>0\). The nonzero asymptotic above proves that the integrated joint cubic direction cannot be a constant linear combination of these three old cubic functions. Equivalently,

\[
J_p(R,R,R)\sim48\pi^3\zeta_3R^{-3/2}
\sim96\zeta_3\Phi_6(R,R,R).
\]

The raw \(p\)-moment instead has leading ratio \(84\zeta_3\Phi_6\); the difference is the gamma-normalization contribution. These normalization constants must not be interchanged.

The large-diagonal test fixes the only possible constants for a restricted collapse to old rays and \(\zeta_3\Phi_6\): \(-8\) for \(J_{21}\), or \(96\) for \(J_p\). The separate [Mellin–Barnes origin expansion](mellin-barnes.md), recorded exactly in [origin.json](origin.json), rules out that collapse. With \(L=\log x\), it gives

\[
J_{21}(x,x,x)\big|_{\rm LP}=-\frac{\zeta_2}{8}L^4+O(L^3),
\]

whereas \(\Phi_6|_{\rm LP}\) has degree three. The old cubic rays vanish on this diagonal, so they cannot cancel the mismatch. This comparison alone would still permit more general lower products. The stronger [primitive certificate](cubic-primitive.md), combined with [the branch-class theorem](branch-class.md), now excludes all lower products modulo the cyclic ladder space for the actual joint cubic direction.

Although the large diagonal lies outside the amplitude's target domain, it is legitimate for this functional independence test: the candidate family is analytic throughout the connected positive octant. An identity of its analytic functions on the open target domain would continue to that octant. No positivity inference for the amplitude is drawn from this continuation.

## Exact algebra record

[cubic.wl](cubic.wl) records the cubic complement, its permutation symmetries, the rank difference, and the exact gamma expansion through degree three:

```sh
WolframKernel -script research/six-point-complete-monotonicity/work/joint-mellin/cubic.wl
```

The analytic integral and dominated-convergence arguments above supply the function-level conclusion; a polynomial dimension count alone would not establish it.

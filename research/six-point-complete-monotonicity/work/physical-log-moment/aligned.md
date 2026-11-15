# Aligned physical-rung moment

Research date: 2026-11-15. The aligned normalized moment

\[
Q(u,v,w)=[t^2]\mathcal J_W(0,t;u,v,w)
\]

is not a constant linear combination of the three same-orientation indexed odd ladders at weight seven, after their scalar normalization. Its highest origin logarithms do match such a combination, so that asymptotic match alone would give a false full-function identification. The exact obstruction is the complete \((1,1,w)\) Stieltjes-density calculation in [ray.md](ray.md). This result does not exclude additional lower-weight products or other cyclic orientations. The derivation awaits independent review.

## Exact Mellin data

The physical branch is fixed by [the weighted Mellin transform](mellin-transform.md) and [the closed Dirichlet source factor](dirichlet-source.md). On the aligned ray \(s=0\), set

\[
A=a+t,\qquad B=b-t,\qquad C=1-a-b,
\]

where \(a,b,c\) are kinematic Mellin variables. Then

\[
\widehat{\mathcal J_W}(a,b,c;0,t)
=\widehat{\mathcal J}(a,b,c;0,t)
\left\{\frac12\left[\psi_1(A)+\psi_1(B)
-(\psi(A)-\psi(B))^2\right]-3\zeta_2\right\}.
\]

This is an exact integral transform, including the gamma normalization, rather than a fitted relation in the pure basis. It determines the bounded origin calculation below without identifying the entire weighted function with any ladder vector.

## Highest origin logarithm

Write \(\ell_u=-\log u\), \(\ell_v=-\log v\), and \(\ell_w=-\log w\). The leading pole of the unweighted Mellin factor near \(a=b=c=t=0\) is

\[
\frac1{a(a+t)b(b-t)c^2},
\]

while the leading pole of the rung factor is \(1/[(a+t)(b-t)]\). Hence the highest-logarithmic part of the quadratic coefficient follows from

\[
[t^2]\frac1{ab(a+t)^2(b-t)^2c^2}
=\frac3{a^5b^3c^2}-\frac4{a^4b^4c^2}
+\frac3{a^3b^5c^2}.
\]

The inverse Mellin transform gives the exact degree-seven leading-power polynomial

\[
\boxed{Q\big|_{\mathrm{LP},\deg\log=7}
=\ell_w\left(\frac{\ell_u^4\ell_v^2+\ell_u^2\ell_v^4}{16}
-\frac{\ell_u^3\ell_v^3}{9}\right).}
\]

Multiplication by \(r=\sqrt\Delta=1+O(u+v+w)\) leaves this polynomial unchanged. Gamma-normalization terms and the less singular polygamma terms affect lower logarithmic degrees, so they are not dropped in a proposed full identity; they are simply irrelevant to this particular highest-degree coefficient.

For comparison, put

\[
M_{51}=\ell_u^5\ell_v+\ell_u\ell_v^5,
\quad M_{42}=\ell_u^4\ell_v^2+\ell_u^2\ell_v^4,
\quad M_{33}=\ell_u^3\ell_v^3.
\]

The exact coproduct residues of the source-normalized ladders in [the weight-seven map](../four-loop-kernel/ladder-span.md) give

\[
\begin{aligned}
\mathcal O^{(1)}_4\big|_7
&=\ell_w\left(-\frac2{15}M_{51}+\frac13M_{42}-\frac49M_{33}\right),\\
\mathcal O^{(2)}_2\big|_7
&=\ell_w\left(-\frac1{10}M_{51}+\frac16M_{42}-\frac29M_{33}\right),\\
\mathcal O^{(3)}_0\big|_7
&=\ell_w\left(-\frac1{120}M_{51}-\frac1{36}M_{33}\right).
\end{aligned}
\]

Here the subscript \(7\) means only the degree-seven leading-power logarithm. These three polynomials are independent. Matching the weighted moment therefore forces the unique bare-ladder coefficients

\[
\boxed{rQ\big|_7
=\left(\mathcal O^{(3)}_0-\mathcal O^{(2)}_2
+\frac{11}{16}\mathcal O^{(1)}_4\right)\big|_7.}
\]

In particular, a bare ansatz using only \(\mathcal O^{(2)}_2\) and \(\mathcal O^{(1)}_4\) already fails at this level. Adding \(\mathcal O^{(3)}_0\) repairs the highest polynomial, but not the full function.

[aligned-leading.wl](aligned-leading.wl) and [aligned-leading.m](aligned-leading.m) preserve this exact calculation. The coproduct method uses \(y_i=u_i\) times analytic units at the origin. For a homogeneous degree-\(n\) logarithmic polynomial, Euler's identity gives the recursion

\[
P_n=-\frac1n\sum_{i=u,v,w}\ell_i(C_i+C_{y_i})P_{n-1},
\]

starting from \(G[0,1]=1\). Thus the three displayed ladder polynomials come from exact residue matrices, not sample values or a truncated numerical continuation.

## Exact line obstruction

The source's complete line formula gives, for \(0<w<1\),

\[
-\frac{\mathcal O^{(1)}_4(1,1,w)}r=16H_3(1,1,w),
\quad
-\frac{\mathcal O^{(2)}_2(1,1,w)}r=16H_3(1,1,w),
\quad
-\frac{\mathcal O^{(3)}_0(1,1,w)}r=3H_3(1,1,w).
\]

Here \(H_3=-\mathcal O^{(3)}/r\) is the physical third odd ladder. Therefore every same-orientation linear combination restricts to a constant multiple of the single line function \(H_3\). The highest-logarithm combination above would in particular predict \(Q(1,1,w)=2H_3(1,1,w)\).

The direct positive-parameter reduction in [ray.md](ray.md) instead writes the full normalized weighted generator on that line in the common kernel

\[
k(q,w)=\frac{\log(q/w)}{q-w},\qquad q\ge1.
\]

Its density has the exact endpoint expansion, uniformly for small \(t\),

\[
\nu_t(1+\rho)=\rho\,C(t)+O(\rho^2),
\]

\[
C(t)=\psi(3)-\frac12\left[(1-t)\psi(2-t)+(1+t)\psi(2+t)\right]
=\frac12+\sum_{n\ge1}(\zeta_{2n+1}-\zeta_{2n})t^{2n}.
\]

Consequently the quadratic coefficient satisfies

\[
\boxed{[t^2]\nu_t(1+\rho)
=(\zeta_3-\zeta_2)\rho+O(\rho^2),}
\]

whose linear coefficient is nonzero because \(\zeta_3<\zeta_2\). The physical \(H_3\) density is \(O(\rho^2)\). Injectivity of the common Stieltjes transform proves that \(Q(1,1,w)\) is not any constant multiple of \(H_3(1,1,w)\). This excludes every bare same-orientation weight-seven indexed-ladder ansatz, independently of the origin-polynomial fit.

## Scope

The result is an analytic obstruction to a specific full-function shortcut. It does not exclude representations involving lower-weight products, nor a larger cyclic or non-ladder space. Those corrections can change the line density and must be included explicitly in any further identity. The raw square moment remains CM by its nonnegative parameter weight; this line obstruction makes no claim against that theorem or against four-loop amplitude complete monotonicity.

The weighted Horn source and exact Mellin transform remain the controlled route to a larger pure-basis identification. No further generic basis solve is needed to establish the obstruction recorded here.

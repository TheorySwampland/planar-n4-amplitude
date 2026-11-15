# Three-loop value bound

Research date: 2026-11-15. This finite Taylor argument proves $-\mathcal E^{(3)}>779/1000$ on the positive simplex. Its derivative premise has now been established by the bulk, face, and line theorems assembled in [the complete three-loop proof](three-loop-cm.md). The argument below is retained in its reusable conditional form. The new results have not been independently reviewed.

## Claim

Suppose every nonzero independent derivative of $-\mathcal E^{(3)}$ has the CM sign on $(0,1)^3$, with the established regular boundary values at $(1,1,1)$. Then

\[
-\mathcal E^{(3)}(u,v,w)>B>\frac{779}{1000},
\qquad u,v,w>0,\quad u+v+w<1,
\]

where

\[
B=-\frac{59}{15}\zeta_2^3-\zeta_3^2
+\frac{118}{45}\zeta_2^2+\frac{3301}{1296}\zeta_2
+\frac{131353}{15552}
=0.7793214802\ldots.
\]

Thus, under that derivative hypothesis, the zeroth-order inequality follows from a finite Taylor bound. No convergence or infinite Taylor expansion is needed.

## Exact boundary coefficient

Put $z_1=1-u$, $z_2=1-v$, $z_3=1-w$, and

\[
F(z_1,z_2,z_3)=-\mathcal E^{(3)}(1-z_1,1-z_2,1-z_3).
\]

The exact [line restriction](three-loop-line/hpl.json) and [first normal restriction](three-loop-face/strip.json) give

\[
\begin{aligned}
c_0&=F(0,0,0)=-\frac{59}{15}\zeta_2^3-\zeta_3^2,\\
c_1&=[z_1]F=\zeta_2^2+\frac{\zeta_2}{2}+\frac32,\\
c_2&=[z_1^2]F=-\frac3{10}\zeta_2^2+\frac{11}{32}\zeta_2+\frac{175}{128},\\
c_3&=[z_1^3]F=-\frac{79}{180}\zeta_2^2+\frac{557}{1296}\zeta_2+\frac{10543}{7776},\\
c_{11}&=[z_1z_2]F=\frac{21}{10}\zeta_2^2.
\end{aligned}
\]

Permutation symmetry supplies the other copies of these coefficients. The four nonconstant coefficients displayed here are strictly positive. The mixed coefficient $c_{11}$ follows directly from $[x](C(x)/x+B(x))$ in the first normal formula; it does not require a new bulk derivative evaluation.

## Finite Taylor reduction

Under the stated hypothesis, $F$ has nonnegative derivatives of every positive order in the open cube. Apply the ordinary one-variable Taylor theorem through degree three to $t\mapsto F(tz)$ on $0\le t\le1$. The fourth directional derivative is nonnegative. The unlisted mixed cubic coefficients at the boundary are also nonnegative by continuity. Hence

\[
F(z)\ge P(z):=c_0+c_1\sum_i z_i+c_2\sum_i z_i^2
+c_{11}\sum_{i<j}z_i z_j+c_3\sum_i z_i^3.
\]

The polynomial $P$ is strictly increasing in each coordinate on $[0,1]^3$. On the target simplex, $\sum_i z_i>2$, so its infimum there is bounded by its minimum on $\sum_i z_i=2$.

For this boundary minimum write $t_i=1-z_i\ge0$, $\sum_i t_i=1$, and $p_j=\sum_i t_i^j$. Direct expansion gives

\[
P=K+D p_2+c_3(p_2-p_3),
\]

\[
K=c_0+2c_1+c_2+\frac32c_{11},
\qquad D=c_2-\frac12c_{11}+2c_3.
\]

The exact scalar inequalities are

\[
0<D<\frac{c_3}{3}.
\]

For three nonnegative numbers of sum one,

\[
p_2-p_3\ge\frac{1-p_2}{3}.
\]

Indeed, if $e_2=\sum_{i<j}t_i t_j$ and $e_3=t_1t_2t_3$, this is $e_2\ge9e_3$. For positive $t_i$, divide by $e_3$ and use $\sum_i1/t_i\ge9$; the boundary case follows by continuity. Since $p_2\le1$,

\[
P\ge K+\frac{c_3}{3}+\left(D-\frac{c_3}{3}\right)p_2
\ge K+D=B.
\]

Equality for the polynomial occurs at permutations of $(z_1,z_2,z_3)=(1,1,0)$. The strict inequality in the open target simplex follows by its strict coordinate monotonicity. [The arithmetic certificate](three-loop-value/certificate.json) encloses every scalar inequality by rational zeta bounds and proves $B>779/1000$. Its [generator](three-loop-value/certificate.py) derives the coefficients from the retained exact boundary restrictions.

## Established derivative premise

The established line theorem and the following two cube statements imply the nonzero-derivative hypothesis:

* $\mathcal E^{(3)}_{uvw}$ is CM on $(0,1)^3$. This follows from CM of both terms in the exact regrouping, including the [effective-counterterm theorem](amplitude-kernel/effective-cm.md).
* On each face with the third coordinate equal to one, $-\partial_u\partial_v\mathcal E^{(3)}(u,v,1)$ is CM in the two remaining coordinates. This is now proved by the uniform face argument and permutation symmetry.

In $z$ coordinates these say that the full-support third derivative and the boundary mixed second derivative are absolutely monotone. For any derivative with support two, integrate its third-coordinate derivative from that face. Its boundary value and its integral are both nonnegative. Then integrate the support-two derivatives from the established positive pure derivatives on the boundary line. This proves every nonzero derivative sign by the fundamental theorem of calculus.

The uniform face proof combines an all-index analytic bound, the first normal family, and a directed-integer certificate for precisely the remaining 7,185 index pairs. Thus the earlier normal-family gap is closed. A bulk theorem only on the smaller simplex would still not authorize this cube transport from the faces at coordinate one.

The exact identity $\mathcal E^{(3)}_{uvw}=\mathcal I_\eta-C_{\rm eff}$ now has both terms CM on the cube. The full cyclic coefficient inequality for $-C_{\rm eff}$ is proved by uniform moment bounds and an exhaustive finite remainder certificate. All premises above are therefore established, and the value bound applies to the actual amplitude. The all-loop goal is broader than this completed three-loop case.

# Effective-counterterm edge coefficient

Research date: 2026-11-15. The complete coefficient family $e_{00n}$ of $F=-C_{\rm eff}$ is strictly positive for every $n\ge0$. Consequently $F(1,1,w)$ is CM for $0<w<1$, including its value. This boundary result is one part of [the completed full cube theorem](effective-cm.md). The derivation awaits independent review.

## Exact one-index moment

Use the coefficient notation of [effective-series.md](effective-series.md). For $n\ge0$, put

\[
h=H_n,\quad p=H_n^{(2)},\quad r=H_n^{(3)},\quad
a=\frac1{n+1},\quad q=\zeta_2,\quad
\delta=q-p,\quad \tau_4=\zeta_4-H_n^{(4)}.
\]

The one-index Mellin moment has the exact positive formula

\[
\boxed{g^m_{n0}=\frac12[\delta(h^2+q)+\tau_4].}
\]

To see this directly, restrict $I_m=N/(1-u-v)$ to $v=1$. With $z=1-u$,

\[
I_m(1-z,1)=\frac{\frac74\zeta_4+\zeta_2H_{11}(z)-A_4(1-z)+H_{1111}(z)}{1-z}.
\]

The cumulative coefficients of $A_4$ and $H_{1111}$ are respectively the weak and strict depth-four harmonic sums with every index equal to one. Their difference is $-(h^2p+H_n^{(4)})/2$. The cumulative coefficient of $H_{11}$ is $(h^2-p)/2$. Substitution and $\zeta_2^2=5\zeta_4/2$ give the boxed identity, including $n=0$.

Write $w_n=g^W_{n0}$. The physical moments satisfy

\[
w_0=\frac74\zeta_4,\qquad
w_n-w_{n-1}=-\frac{H_n\delta_n}{n}\quad(n\ge1),
\]

and hence

\[
\boxed{w_n=\sum_{r>n}\frac{H_r\delta_r}{r}
\ \ge\ \frac{H_n}{n+1}+\delta_n.}
\]

For completeness, the finite square-moment formula in the coefficient note gives

\[
w_n=\frac74\zeta_4-qH_n^\star(1,1)
+H_n^\star(1,2,1)+H_n^\star(1,1,2)-H_n^\star(1,3),
\]

where $H_n^\star$ denotes a weakly nested harmonic sum. This follows by applying the finite binomial transform $\mathcal T_nf=\sum_{r=1}^n(-1)^{r-1}{n\choose r}f(r)$ to the supplied $T_{r+1,1}$ formula. The elementary identities

\[
\mathcal T_n[f(r)/r]=\sum_{k=1}^n\frac{\mathcal T_kf}{k},
\qquad
\mathcal T_n\!\left[\sum_{k=1}^rf(k)\right]
=\frac1n\mathcal T_n[rf(r)]
\]

give the displayed expression. Taking its difference and using $H_n^\star(2,1)+H_n^\star(1,2)=H_nH_n^{(2)}+H_n^{(3)}$ proves the recurrence.

The positive unit-square moment implies $w_n\to0$ by dominated convergence, which fixes the infinite tail. Finally $\delta_r\ge1/(r+1)$, and reordering positive sums gives

\[
\sum_{r>n}\frac{H_r}{r(r+1)}
=\frac{H_n}{n+1}+\sum_{k>n}\frac1{k^2}.
\]

This proves the lower bound without an asymptotic approximation.

## Cumulative pair and scalar identity

Set $A^W_{0n}=\sum_{j=0}^nw_j+(n+1)w_n$, and define $A^m$ similarly. Summation by parts gives

\[
A^W_{0n}=2(n+1)w_n
+\delta[(n+1)h-n]+\frac12h^2+\frac12p-h,
\]

\[
\begin{aligned}
A^m_{0n}={}&(n+1)[\delta(h^2+q)+\tau_4]
+\delta[-(n+\tfrac12)h+n]\\
&+\frac{h^3}{6}-\frac{h^2}{2}
+(\tfrac q2+1)h-\frac p2+\frac r3.
\end{aligned}
\]

These identities follow from

\[
\sum_{j=1}^nH_j=(n+1)H_n-n,
\qquad
\sum_{j=1}^nH_j^2=(n+1)H_n^2-(2n+1)H_n+2n,
\]

by reordering the positive $\delta$ and $\tau_4$ tails. For the scalar term, let $\xi_n=H_n^{(3)}-\sum_{j=1}^nH_{j-1}/j^2-H_n\delta_n$ as in [the elementary grouping](effective-elementary.md). The exact line coefficients of $\Phi_6$ yield

\[
\boxed{-D_{00n}=qh+2a(q+\delta)+2r-\xi_n.}
\]

Here $D_{00n}=-P_{00n}-\phi_{00n}$. Summing $\phi_{00j}=(2q-H_j^{(2)})/(j+1)$ and applying the elementary harmonic product identity proves the boxed expression.

## Uniform positive lower bound

Insert these exact formulas into $16e_{00n}=A_{00}+2A_{0n}-B_{00n}$, where $A=A^W+3A^m$ and $A_{00}=14\zeta_4$. Use only the established lower bound $w_n\ge ah+\delta$ on the physical moment. Exact simplification gives

\[
\begin{aligned}
16e_{00n}\ge{}&
\left(\frac{6\delta}{a}-6-3a\right)h^2
+\left(8-\frac{4\delta}{a}+4\delta-4a^2\right)h\\
&+(8+6q)\frac{\delta}{a}-6\delta
+\frac{6\tau_4}{a}+4r+14\zeta_4-14q-8-2\xi_n\\
&-5aq+a\delta-4a^3.
\end{aligned}
\]

For $n\ge1$ one has $0<a\le1/2$, $r\ge1$, $\tau_4>0$, and $0\le\xi_n\le a$. Convexity of $x^{-2}$ in the trapezoid bound, together with the integral test, gives

\[
a+\frac12a^2\le\delta_n\le a+a^2.
\]

The quadratic coefficient is nonnegative. The linear coefficient is at least $4-4a^2\ge3$. The remaining constant is bounded below by

\[
4+14\zeta_4-8q-(4+2q)a-5a^2-3a^3
\ge\frac38+14\zeta_4-9\zeta_2.
\]

The elementary bounds $\zeta_4>27/25$ and $\zeta_2<5/3$ therefore prove

\[
\boxed{16e_{00n}>3H_n+\frac{99}{200}>0\qquad(n\ge1).}
\]

The remaining coefficient is already explicit:

\[
e_{000}=\frac{21\zeta_4-10\zeta_2-6}{8}>\frac1{600}>0.
\]

Thus every coefficient of $F(1,1,1-z)$ is positive. Its convergent Taylor series proves all signed $w$-derivative inequalities for $0<w<1$. Permutation symmetry supplies the other two edge families. The proof has no numerical derivative cutoff; the exact algebra was compared with the retained coefficient engine at $n=0,\ldots,8$ only as a derivation check, not as the sign argument.

The cases with other positive but small indices are supplied by the companion bounds and exact finite certificates assembled in [effective-cm.md](effective-cm.md). The edge theorem itself has no derivative-order cutoff.

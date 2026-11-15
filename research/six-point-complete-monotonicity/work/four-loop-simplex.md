# Four-loop simplex repair

Research date: 2026-11-15. This note proves a conditional reduction for the actual four-loop amplitude. The finite wrong-sign pure-line coefficients can be absorbed by known positive mixed coefficients on the simplex. The [full mixed-face theorem](four-loop-face/face-uniform.md) has now been proved, so only the bulk hypothesis remains open. No four-loop CM theorem is asserted. The new argument awaits independent review.

## Conditional theorem

Use the prescribed noncosmic normalization, and put

\[
H(x,y,z)=\mathcal E^{(4)}(1-x,1-y,1-z),
\qquad T=\{0<x,y,z<1:x+y+z>2\}.
\]

The target simplex $S$ is carried to $T$. Suppose the following two statements hold:

* $-\mathcal E^{(4)}_{uvw}$ is CM on the unit cube.
* Every mixed derivative of $\mathcal E^{(4)}(u,v,1)$ has the CM sign on $0<u,v<1$, and likewise for its permutations. This premise is now established by the full mixed-face theorem.

Then $\mathcal E^{(4)}$ is CM on $S$, including its value, and

\[
\boxed{\mathcal E^{(4)}(u,v,w)>6\qquad((u,v,w)\in S).}
\]

These are mixed-sector premises only, and the first is the sole remaining unproved one. The stronger claim that every nonzero pure derivative has the correct sign on the cube is false and is not a premise.

## Exact finite defect

Write $c_n=[x^n]H(x,0,0)$ and $d_n=[x^ny]H(x,y,0)$. The [line proof](four-loop-line.md) establishes

\[
c_n<0\quad(2\le n\le8),\qquad
c_1>0,\qquad c_n>0\quad(n\ge9).
\]

The negative range is exhaustive: an analytic harmonic bound covers all $n\ge256$, and exact directed intervals cover $1\le n\le255$. The [first normal family](four-loop-face/first-normal.md) is independently proved positive. Its exact finite coefficients and the line data give

\[
\boxed{d_n+c_n>0\qquad(2\le n\le8).}
\]

The smallest of the seven certified lower enclosures exceeds $9.0114$. The [finite arithmetic certificate](four-loop-simplex/certificate.json) derives these allocations from the retained exact data; its [generator](four-loop-simplex/certificate.py) does not test or assume the two open mixed-sector hypotheses.

## Bounded-domain correction

Set $a_n=-c_n>0$ for $2\le n\le8$, and define the symmetric polynomial

\[
\boxed{B(x,y,z)=\sum_{\rm cyc}\sum_{n=2}^8
a_n x^n(y+z-1).}
\]

Every derivative of $B$ is nonnegative on $T$. Indeed $x^n$ is absolutely monotone for $x\ge0$, while $y+z-1>0$ on $T$ and has nonnegative first derivatives and zero higher derivatives. Products and positive sums preserve these signs. In physical variables this is the familiar bounded-domain CM factor $(1-u)^n(1-v-w)$.

Now put $Q=H-B$. The correction contains at most two variables in each monomial, so $Q_{xyz}=H_{xyz}$. It removes precisely the negative pure-line coefficients: the coefficient of $x^n$ in $B$ is $-a_n=c_n$. On a face, its only positive mixed coefficients are $a_n$ at $x^ny$ and $xy^n$, for $2\le n\le8$. The corresponding coefficients of $Q$ are $d_n-a_n=d_n+c_n>0$.

Under the mixed-face hypothesis, all other mixed face coefficients of $H$ are nonnegative, and are unchanged in $Q$. The exact face iterated integrals converge on the bidisk, so the adjusted face coefficients prove all mixed face signs of $Q$. The adjusted pure-line coefficients of positive degree are also nonnegative. Under the bulk hypothesis, $Q_{xyz}$ has every derivative nonnegative.

The same fundamental-theorem-of-calculus transport as in [the three-loop proof](three-loop-cm.md) therefore proves every nonzero derivative of $Q$ nonnegative on the cube. Adding the polynomial $B$, whose signs hold on $T$, proves every nonzero derivative of $H$ nonnegative on $T$. This argument does not attempt to repair the false cube-wide pure-derivative claim.

## Positive value

The exact constant is retained:

\[
c_0=-\frac{5477}{350}\zeta_2^4
-\frac32\zeta_2\zeta_3^2-\frac52\zeta_3\zeta_5
+\frac32\zeta(5,3).
\]

The nonzero derivative signs of $Q$ give a finite Taylor lower bound. Keep only the following positive coefficients:

\[
Q\ge c_0+c_1(x+y+z)
+d_1(xy+xz+yz)
+(d_2+c_2)\sum_{i\ne j}x_i^2x_j
+(d_3+c_3)\sum_{i\ne j}x_i^3x_j.
\]

All other coefficients through degree four, and the finite Taylor remainder, are nonnegative. On $T$ the elementary bounds are

\[
x+y+z>2,\qquad xy+xz+yz\ge1,
\]

\[
\sum_{i\ne j}x_i^2x_j\ge\frac74,
\qquad
\sum_{i\ne j}x_i^3x_j\ge1.
\]

To prove them, note that each polynomial increases in each nonnegative coordinate, so its minimum under $x+y+z\ge2$ occurs on $x+y+z=2$. Put $t_i=1-x_i$, with $t_i\ge0$, $\sum_i t_i=1$. The quadratic pair sum is $1+\sum_{i<j}t_it_j\ge1$. For the two higher sums,

\[
4\sum_{i\ne j}x_i^2x_j-7
=\sum_i t_i(2t_i-1)^2\ge0,
\]

\[
\sum_{i\ne j}x_i^3x_j
=1+\sum_i t_i^3(2-t_i)\ge1.
\]

Consequently

\[
H=Q+B\ge Q>
c_0+2c_1+d_1+\frac74(d_2+c_2)+(d_3+c_3)>6.
\]

For the last inequality, drop the positive $3\zeta(5,3)/2$ contribution and enclose the remaining ordinary zeta polynomial with rational bounds. The certificate gives a strict lower bound exceeding $6.45041848$. Thus neither an approximation to the multiple zeta value nor a change of normalization enters this value argument.

## General finite-defect principle

The mechanism is not specific to loop four. Suppose a function analytic in the cube Taylor variables has only finitely many negative Taylor coefficients. A finite polynomial may collect those coefficients together with selected positive coefficients. If the polynomial has nonnegative derivatives on the target subdomain and the remainder has nonnegative Taylor coefficients on the cube, then the full function is CM after the variable reversal on that subdomain.

Only finitely many polynomial derivative checks are needed. Let $D$ be the finite set of negative monomial exponents. For a multiindex outside the downward closure $\bigcup_{\beta\in D}\{\alpha:0\le\alpha\le\beta\}$, differentiation kills every negative monomial, leaving a polynomial with nonnegative coefficients. For the remaining finite set, positivity on the closed simplex can be certified directly or by nonnegative Bernstein coefficients in its barycentric coordinates. Such a certificate is sufficient; failure of a particular polynomial certificate does not imply failure of CM.

The four-loop repair above is especially simple: its negative nonconstant coefficients are pure powers, and a first-normal coefficient supplies the positive multiplier $y+z-1$. The full face proof has now removed the other boundary requirement. Complete monotonicity of the genuinely new four-loop bulk combination $-\mathcal E^{(4)}_{uvw}$ on the cube is the sole remaining sufficient premise for this route.

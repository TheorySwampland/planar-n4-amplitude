# Uniform transverse radial kernel

The exact radial parity kernels have a common positive polynomial for every pair of positive transverse indices. This gives an all-index integral structure without expanding the amplitude or enumerating a coefficient box. It does not establish Taylor-coefficient positivity in the remaining radial variable. The first negative radial kernel coefficient appears explicitly below.

## Exact curve

Use the [established radial pullback](../four-loop-bulk-line/kernel-proof.md)

$$
u=1-at,\qquad v=1-bt,\qquad w=1-t,
\qquad 0<t<1,
$$

$$
R^2=(1-a-b)^2-4ab(1-t),\qquad R\to1\quad(a,b\to0),
$$

with

$$
K_{y_u}=-\frac{a(1-a+b)}{(1-at)R},\qquad
K_{y_v}=-\frac{b(1+a-b)}{(1-bt)R},\qquad
K_{y_w}=\frac{1-a-b}{(1-t)R}.
$$

The ordinary kernels are $K_u=-a/(1-at)$, $K_v=-b/(1-bt)$, $K_w=-1/(1-t)$ and $K_{1-u}=K_{1-v}=K_{1-w}=1/t$. These are radial differentials of the given hexagon letters, with the removable factors canceled before taking a transverse boundary limit.

Set $z=1-t$. For nonnegative integers $p,q$, define

$$
B_{pq}(z)=\sum_{r=0}^{\min(p,q)}
\binom pr\binom qr z^r.
\tag{1}
$$

Every coefficient of this finite polynomial is nonnegative.

## Inverse-root coefficient

The binomial expansion gives

$$
\begin{aligned}
\frac1R
&=\sum_{r\ge0}\binom{2r}{r}
\frac{(abz)^r}{(1-a-b)^{2r+1}},\\
C_{ij}(z):=[a^ib^j]\frac1R
&=\sum_{r=0}^{\min(i,j)}
\frac{(i+j)!}{r!^2(i-r)!(j-r)!}z^r\\
&=\binom{i+j}{i}B_{ij}(z).
\end{aligned}
\tag{2}
$$

This is a formal power-series identity in $a,b$, and an analytic identity in a neighborhood of their origin. It has the positive Laplace–Bessel representation

$$
\frac1R=\int_0^\infty e^{-(1-a-b)s}
I_0(2s\sqrt{abz})\,ds
\tag{3}
$$

whenever $a,b,z\ge0$ and $1-a-b>2\sqrt{abz}$. Expanding $I_0$ and the two exponentials gives (2) directly, since the remaining integral is $(i+j)!$. This representation is an auxiliary local generating identity, not a new integral representation of the amplitude.

## Common polynomial for all three parity kernels

For $i,j\ge1$, put $n=i+j$ and $B(z)=B_{i-1,j-1}(z)$. Then

$$
\boxed{
\begin{aligned}
[a^ib^j](-K_{y_u})
&=\frac{2i}{n}\binom ni B(1-t),\\
[a^ib^j](-K_{y_v})
&=\frac{2j}{n}\binom ni B(1-t),\\
[a^ib^j]K_{y_w}
&=\frac{2ij}{n}\binom ni
\int_0^1B(q(1-t))\,dq.
\end{aligned}}
\tag{4}
$$

Thus the first two kernels have exactly proportional mixed transverse coefficients, while the third is a positive averaging operator applied to the same polynomial. In particular all three displayed functions are strictly positive on $0\le t\le1$.

For the third formula, multiplication of (2) by $1-a-b$ gives, at total degree $n>0$, the factor $2r/n$ on its $z^r$ coefficient. Division by $z$ consequently yields

$$
[a^ib^j]K_{y_w}=\frac2n C'_{ij}(z)
=\frac{2ij}{n}\binom ni
\sum_{r\ge0}\frac{\binom{i-1}{r}\binom{j-1}{r}}{r+1}z^r,
$$

which is the integral in (4).

For the first formula, let $P=(1-a+b)/R$. At positive total degree, direct coefficient subtraction in (2) gives

$$
[a^pb^j]P=\frac{2j}{p+j}C_{pj}(z),\qquad [a^0b^0]P=1.
$$

Expansion of $a/(1-at)$ therefore gives

$$
[a^ib^j](-K_{y_u})
=\sum_{p=0}^{i-1}(1-z)^{i-1-p}
\frac{2j}{p+j}C_{pj}(z)\qquad(j\ge1).
\tag{5}
$$

The candidate on the first line of (4) satisfies the same recurrence in $i$, namely $F_{ij}-(1-z)F_{i-1,j}=2jC_{i-1,j}/(i+j-1)$, and has $F_{1j}=2$. The recurrence follows coefficientwise from the elementary binomial identity; in factorial form its numerator is $(j+r)(j-r)+r^2=j^2$. This proves (4) without any finite-index testing. Exchange of $a,b$ proves the second line.

The remaining transverse sectors are

$$
[a^ib^0](-K_{y_u})=t^{i-1}\quad(i\ge1),\qquad
[a^0b^j](-K_{y_v})=t^{j-1}\quad(j\ge1),
$$

$$
[a^0b^0]K_{y_w}=\frac1{1-t},
$$

and all other one-axis coefficients of these parity kernels vanish. Hence the fixed signs $(-,-,+)$ give pointwise-positive transverse coefficient kernels in every sector.

## Averaging bound

The common polynomial also provides useful pointwise comparisons. Its positive coefficients show that

$$
\frac{\int_0^1B(qz)\,dq}{B(z)}
$$

decreases as $z$ increases: it is the expectation of the decreasing sequence $1/(r+1)$ under probabilities proportional to $\binom{i-1}{r}\binom{j-1}{r}z^r$. The derivative has the sign of the covariance of an increasing and a decreasing sequence, hence is nonpositive.

Vandermonde's identity gives

$$
B(1)=\binom{n-2}{i-1},\qquad
\int_0^1B(q)\,dq=\frac{n-1}{ij}\binom{n-2}{i-1}.
$$

Consequently, writing $A_{ij}=[a^ib^j](-K_{y_u})$ and $C_{ij}^{w}=[a^ib^j]K_{y_w}$,

$$
\frac{n-1}{i}A_{ij}(t)
\le C_{ij}^{w}(t)\le jA_{ij}(t)
\qquad(0\le t\le1),
\tag{6}
$$

with the analogous exchanged bound for $-K_{y_v}$. These are inequalities of functions on the integration interval, not inequalities of Taylor coefficients in $t$.

## Taylor obstruction and usable scope

At the first transverse pair with polynomial degree one, equation (4) gives exactly

$$
[a^2b^2](-K_{y_u})=[a^2b^2](-K_{y_v})=12-6t,
$$

$$
\boxed{[a^2b^2]K_{y_w}=18-6t.}
\tag{7}
$$

Thus pointwise positivity of the radial kernels does not make their $t$-Taylor coefficients nonnegative. Expanding each kernel into ordinary Taylor monomials before grouping loses the positive averaging structure and creates negative terms already at $(i,j)=(2,2)$. This is a kernel-level obstruction to a naive positive recursion; it is not an amplitude coefficient counterexample.

The useful next operation is to combine the physical source-matrix contributions attached to the three kernels at fixed $(i,j)$ while retaining (4), or to preserve their Volterra integral action on the lower-weight source functions. Any sign theorem still requires a cone of source combinations stable under those operations. The supplied coproduct matrices have mixed signs, and no such invariant cone is established here. The argument proves neither positivity of the amplitude's transverse families nor positivity of all coefficients $c_{ijk}$ with three positive indices.

Indeed, if $\mathcal E^{(4)}(1-x,1-y,1-z)=\sum c_{ijk}x^iy^jz^k$, the physical radial family satisfies

$$
[a^ib^j]\mathcal E^{(4)}(1-at,1-bt,1-t)
=t^{i+j}\sum_{k\ge0}c_{ijk}t^k.
$$

A proof of the bulk target must control the Taylor coefficients after this exact $t^{i+j}$ factor, including the cancellations that enforce the initial vanishing. Positivity of the left side as a function of $t$ alone is weaker.

No amplitude coefficient scan, higher-index normal-family enumeration, or new differential fit was used. The formulas hold for all transverse indices by the displayed generating-function identities.

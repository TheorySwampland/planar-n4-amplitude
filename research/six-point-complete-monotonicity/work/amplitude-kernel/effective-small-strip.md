# One small positive index

Date: 2026-11-15. This note supplies the one-small-positive-index family in the [completed effective-counterterm CM theorem](effective-cm.md). It extends the uniform coefficient domination argument in [effective-domination.md](effective-domination.md) to every triple having one index in \(\{1,2,3,4\}\) and the other two at least five, using the full physical-plus-Mellin lower gap and [the scalar coefficient bound](effective-hexagon-bound.md). Zero indices and triples with two indices below five are covered by the other cases in the theorem's exhaustive partition.

## Notation and input

Fix \(i\in\{1,2,3,4\}\), and let \(j,k\ge5\). Write

\[
x=H_i,\quad y=H_j,\quad z=H_k,\qquad
a=\frac1{i+1},\quad b=\frac1{j+1},\quad c=\frac1{k+1},
\]

\[
p=H_i^{(2)},\quad d=\zeta_2-p,\quad
\ell=H_{i-1},\quad
\tau=H_i^{(3)}-\sum_{n=1}^i\frac{H_{n-1}}{n^2},
\quad \xi_i=\tau-xd.
\]

For the other indices use \(\delta_j=\zeta_2-H_j^{(2)}\), \(\delta_k=\zeta_2-H_k^{(2)}\). The notation \(\sum_{\rm cyc}\) in the input gap cycles the triples \((x,y,z)\), \((a,b,c)\), and \((d,\delta_j,\delta_k)\) together.

The established lower bound before subtracting the scalar term is

\[
\begin{aligned}
\mathcal G={}&3xyz+3\zeta_2(x+y+z)+\xi_i+\xi_j+\xi_k\\
&-3\zeta_2\sum_{\rm pair}
\left[\frac{a(1-b)}{1-a}+\frac{b(1-a)}{1-b}\right]\\
&+\sum_{\rm cyc}a(-2xy-2xz+4yz)
+\sum_{\rm cyc}a^2(-4x+2y+2z)\\
&+\sum_{\rm pair}ab(x+y)
+2\sum_{\rm pair}ab(a+b)-2(a^3+b^3+c^3)\\
&+\sum_{\rm cyc}d(-2b-2c+4x-2y-2z-3).
\end{aligned}
\]

The pair sum ranges over the three pairs. With the normalization of the coefficient note, \(16e_{ijk}\ge\mathcal G-D_{ijk}\).

## Uniform tail estimates

Set

\[
h=H_5=\frac{137}{60},\quad
\eta=\frac h6=\frac{137}{360},\quad
\theta=\frac h{36}=\frac{137}{2160},\quad
E=\frac7{36}.
\]

For every \(j,k\ge5\),

\[
b,c\le\frac16,\quad
by,cz\le\eta,\quad b^2y,c^2z\le\theta,
\quad\delta_j,\delta_k\le E.
\]

Indeed \(H_n/(n+1)\) decreases for \(n\ge1\), because its successive difference is \((1-H_n)/[(n+1)(n+2)]\). Dividing again by \(n+1\) gives the squared-denominator estimate. The quadratic harmonic tail obeys \(\delta_n\le a_n+a_n^2\), as proved in [effective-elementary.md](effective-elementary.md).

For a fixed \(a=1/(i+1)\), the function

\[
T(a,b)=\frac{a(1-b)}{1-a}+\frac{b(1-a)}{1-b}
\]

is convex in \(b\). Its maximum over \(0\le b\le1/6\) is therefore

\[
\mu_i=\max\left\{\frac1i,\ \frac5{6i}+\frac{i}{5(i+1)}\right\}.
\]

For two parameters in this interval, separate convexity shows \(T(b,c)\le1/3\) by checking the four corners. Consequently the whole pair sum is at most \(\lambda_i=2\mu_i+1/3\).

The scalar bound retains the exact small-index harmonic number \(\ell=H_{i-1}\). Bounding only the other two shifted harmonics by \(y,z\) gives

\[
D_{ijk}\le(\ell+1)yz+(\zeta_2+\ell)(y+z)+2\zeta_2+\zeta_2\ell.
\]

## Bilinear lower bound

Apply the estimates above to \(\mathcal G-D\). Retain \(d\) and \(\xi_i\) exactly, drop the nonnegative \(\xi_j,\xi_k\) and the explicitly positive pair products, and use

\[
\begin{aligned}
\sum_{\rm cyc}a(-2xy-2xz+4yz)
&\ge4ayz-2ax(y+z)-2\eta(y+z)-4x\eta,\\
\sum_{\rm cyc}a^2(-4x+2y+2z)
&\ge2a^2(y+z)-4a^2x-8\theta.
\end{aligned}
\]

For the two unfixed quadratic tails, dropping their positive terms \(4y\delta_j\) and \(4z\delta_k\) gives the valid lower bound

\[
-2E(y+z)-2E(2a+1/3+2x+3).
\]

For the fixed tail use \(d[4x-2(y+z)-11/3]\), and use \(-2(a^3+b^3+c^3)\ge-2a^3-1/54\). After collecting terms,

\[
\boxed{16e_{ijk}\ge Q_i(y,z)=C_i yz+B_i(y+z)+K_{i,0}+K_{i,2}\zeta_2.}
\]

The coefficients are

\[
C_i=3x+4a-\ell-1,
\qquad
B_i=2p-2ax-\ell+2a^2-2\eta-2E,
\]

\[
K_{i,2}=6x-3\lambda_i-\ell-\frac{17}{3},
\]

\[
\begin{aligned}
K_{i,0}={}&\tau+xp-4x\eta-4a^2x-8\theta-2a^3-\frac1{54}\\
&-p(4x-11/3)-2E(2a+1/3+2x+3).
\end{aligned}
\]

All parameters in these expressions are rational except the single displayed \(\zeta_2\).

## Exact four-case certificate

| \(i\) | \(C_i\) | \(B_i\) | \(K_{i,0}\) | \(K_{i,2}\) |
| --- | --- | --- | --- | --- |
| 1 | \(4\) | \(7/20\) | \(-737/180\) | \(-20/3\) |
| 2 | \(23/6\) | \(-77/180\) | \(-1159/180\) | \(-59/30\) |
| 3 | \(4\) | \(-259/360\) | \(-4067/480\) | \(4/15\) |
| 4 | \(253/60\) | \(-1601/1800\) | \(-365401/36000\) | \(179/100\) |

In all cases \(C_i>0\), and

\[
C_i h+B_i
\in\left\{\frac{569}{60},\frac{333}{40},\frac{3029}{360},\frac{31459}{3600}\right\}>0.
\]

Thus \(Q_i\) increases separately with \(y,z\ge h\), and its minimum occurs at \(y=z=h\). The elementary bound \(1<\zeta_2<2\) gives

\[
Q_i(h,h)>
\begin{cases}
201/40,&i=1,\\
165451/21600,&i=2,\\
40447/4320,&i=3,\\
688481/72000,&i=4.
\end{cases}
\]

Every margin is strictly positive. This proves the entire four infinite strips, with no cutoff in either of the other indices. Permutation symmetry gives the corresponding statements for each choice of the small coordinate. These bounds supply one complete case of the exhaustive proof in [effective-cm.md](effective-cm.md).

The short [exact arithmetic script](effective_small_strip.py) derives these constants using rational arithmetic only:

```sh
uv run research/six-point-complete-monotonicity/work/amplitude-kernel/effective_small_strip.py
```

It evaluates four symbolic bound cases, not a finite box of amplitude coefficients.

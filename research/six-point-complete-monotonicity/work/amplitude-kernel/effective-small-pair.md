# A fixed positive pair

Date: 2026-11-15. This note supplies the fixed-positive-pair family in the [completed effective-counterterm CM theorem](effective-cm.md), proving its coefficient inequality for every \(1\le i\le j\le4\), \(k\ge5\). It uses the exact physical-plus-Mellin lower gap from [effective-domination.md](effective-domination.md), displayed also in [the one-small-index proof](effective-small-strip.md), and the uniform [scalar bound](effective-hexagon-bound.md). The proof gives ten rational affine bounds covering infinite families; it is not a scan of amplitude coefficients.

## Fixed data

Write

\[
x=H_i,\quad y=H_j,\quad z=H_k,\qquad
a=\frac1{i+1},\quad b=\frac1{j+1},\quad c=\frac1{k+1},
\]

\[
p=H_i^{(2)},\quad q=H_j^{(2)},\quad
\ell=H_{i-1},\quad m=H_{j-1},
\qquad
\tau_n=H_n^{(3)}-\sum_{r=1}^n\frac{H_{r-1}}{r^2}.
\]

The indices \(i,j\) are fixed, while \(z\ge h=H_5=137/60\) remains unbounded. Set

\[
\eta=h/6,\qquad \theta=h/36,\qquad E=7/36.
\]

The monotonicity and tail estimates from the one-small-index proof give

\[
c\le1/6,\qquad cz\le\eta,\qquad c^2z\le\theta,
\qquad \delta_k=\zeta_2-H_k^{(2)}\le E.
\]

Define

\[
T(a,b)=\frac{a(1-b)}{1-a}+\frac{b(1-a)}{1-b},
\qquad
\mu_n=\max\left\{\frac1n,\frac5{6n}+\frac{n}{5(n+1)}\right\},
\]

\[
\nu_{ij}=T(a,b)+\mu_i+\mu_j.
\]

Convexity in the varying parameter implies that \(\nu_{ij}\) bounds the entire pair sum multiplying \(-3\zeta_2\) in the lower gap.

## Affine lower bound

The scalar estimate retains both fixed shifted harmonic numbers:

\[
D_{ijk}\le(\ell m+\ell+m+\zeta_2)z
+\ell m+\zeta_2(\ell+m+2).
\]

In the established lower gap, retain the exact \(\delta_i,\delta_j,\xi_i,\xi_j\), and drop only the nonnegative \(\xi_k\). For the terms involving \(c\), use

\[
c(-2xz-2yz+4xy)\ge-2\eta(x+y),
\]

\[
c^2(-4z+2x+2y)\ge-4\theta,
\qquad -2c^3\ge-1/108.
\]

Keep the fixed positive pair contributions \(ab(x+y)\) and \(2ab(a+b)\); the other positive pair contributions may be dropped. The fixed tails use \(-2c\ge-1/3\). For the remaining tail, the lower bound

\[
\delta_k[4z-2(a+b)-2(x+y)-3]\ge\kappa_{ij},
\]

\[
\kappa_{ij}=E\min\{0,\ 4h-2(a+b)-2(x+y)-3\}
\]

is valid irrespective of the sign of its coefficient. If the coefficient is positive, use zero; otherwise use \(\delta_k\le E\). The coefficient increases with \(z\), so replacing \(z\) by \(h\) is conservative.

Collecting these bounds gives

\[
\boxed{
16e_{ijk}\ge Q_{ij}(z)
=(S_{ij}-2\zeta_2)z+K_{ij,0}+K_{ij,2}\zeta_2.
}
\]

All three quantities \(S,K_0,K_2\) below are rational:

\[
\begin{aligned}
S_{ij}={}&3xy+2(p+q)+4ay+4bx-2ax-2by\\
&+2(a^2+b^2)-\ell m-\ell-m,
\end{aligned}
\]

\[
K_{ij,2}=4(x+y)-3\nu_{ij}-\ell-m-\frac{26}{3}-2(a+b),
\]

\[
\begin{aligned}
K_{ij,0}={}&\tau_i+xp+\tau_j+yq-\ell m-2(a+b)xy-2\eta(x+y)\\
&+a^2(-4x+2y)+b^2(-4y+2x)-4\theta\\
&+ab(x+y)+2ab(a+b)-2(a^3+b^3)-\frac1{108}\\
&-p(4x-2y-10/3-2b)-q(4y-2x-10/3-2a)
+\kappa_{ij}.
\end{aligned}
\]

## Rational certificate

The elementary integral comparison gives

\[
\zeta_2<H_5^{(2)}+\frac15=\frac{5989}{3600}<\frac53.
\]

For all ten pairs, the coefficient \(K_{ij,2}-2h\) is negative and \(S_{ij}-10/3>0\). Thus \(Q_{ij}\) increases for \(z\ge h\), and replacing \(\zeta_2\) by \(5/3\) gives a strict rational lower bound at its minimum.

| \((i,j)\) | Slope lower bound \(S_{ij}-10/3\) | Strict lower bound for \(Q_{ij}(h)\) |
| --- | --- | --- |
| \((1,1)\) | \(20/3\) | \(43/270\) |
| \((1,2)\) | \(139/18\) | \(123/20\) |
| \((1,3)\) | \(631/72\) | \(3451/360\) |
| \((1,4)\) | \(17359/1800\) | \(43583/3600\) |
| \((2,2)\) | \(283/36\) | \(21607/2160\) |
| \((2,3)\) | \(613/72\) | \(1129/90\) |
| \((2,4)\) | \(2063/225\) | \(104629/7200\) |
| \((3,3)\) | \(325/36\) | \(3193/216\) |
| \((3,4)\) | \(17309/1800\) | \(359131/21600\) |
| \((4,4)\) | \(12217/1200\) | \(3979787/216000\) |

All margins are positive; the smallest is \(43/270\). Hence every fixed positive pair in the stated range works for every \(k\ge5\), without any additional tail threshold.

[effective_small_pair.py](effective_small_pair.py) derives the ten affine bounds using rational arithmetic:

```sh
uv run research/six-point-complete-monotonicity/work/amplitude-kernel/effective_small_pair.py
```

Together with the all-large and one-small-index arguments, this covers every positive-index triple outside \(1\le i,j,k\le4\). The [completed theorem](effective-cm.md) supplies exact certificates for that finite box and separate uniform proofs for the zero-index families. Thus this note's ten infinite families form part of the completed all-index inequality.

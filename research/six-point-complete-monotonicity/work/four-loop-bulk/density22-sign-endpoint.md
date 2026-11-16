# Positive endpoint of the second diagonal density

The exact saved density $W_{22}(r)=\mathcal W_{22}(r)$ has positive leading terms at both endpoints. The uniform bounds below prove

\[
\boxed{W_{22}(r)>0\quad\text{for}\quad
0<r\le\frac1{4096}\quad\text{or}\quad
1-\frac1{262144}\le r<1.}
\]

Thus this pair supplies no endpoint counterexample to the nonnegative-density condition. This artifact covers the endpoint intervals; a compact-interval certificate is a separate calculation.

The only new density input is [density/w22.json](density/w22.json). [density22-sign-endpoint.py](density22-sign-endpoint.py) reuses the exact shuffle and rational-bound engine from the [first-density endpoint proof](density-sign-endpoint.md). It neither reconstructs the density transform nor samples density values. Exact polynomials, bounds, hashes, and certificates are retained in [density22-sign-endpoint.json](density22-sign-endpoint.json).

## Endpoint polynomial

Put $A=-\log r$ and $B=-\log(1-r)$. The complete leading-power polynomials satisfy

\[
\begin{aligned}
2560P_{22,0}(A)={}&13A^5+55A^4+(360\zeta_2-240)A^3\\
&+(900\zeta_2-640\zeta_3-480)A^2\\
&+(3220\zeta_2^2-1620\zeta_2-1240\zeta_3-280)A\\
&+2432\zeta_2^2-2000\zeta_2\zeta_3-660\zeta_2
+220\zeta_3-3760\zeta_5-1050,
\end{aligned}
\]

\[
\begin{aligned}
17920P_{22,1}(B)={}&(2100\zeta_2-3325)B^4\\
&+(-15260\zeta_2+10080\zeta_3+13440)B^3\\
&+(32760\zeta_2^2-2940\zeta_2-51240\zeta_3-18200)B^2\\
&+(-121128\zeta_2^2+13440\zeta_2\zeta_3+23940\zeta_2
+73920\zeta_3+164640\zeta_5+18340)B\\
&+136992\zeta_2^3-3164\zeta_2^2-35280\zeta_2\zeta_3
+3920\zeta_2-6720\zeta_3^2-63840\zeta_3-372960\zeta_5-22050.
\end{aligned}
\]

In particular,

\[
W_{22}(r)\sim\frac{13}{2560}(-\log r)^5\quad(r\to0),
\]

\[
W_{22}(r)\sim\frac{5(12\zeta_2-19)}{512}
(-\log(1-r))^4\quad(r\to1).
\]

The threshold coefficient is positive, for example using $\zeta_2>41/25>19/12$.

Compared with $W_{11}$, the exact ratios of leading coefficients are

\[
\frac14\quad(r\to0),\qquad
\frac{12\zeta_2-19}{8(\zeta_2-1)}\quad(r\to1).
\]

The second ratio is much smaller than one. This explains why the same absolute-remainder method needs a smaller threshold interval for $W_{22}$; no pointwise comparison of the two complete densities is inferred.

## Uniform remainder

The same positive-HPL and convergent-endpoint inequalities used for $W_{11}$ give

\[
|W_{22}(r)-P_{22,0}(A)|\le rR_{22,0}(A),\qquad0<r\le\frac12,
\]

\[
|W_{22}(r)-P_{22,1}(B)|\le(1-r)R_{22,1}(B),\qquad\frac12\le r<1,
\]

where

\[
\begin{aligned}
R_{22,0}(A)={}&\frac{43A^6}{960}+\frac{2837A^5}{3840}
+\frac{8857A^4}{768}+\frac{53155A^3}{384}\\
&+\frac{146449A^2}{128}+\frac{2136261A}{320}
+\frac{82696953}{4480},
\end{aligned}
\]

\[
\begin{aligned}
R_{22,1}(B)={}&\frac{1541B^5}{32}+\frac{20985B^4}{64}
+\frac{155561B^3}{64}+\frac{525125B^2}{32}\\
&+\frac{34616967B}{320}+\frac{2577943099}{8960}.
\end{aligned}
\]

These bounds follow by finite exact coefficient collection. They retain all period corrections of the supplied density. For sign certificates, the period intervals are the same rigorously bounded rational intervals

\[
\frac{41}{25}<\zeta_2<\frac{33}{20},\quad
\frac65<\zeta_3<\frac{121}{100},\quad
\frac{103}{100}<\zeta_5<\frac{26}{25}.
\]

## Origin and logarithmic-power absorption

As for $W_{11}$, remove trailing zeros, so every nonempty remaining HPL is nonnegative and obeys $H_v(r)\le r/(1-r)$ for $r\le1/2$. Group the polynomial in $r$ multiplying each $A^jH_v(r)$, discard certified positive groups, and bound negative groups at $\delta=1/4096$.

There is one additional step: the negative scalar degree-six terms cannot all be discarded as positive groups. Replacing $r$ by a fixed endpoint directly would leave a spurious negative multiple of $A^6$, which would dominate the true positive $A^5$ asymptotic. Instead retain the exponential suppression. Since

\[
8<\log4096<9,
\]

the function $Ae^{-pA}$ is decreasing for $A\ge\log4096$ and every integer $p\ge1$. Therefore

\[
\boxed{r^pA^6\le9\delta^pA^5,
\qquad0<r\le\delta,\quad p\ge1.}
\]

The logarithmic bounds follow from $2/3<\log2<3/4$, obtained from the midpoint and trapezoid bounds for the strictly convex function $1/x$ on $[1,2]$.

The resulting rational lower polynomial $Q_{22,0}$ has degree five and obeys $W_{22}(r)\ge Q_{22,0}(A)$. Its five nonconstant coefficients are strictly positive, and

\[
Q_{22,0}(8)=
\frac{1969728620234481642782327}{5763200148150681600000}>0.
\]

The complete lower polynomial and its expansion about eight, with all six coefficients positive, are recorded in the JSON. Thus $Q_{22,0}(A)>0$ for every $A\ge8$, proving the stated origin interval. The negative degree-six sector contributes only

\[
-\frac{1962934371}{360287970189639680}A^5
\]

to this lower bound after absorption. This is a reusable extension of the first-density endpoint argument: power-suppressed higher logarithms can be bounded at the degree of the unsuppressed positive term, instead of being allowed to create an artificial dominant negative polynomial.

## Threshold certificate

The coefficientwise rational period bounds give

\[
P_{22,1}(B)\ge\underline P_{22,1}(B)
=\frac{17B^4}{2560}+\frac{51B^3}{2560}
+\frac{54641B^2}{320000}+\frac{89741B}{128000}
+\frac{2164298653}{1120000000}.
\]

All coefficients are positive. The Taylor sum for $e^{12}$ through degree 48 exceeds 160000, and the endpoint comparison is exactly

\[
\underline P_{22,1}(12)-\frac{R_{22,1}(12)}{160000}
=\frac{1388449192621}{35840000000}>0.
\]

For $B\ge12$, positivity of the coefficients and $\deg R_{22,1}=5$ imply

\[
\frac{d}{dB}\log\frac{e^{-B}R_{22,1}(B)}{\underline P_{22,1}(B)}
\le-1+\frac5B-\frac{\underline P_{22,1}'(B)}{\underline P_{22,1}(B)}<0.
\]

Thus $W_{22}(r)>0$ for $1-r\le e^{-12}$. The rational cutoff follows from $\log262144=18\log2>12$.

## Reflection and reproduction

[density22-sign-reflected.json](density22-sign-reflected.json) contains 604 exact terms for $W_{22}(1-q)$, each in the format `q^power H_word(q)` with a polynomial coefficient in $\zeta_2,\zeta_3,\zeta_5$. It is obtained by the finite reflection identity proved in [density-sign-endpoint.md](density-sign-endpoint.md), using the existing tangential endpoint table. The density input and endpoint-table hashes are retained in that file.

```sh
uv run --with sympy python research/six-point-complete-monotonicity/work/four-loop-bulk/density22-sign-endpoint.py
```

Only the pair $(2,2)$ is processed. The reusable ingredients are the shared positive-HPL bounds, polynomial grouping, and the new exponential absorption of a higher logarithmic power. No additional pair or interior density scan is part of this calculation.

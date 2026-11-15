# First Mellin pair strip

Date: 2026-11-15. This calculation uses the definitions in [the coefficient reduction](../effective-series.md). It proves the proposed univariate allocation on the entire first strip:

\[
3A^m_{i,1}>\frac{v_i+v_1}{2}\qquad(i\ge0).
\]

Symmetry gives the same result for \(A^m_{1,j}\). It does not prove the full cyclic effective-counterterm inequality.

## Exact moment

Set

\[
N=i+1,\quad h=H_i,\quad \delta_i=\zeta_2-H_i^{(2)},
\quad \rho_i=\zeta_4-H_i^{(4)},
\quad Q_i=(h-1)^2+\zeta_2+1.
\]

The exact first-strip coefficient is

\[
\boxed{g^m_{i1}=\frac12\left[(N\delta_i-1)Q_i+N\rho_i-\delta_i\right].}
\]

For a direct derivation, put \(a_i=g^m_{i0}\), \(b_i=g^m_{i1}\). The established axis formula and interior recurrence give

\[
a_i=\frac12\delta_i(h^2+\zeta_2)+\frac12\rho_i,
\qquad
b_i-b_{i-1}=a_i-\frac{f_{i-1,0}}i,
\qquad b_0=a_1=a_0-1.
\]

The harmonic shuffle identity is

\[
\sum_{r=1}^i\frac{f_{r-1,0}}r
=\zeta_2h+\frac{h^3-3hH_i^{(2)}+2H_i^{(3)}}6.
\]

Summing the axis formula yields

\[
\begin{aligned}
\sum_{m=0}^ia_m={}&
\delta_i\left[\frac N2(h^2+\zeta_2)
-\left(N-\frac12\right)h+N-1\right]+\frac N2\rho_i\\
&+\frac{h^3}6-\frac{h^2}2+h-\frac{H_i^{(2)}}2
+\frac{H_i^{(3)}}3+\frac{\zeta_2h}2.
\end{aligned}
\]

Substituting these two sums in
\(b_i=\sum_{m=0}^ia_m-1-\sum_{r=1}^if_{r-1,0}/r\)
gives the boxed expression. Thus the result involves only ordinary harmonic sums and zeta values, with no limiting numerical evaluation.

## Uniform lower bound

Convexity of \(x^{-2}\) gives the strict trapezoid bound

\[
\delta_i>\frac1N+\frac1{2N^2},
\qquad \rho_i>\frac1{3N^3}.
\]

Because \(NQ_i-1>0\), the exact formulas imply

\[
a_i>\frac{h^2+\zeta_2}{2N}+\frac1{6N^3},
\qquad
b_i>\frac{(h-1)^2+\zeta_2-1}{4N}-\frac1{12N^2}.
\]

These estimates may be summed even when their individual right-hand sides are negative. They produce a useful allocation bound because

\[
A^m_{i1}=N(a_i+b_i)+2\sum_{m=0}^ib_m.
\]

For the remaining harmonic sums, now let

\[
H=H_N,\quad \delta_N=\zeta_2-H_N^{(2)},
\quad \tau_N=\zeta_3-H_N^{(3)},
\quad
\chi_N=\sum_{r>N}\frac{\zeta_2-H_{r-1}^{(2)}}r>0.
\]

The exact identities needed are

\[
\sum_{m=0}^{N-1}\frac{H_m}{m+1}
=\frac12(H^2-H_N^{(2)}),
\]

\[
\sum_{m=0}^{N-1}\frac{H_m^2}{m+1}
=\frac{H^3}3+H\delta_N-\frac43\zeta_3
-\frac23\tau_N+\chi_N,
\]

\[
v_i=H^3+3\zeta_2H-H\delta_N-2\tau_N+\chi_N,
\qquad v_1=8+\frac32\zeta_2.
\]

For the second sum, use the depth-three shuffle and
\(\sum_{r\ge1}(\zeta_2-H_{r-1}^{(2)})/r=2\zeta_3\).
After substitution, the \(\tau_N\) terms cancel exactly:

\[
\begin{aligned}
A^m_{i1}-\frac{v_i+v_1}{6}>{}&
\frac{H^2}4-\frac H2-\frac{3H}{2N}
+\frac{\zeta_2}2+\frac{H_N^{(2)}}3
-\frac43-\frac23\zeta_3\\
&+\frac23H\delta_N+\frac{\chi_N}3
+\frac{11}{12N^2}+\frac5{12N}.
\end{aligned}
\]

This retains the positive harmonic-tail correction. For \(N\ge16\), use

\[
H\ge\frac{10}3,\quad H_N^{(2)}>\frac32,
\quad \zeta_2>\frac85,\quad \zeta_3<\frac54,
\quad \delta_N>\frac1{N+1}.
\]

The first two inequalities follow from exact finite harmonic sums at \(N=16\), the third from the finite sum through 32, and the fourth from
\(1+2^{-3}+\int_2^\infty x^{-3}\,dx=5/4\).
The coefficient
\(-3/(2N)+2/[3(N+1)]\) increases with \(N\), and the resulting quadratic increases with \(H\ge10/3\). Dropping the remaining positive terms therefore gives

\[
\begin{aligned}
A^m_{i1}-\frac{v_i+v_1}{6}
&>\frac{10}3\left(\frac56-\frac12-\frac3{32}+\frac2{51}\right)
+\frac45+\frac12-\frac43-\frac56\\
&=\boxed{\frac{767}{12240}>0}
\qquad(i\ge15).
\end{aligned}
\]

The shift in \(\delta_N>1/(N+1)\) matters: replacing it by \(1/N\) would be incorrect.

## Finite exception certificate

Only \(0\le i\le14\) remain. Each gap
\(3A^m_{i1}-(v_i+v_1)/2\) is an exact rational combination of \(\zeta_4,\zeta_2,1\). The script [first-strip.py](first-strip.py) computes those fifteen expressions with `Fraction` arithmetic and encloses the zeta values by the integral-test intervals

\[
H_M^{(p)}+\frac1{(p-1)(M+1)^{p-1}}
<\zeta_p<
H_M^{(p)}+\frac1{(p-1)M^{p-1}},\qquad M=256.
\]

All fifteen exact lower bounds are positive; the smallest exceeds \(1.9796509513\). The exact expressions and rational lower bounds are preserved in [first-strip.json](first-strip.json).

Run from the repository root with

```sh
uv run research/six-point-complete-monotonicity/work/amplitude-kernel/effective-pair/first-strip.py
```

These finite checks close a proved finite exception set. No positivity assertion is extrapolated from numerical sampling.

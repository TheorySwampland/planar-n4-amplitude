# Fixed-index scalar-hexagon generating function

This note supplies a finite exact formula for every sequence φ_(i,j,n) with i,j fixed, particularly 0≤i,j≤4. No coefficient scan or numerical continuation is required. It also gives the cumulative generating functions needed in the fourteen nontrivial fixed-small-index effective-counterterm families.

## Definition and source recurrence

Write

\[
\Phi_6(1-x,1-y,1-z)=\sum_{i,j,n\ge0}\phi_{ijn}x^iy^jz^n,
\qquad
\Phi_{ij}(z)=\sum_{n\ge0}\phi_{ijn}z^n.
\]

The source equation D1Φ6=Ω^(1), already used in the exact scalar recurrence, gives

\[
(n+i+j+1)\phi_{ijn}
=(n+i)\phi_{i-1,j,n}+(n+j)\phi_{i,j-1,n}-q_{ijn}.
\]

Negative fixed indices mean zero. Let Hn^(2)=Σ_(r=1)^n r⁻², H0^(2)=0, and define

\[
T_n=2\zeta_2-H_n^{(2)},
\]

\[
c_{ij}=\begin{cases}
1/i^2,&i>0,j=0,\\
1/j^2,&i=0,j>0,\\
1/(ij),&i,j>0.
\end{cases}
\]

Then φ00n=Tn/(n+1), while qijn=cij whenever i+j>0. These are the full function coefficients fixed by the Euclidean source normalization.

## Closed finite lattice-path formula

For 0≤r≤i, 0≤s≤j, put d=i+j and D=d−r−s, and define the rational function

\[
W_{ij;rs}(n)=\binom{D}{i-r}
\frac{(n+r+1)_{i-r}(n+s+1)_{j-s}}
{(n+r+s+1)_{D+1}},
\]

where (a)m is the rising factorial, with (a)0=1. Then

\[
\boxed{
\phi_{ijn}=W_{ij;00}(n)T_n
-\sum_{\substack{0\le r\le i,\ 0\le s\le j\\(r,s)\ne(0,0)}}
c_{rs}W_{ij;rs}(n).}
\]

This is an exact formula for all n≥0. For i,j≤4, the source sum has at most 24 terms.

To derive it, unroll the triangular source recurrence. A path from source cell (r,s) to (i,j) contributes the same numerator factors (n+r+1)…(n+i) and (n+s+1)…(n+j), independent of their order. Its successive total degrees produce the displayed denominator. The number of paths is binomial(D,i−r). The source cell (0,0) supplies Tn; all other source cells supply −crs. This proves the formula without an integration ambiguity.

Equivalently, φijn=Aij(n)Tn−Bij(n), where

\[
A_{ij}(n)=\binom{i+j}{i}
\frac{(n+1)_i(n+1)_j}{(n+1)_{i+j+1}},
\qquad
B_{ij}(n)=\sum_{(r,s)\ne(0,0)}c_{rs}W_{ij;rs}(n).
\]

Both A and B are proper rational functions with only simple poles n+c, 1≤c≤i+j+1.

## Completely explicit partial fractions

Write

\[
A_{ij}(n)=\sum_{c=1}^{d+1}\frac{a_{ij,c}}{n+c},
\qquad
B_{ij}(n)=\sum_{c=1}^{d+1}\frac{b_{ij,c}}{n+c}.
\]

All constants are rational. They can be computed by finite products alone. Define R_(ij;rs,c)=0 unless r+s+1≤c≤d+1; within that range set

\[
R_{ij;rs,c}=
\binom{d-r-s}{i-r}
\frac{\displaystyle\prod_{h=r+1}^{i}(h-c)
\displaystyle\prod_{h=s+1}^{j}(h-c)}
{(-1)^{c-r-s-1}(c-r-s-1)!(d+1-c)!}.
\]

Empty products are one, and a zero numerator cancels the candidate pole. Then

\[
a_{ij,c}=R_{ij;00,c},\qquad
b_{ij,c}=\sum_{(r,s)\ne(0,0)}c_{rs}R_{ij;rs,c}.
\]

Thus no symbolic limit or black-box partial-fraction routine is necessary.

## HPL generating basis

Use H1(z)=−log(1−z), H01(z)=Li2(z), and

\[
H_{101}(z)=\int_0^z\frac{\operatorname{Li}_2(t)}{1-t}\,dt.
\]

For c≥1 define

\[
R_c(z)=\sum_{n\ge0}\frac{z^n}{n+c}
=z^{-c}\left[H_1(z)-\sum_{k=1}^{c-1}\frac{z^k}{k}\right],
\]

\[
Q_c(z)=\sum_{n\ge0}\frac{H_n^{(2)}z^n}{n+c}
=z^{-c}\int_0^z\frac{t^{c-1}\operatorname{Li}_2(t)}{1-t}\,dt,
\quad S_c(z)=2\zeta_2R_c(z)-Q_c(z).
\]

The finite explicit HPL reduction of Qc is

\[
Q_c(z)=z^{-c}\left[H_{101}(z)-\sum_{r=0}^{c-2}J_r(z)\right],
\]

\[
J_r(z)=\frac{z^{r+1}\operatorname{Li}_2(z)}{r+1}
+\frac{(1-z^{r+1})H_1(z)-\sum_{k=1}^{r+1}z^k/k}{(r+1)^2}.
\]

For c=1 the sums are empty. The identity follows from t^(c−1)/(1−t)=1/(1−t)−Σ_(r=0)^(c−2)t^r and one integration by parts for ∫t^rLi2(t)dt.

The desired fixed-index generating function is therefore

\[
\boxed{
\Phi_{ij}(z)=\sum_{c=1}^{i+j+1}
\left[a_{ij,c}S_c(z)-b_{ij,c}R_c(z)\right].}
\]

For i,j≤4 this requires only c≤9, and hence Jr with r≤7. The entire scalar sector lies in the finite rational span of 1, H1(z), Li2(z), H101(z), and their ζ2 multiples. Apparent poles at z=0 cancel exactly; the defining series or integral formulas are preferable there.

## Initial values and examples

The constant terms are explicitly

\[
\Phi_{ij}(0)=\phi_{ij0}
=\frac{2\zeta_2-H_i^{(2)}-H_j^{(2)}}{i+j+1}.
\]

This is the known exact w=1 face coefficient formula, and is also fixed by the source recurrence. In particular,

\[
\Phi_{00}(z)=S_1(z)
=\frac{2\zeta_2H_1(z)-H_{101}(z)}z,
\]

\[
\Phi_{i0}(z)=S_{i+1}(z)-H_i^{(2)}R_{i+1}(z),
\qquad \Phi_{0j}=\Phi_{j0},
\]

\[
\Phi_{11}(z)=-2S_2(z)+4S_3(z)+2R_2(z)-5R_3(z).
\]

Equivalently,

\[
\phi_{11n}=
\frac{2(n+1)}{(n+2)(n+3)}T_n
-\frac{3n+4}{(n+2)(n+3)}.
\]

These examples illustrate the general finite formula rather than numerical tests.

## Alternative triangular HPL recursion

For direct implementation without partial fractions, the generating ODE is

\[
\left[z\partial_z+i+j+1\right]\Phi_{ij}
=\left[z\partial_z+i\right]\Phi_{i-1,j}
+\left[z\partial_z+j\right]\Phi_{i,j-1}
-\frac{c_{ij}}{1-z},\qquad i+j>0.
\]

The unique solution holomorphic at z=0 is

\[
\Phi_{ij}(z)=z^{-d-1}\int_0^z t^d
\left[t\Phi'_{i-1,j}+i\Phi_{i-1,j}
+t\Phi'_{i,j-1}+j\Phi_{i,j-1}
-\frac{c_{ij}}{1-t}\right]dt.
\]

An equivalent form avoids derivatives:

\[
\Phi_{ij}=\Phi_{i-1,j}+\Phi_{i,j-1}
-z^{-d-1}\left[
(j+1)\int_0^z t^d\Phi_{i-1,j}(t)dt
+(i+1)\int_0^z t^d\Phi_{i,j-1}(t)dt
+c_{ij}\int_0^z\frac{t^d}{1-t}dt\right].
\]

No additional boundary constants are allowed: the omitted homogeneous solution z^(−d−1) is singular at the regular Euclidean point.

## Cumulative scalar contribution for the fourteen families

Let P_(i,j,n)=Σ_(a≤i,b≤j,c≤n)φabc and set

\[
\mathcal A_{ij}(z)=\sum_{a=0}^i\sum_{b=0}^j\Phi_{ab}(z).
\]

Then

\[
\sum_{n\ge0}P_{ijn}z^n=\frac{\mathcal A_{ij}(z)}{1-z}.
\]

The scalar-hexagon contribution in the effective coefficient formula is Dijn=−2Pijn+P_(i−1,j,n)+P_(i,j−1,n)+P_(i,j,n−1). Its fixed-index generating function is

\[
\boxed{
\mathcal D_{ij}(z)=\frac{(z-2)\mathcal A_{ij}(z)
+\mathcal A_{i-1,j}(z)+\mathcal A_{i,j-1}(z)}{1-z}.}
\]

A negative fixed index means zero. Equivalently its numerator is zAij−Σ_(b≤j)Φib−Σ_(a≤i)Φaj. This adds only the rational factor (1−z)⁻¹ to the finite HPL basis above and is ready for direct substitution into each fixed-small-index e_(i,j,n) family.

All formulas converge for |z|<1. They give exact functions and exact n-dependent coefficients; no finite cutoff is used and no positivity claim for the full effective coefficient is inferred from the scalar sector alone.

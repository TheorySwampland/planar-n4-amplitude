# Fixed-index boundary of the effective counterterm

Research date: 2026-11-15. This note concerns the exact Taylor coefficients of \(F=-C_{\rm eff}\) defined in [effective-series.md](amplitude-kernel/effective-series.md), not new amplitude point evaluations. It derives the leading large-index behavior for every fixed first index, a global harmonic bound for the physical pair contribution, and an exact quadratic-size recurrence for sparse coefficient calculations. The new derivations remain pending independent review.

## Fixed-index asymptotic

Write

\[
F(1-z,1-y,1-t)=\sum_{i,j,k\ge0}e_{ijk}z^iy^jt^k.
\]

For every fixed nonnegative integer \(i\), there is a real constant \(d_i\) such that

\[
\boxed{
16e_{i,n,n}=a_iH_n^2+2b_iH_n+d_i
+O_i\!\left(\frac{\log^{M_i}(n+2)}n\right),
}
\]

for some finite \(M_i\), where

\[
a_i=2\left(H_{i+1}+\frac1{i+1}\right),
\qquad
b_i=\zeta_2+H_{i+1}^{(2)}+\frac1{(i+1)^2}-\frac{2H_i}{i+1}.
\]

In particular,

\[
\boxed{
\lim_{n\to\infty}\frac{e_{i,n,n}}{\log^2n}
=\frac18\left(H_{i+1}+\frac1{i+1}\right)>0.
}
\]

This proves eventual positivity along each fixed-first-index family. The threshold may depend on \(i\); it is not an all-index coefficient certificate.

The leading terms for the three requested families are

\[
\begin{aligned}
e_{0,n,n}&=\frac14H_n^2+\frac{\zeta_2+2}{8}H_n+O(1),\\
e_{1,n,n}&=\frac14H_n^2+\frac{\zeta_2+1/2}{8}H_n+O(1),\\
e_{2,n,n}&=\frac{13}{48}H_n^2+\frac{\zeta_2+17/36}{8}H_n+O(1).
\end{aligned}
\]

The equal quadratic terms in the first two rows explain the failure of a monotone-index shortcut:

\[
\boxed{
e_{1,n,n}-e_{0,n,n}=-\frac3{16}H_n+O(1)<0
\quad\text{eventually}.
}
\]

For every fixed \(i\ge1\), the next-index difference instead has positive leading term

\[
e_{i+1,n,n}-e_{i,n,n}
=\frac{i}{8(i+1)(i+2)}H_n^2+O_i(H_n).
\]

These statements concern differences of coefficients. A negative difference does not imply a negative coefficient or refute CM of the effective counterterm.

## Coefficient transfer

The [two-small-variable boundary calculation](amplitude-kernel/effective-boundary.md) gives, with \(s=-\log v\), \(r=-\log w\),

\[
16uvwF=A(u)sr+B(u)(s+r)+D(u)
+\text{positive-power logarithmic terms},
\]

\[
A(u)=\frac{2(1+u)(-\log u)}{1-u},
\qquad
B(u)=\zeta_2+
\frac{(1+u)\operatorname{Li}_2(1-u)-u\log^2u}{1-u}.
\]

For a coefficient statement, the real asymptotic along a ray alone is insufficient. Here the integral representations give the required uniform complex extension. Fix a small disk \(|u-1|\le\rho<1\). The rational factors obey

\[
|1+uA|\ge(1-\rho)(1+A),\qquad A>0,
\]

and hence dominate every fixed \(u\)-derivative uniformly. The remaining small-variable structure can be seen without the discriminant parametrization:

* For \(I_W(u,v)\), split the large \(B\) region and set \(b=1/B\). Its density contains
    \[
    \frac{W(A,1/b)}{(1+A+Ab)(b+v)},
    \]
    where \(W(A,1/b)\) is a polynomial in \(\log b\) with coefficients analytic near \(b=0\), uniformly after the dominated \(A\) integral. The Mellin density has the same form with at most quadratic parameter logarithms.
* For \(G(v,w)\), reciprocating both positive parameters gives denominators \((a+v)(b+w)(1+a+b)\). Its numerator has a finite logarithmic polynomial in \(a,b\) with analytic coefficients near \((0,0)\). This is a double Stieltjes representation of the required normal-crossing expansion.
* For \(\Phi_6(u,v,w)\), expand its common kernel as
    \[
    k(q,w)=\sum_{m\ge0}w^mq^{-m-1}(\log q-\log w),
    \qquad q=(1+uA)(1+vB).
    \]
    On fixed slit sectors and the chosen \(u\)-disk, \(|q|\) is bounded away from zero. This expansion converges uniformly for sufficiently small \(w\). The reciprocal \(B\) substitution gives the corresponding power-log expansion in \(v\). The apparent discriminant degeneracy at \(u=1,v=w=0\) therefore introduces no extra divisor in this representation.

An elementary Stieltjes integral of an analytic density times \(a^p\log^qa\) has a convergent power-log expansion at its small argument. For \(q=0\), this follows directly by dividing \(a^p\) by \(a+v\); logarithmic factors follow by differentiation of the exponent. Splitting the parameter domain into its small regions and their complements proves the uniform statement above. The elementary and HPL counterterms have the same finite power-log form. The removable factor \(1-u-v\) is handled through the integral for \(G\), rather than expanded before its cancellation.

Thus the leading coefficients extend holomorphically to the \(u\)-disk, including the otherwise undisplayed \(D(u)\). Cauchy's formula permits extraction of any fixed \(z^i\). This yields

\[
16[z^i]F(1-z,v,w)
=\frac{a_i sr+b_i(s+r)+d_i}{vw}
+\text{terms missing at least one leading pole}.
\]

The coefficients \(a_i\) follow from
\(A(u)/u=2[\ell(u)/u+\ell(u)]\), with \(\ell(u)=-\log u/(1-u)\). The stated \(b_i\) are the exact harmonic coefficients of \(B(u)/u\) derived in the boundary note. The constants are \(d_i=[z^i]D(1-z)/(1-z)\); they are not numerically fitted here.

Finally,

\[
[y^n]\frac{-\log(1-y)}{1-y}=H_n,
\qquad
[y^n]\frac1{1-y}=1.
\]

The normal-crossing remainder is analytic in the corresponding slit neighborhoods, and the positive-parameter representations are analytic at all other points of the unit coefficient circles. Darboux extraction can therefore be applied in each variable. Losing one pole replaces a harmonic-power coefficient by an \(O(n^{-1}\log^M n)\) coefficient. Equivalently, this follows from the explicit logarithm coefficients \([y^n](-\log(1-y))^p=p![{n\atop p}]/n!\) and finite differences for positive powers of \(1-y\). This gives the displayed remainder after the two coefficient extractions. It is the complex uniformity and pole-loss estimate, rather than only the original real boundary limit, that justify the large-index conclusion.

## Global physical-pair bound

Let \(A^W_{ij}\) be the physical \(I_W\) part of the pair coefficient in the exact reduction. Put

\[
I=i+1,\quad J=j+1,\qquad
U_N=\sum_{r=1}^N\frac{H_r^{(2)}}r.
\]

Define the explicit harmonic expression

\[
\boxed{
\begin{aligned}
L_{ij}={}&\frac12H_IH_J(H_I+H_J)
+\frac32\left(H_IH_J^{(2)}+H_JH_I^{(2)}\right)\\
&-\zeta_2(H_I+H_J)+U_I+U_J.
\end{aligned}
}
\]

Then, for every pair of nonnegative indices,

\[
\boxed{L_{ij}\le A^W_{ij}\le L_{ij}+K_i+K_j,}
\qquad
K_i=\zeta_3-\sum_{r=1}^{i+1}\frac{H_{r-1}}{r^2}>0.
\]

This supplies a uniform error bound for replacing the physical moments by a closed harmonic formula.

To prove it, write the unit-square density as

\[
\mathcal W(a,b)=\log a\log b+\zeta_2
-\operatorname{Li}_2(a)-\operatorname{Li}_2(b)+\operatorname{Li}_2(ab),
\]

and set \(W_0=\mathcal W-\operatorname{Li}_2(ab)\). The established positivity of \(\mathcal W\) gives the exact positive remainder

\[
\frac{\mathcal W}{1-ab}-W_0
=\operatorname{Li}_2(ab)+\frac{ab\mathcal W}{1-ab}
=:\mathcal R(a,b)\ge0.
\]

With \(\chi_N(b)=[1-(1-b)^N]/b\), the pair moment is

\[
A^W_{ij}=\int_0^1\!\int_0^1
\left[I(1-a)^{I-1}\chi_J(b)+J(1-b)^{J-1}\chi_I(a)\right]
\frac{\mathcal W(a,b)}{1-ab}\,da\,db.
\]

Replacing the final density by \(W_0\) gives \(L_{ij}\). The evaluation uses

\[
\int_0^1\chi_N(b)(-\log b)\,db
=\tfrac12(H_N^2+H_N^{(2)}),
\]

\[
J_N:=\int_0^1\frac{\operatorname{Li}_2(b)(1-b)^N}{b}\,db
=\zeta_3-\zeta_2H_N+U_N,
\]

together with the elementary beta integrals for \(-\log a\) and \(\operatorname{Li}_2(a)\). The identity for \(J_N\) follows by subtracting consecutive values and using
\(\int_0^1(1-b)^{N-1}\operatorname{Li}_2(b)\,db=(\zeta_2-H_N^{(2)})/N\).

For the upper bound, use \(0\le\chi_J(b)\le1/b\). The first remainder term is at most

\[
K_i=I\int_0^1(1-a)^{I-1}
\left[\operatorname{Li}_3(a)+a\int_0^1\frac{\mathcal W(a,b)}{1-ab}\,db\right]da,
\]

and the second is at most \(K_j\). The monomial moment in brackets, with \(D=r+1\), is

\[
\int_0^1a^r\left[\cdots\right]da
=\frac{\zeta_3}{D}+\frac{H_D^2-H_D^{(2)}}{2D^2}.
\]

This follows by adding the elementary \(\operatorname{Li}_3\) moment to the exact \(T_{r+2,1}\) moment from the coefficient note. Their \(\zeta_2\) and \(H_D/D^3\) terms cancel.

The remaining finite binomial transform is elementary harmonic duality. If \(H_D^{(1,1)}=(H_D^2-H_D^{(2)})/2\), then

\[
\sum_{D=1}^I(-1)^{D-1}\binom ID\frac{H_D^{(1,1)}}D
=-\sum_{r=1}^I\frac{H_{r-1}}{r^2}.
\]

For a short proof, the generating series on the left is
\(-S(-z/(1-z))/(1-z)\), where
\(S(z)=H_{011}(z)+H_{111}(z)\). Differentiation gives
\(S(-z/(1-z))=H_{011}(z)\), and coefficient comparison proves the identity. This establishes the stated formula for \(K_i\).

The positive tail representation also gives

\[
0<K_i\le\frac{H_{i+1}+1}{i+1},\qquad K_i\to0.
\]

For fixed \(i\), monotone convergence in the first remainder term and the bound by \(K_n\) on the second give

\[
A^W_{i,n}-L_{i,n}\longrightarrow K_i,
\qquad A^W_{n,n}-L_{n,n}\longrightarrow0.
\]

Thus replacing the cyclic physical sum by \(L\) changes \(e_{i,n,n}\) by a quantity tending to \(K_i/8\). For \(i=0,1,2\), these constants are respectively \(\zeta_3/8\), \((\zeta_3-1/4)/8\), and \((\zeta_3-5/12)/8\).

More generally, if

\[
E^L_{ijk}=\frac{\sum_{\rm cyc}L_{ij}+3\sum_{\rm cyc}A^m_{ij}-B_{ijk}}{16},
\]

then the full exact coefficients obey the uniform sandwich

\[
\boxed{E^L_{ijk}\le e_{ijk}\le E^L_{ijk}+\frac{K_i+K_j+K_k}{8}.}
\]

## Exact recurrence and sparse certificate

[recurrence.py](effective-index-boundary/recurrence.py) uses the original [effective_series.py](amplitude-kernel/effective_series.py) conventions but avoids its repeated two-dimensional binomial transforms. All entries remain exact triples multiplying \((\zeta_4,\zeta_2,1)\).

Let \(h\) be the coefficient array of \(\Psi^{(1)}/(1-u-v)\) at \((1,1)\), and let \(q\) be that of \(\Psi^{(1)}\). Then

\[
h_{ij}=h_{i-1,j}+h_{i,j-1}-q_{ij}.
\]

The pentaladder differential equation implies that the interior coefficients \(p_{ij}\) of \(\Psi^{(2)}\) satisfy

\[
p_{ij}=\frac1{ij}\sum_{a<i,\,b<j}h_{ab},\qquad i,j>0.
\]

The boundary row comes from the existing single-index physical moment formula. The physical and Mellin arrays then obey

\[
g^W_{ij}=g^W_{i-1,j}+g^W_{i,j-1}-p_{ij},
\qquad
g^m_{ij}=g^m_{i-1,j}+g^m_{i,j-1}-n_{ij}.
\]

Two-dimensional prefix sums supply the pair coefficients. The scalar-hexagon recurrence is needed only on the fixed-width slab \(0\le i\le2\), \(0\le j,k\le N\). This uses \(O(N^2)\) rational-arithmetic operations; integer bit costs still grow with \(N\). The internal recurrence grids are not a scan of three-index coefficient boxes.

Only \(n=8,16,32,64,128\) and \(i=0,1,2\) were requested. Every one of the 15 resulting coefficients has a strictly positive Arb enclosure. One exact equality at the new index \((2,8,8)\) checked the new recurrence against the original calculator. No earlier index-monotonicity test was repeated.

| \(n\) | \(e_{0,n,n}\), approximately | \(e_{1,n,n}\), approximately | \(e_{2,n,n}\), approximately |
| --- | --- | --- | --- |
| 8 | 3.45570957033 | 3.21454687308 | 3.50762152588 |
| 16 | 4.77035544880 | 4.34997122120 | 4.70783439212 |
| 32 | 6.34490960074 | 5.75557098246 | 6.20184587363 |
| 64 | 8.17136565434 | 7.42440607664 | 7.98342510260 |
| 128 | 10.24415046235 | 9.34890024164 | 10.04442723393 |

[sample.json](effective-index-boundary/sample.json) retains exact rational triples, Arb enclosures, timings, and the residuals after subtracting the two proved harmonic terms. No constant \(d_i\) is fitted from those residuals. The \(N=128\) recurrence took approximately three seconds. Precision is increased with \(N\) to handle the large intermediate rational/zeta cancellations; the final ball determines each certified sign.

The new physical lower bound was also substituted at those same 15 indices, keeping the Mellin and scalar terms exact. Every resulting lower bound is Arb-certified positive. For example, at \(n=128\) the lower bounds for \(i=0,1,2\) are approximately 10.0881134769, 9.2231441112, and 9.9387779364. [lower-bound.json](effective-index-boundary/lower-bound.json) contains those exact calculations. This checks a new bound on the already selected families; it adds no index scan.

## Stronger positive truncation

The elementary harmonic bound is not by itself a proof of the complete coefficient inequality. At \((0,0,0)\), inserting it gives

\[
\frac{63\zeta_4-52\zeta_2+12}{32}<0,
\]

although the actual coefficient is positive. This is a failure of the lower bound, not a negative coefficient.

A stronger positive geometric truncation preserves more of the physical density:

\[
\frac{\mathcal W}{1-ab}\ge(1+ab)\mathcal W\ge W_0.
\]

Its exact omitted density is \(a^2b^2\mathcal W/(1-ab)\ge0\). The finite coefficients use only the already explicit monomial moments of \(\mathcal W\), without the geometric denominator. At the reference coefficient this gives the positive lower bound

\[
\frac{63\zeta_4-25\zeta_2-27}{32}>\frac1{1000}.
\]

[constant_bound.py](effective-index-boundary/constant_bound.py) and its [record](effective-index-boundary/constant_bound.json) prove these two statements by exact rational substitution into the previously established Machin bounds for \(\pi\). They do not recalculate any old coefficient. The stronger truncation automatically improves all 15 positive sparse lower bounds above. Whether a fixed finite truncation proves the entire three-index inequality remains open here.

## Fixed-pair byproduct

The one-small-variable boundary formula also supplies the leading tail for every fixed pair \((i,j)\):

\[
e_{i,j,n}=\frac{d_{ij}}{16}H_n+O_{i,j}(1),
\]

\[
d_{ij}=b_i^0+b_j^0
+\left(H_{i+1}+\frac3{i+1}\right)H_j
+\left(H_{j+1}+\frac3{j+1}\right)H_i>0,
\]

where \(b_i^0=b_i-\zeta_2\). This is obtained by extracting the two fixed coefficients of \(D_1(u,v)/(uv)\) in the boundary note, with the same uniform Stieltjes/coefficient argument. It was shared with the agents treating the remaining fixed-small-pair families; their exact all-\(n\) bounds are separate work.

## Scalar fixed-pair formula

There is also an exact, non-asymptotic simplification of the scalar-hexagon term for fixed \(i,j\). Write \(T_k=2\zeta_2-H_k^{(2)}\). The existing scalar recurrence gives

\[
\phi_{ijk}=R_{ij}(k)T_k+S_{ij}(k),
\qquad
\boxed{
R_{ij}(k)=\binom{i+j}{i}
\frac{(k+1)_i(k+1)_j}{(k+1)_{i+j+1}}.
}
\]

Here \((x)_n\) is the rising factorial, \(S_{00}=0\), and for \(i+j>0\),

\[
S_{ij}(k)=\frac{(i+k)S_{i-1,j}(k)+(j+k)S_{i,j-1}(k)-q_{ij}}
{i+j+k+1},
\]

with \(q_{ij}=1/(ij)\) for positive \(i,j\), and \(q_{i0}=1/i^2\), \(q_{0j}=1/j^2\). Negative-index terms vanish. The formula for \(R\) follows by summing the weighted lattice paths of the homogeneous recurrence: every path has the same rising-factorial numerator and denominator.

Both rational functions have only simple poles among \(k=-1,\ldots,-i-j-1\), and vanish at infinity. Hence

\[
\phi_{ijk}=\sum_{r=1}^{i+j+1}\frac{A_rT_k+B_r}{k+r}
\]

with explicitly computable rational \(A_r,B_r\). This eliminates the long-index scalar recurrence from a fixed-pair tail calculation.

Its cumulative sums are elementary finite harmonic expressions. Set

\[
M_r(N)=\sum_{k=0}^N\frac{T_k}{k+r},\qquad
M_1(N)=2\zeta_2H_{N+1}-U_{N+1}+H_{N+1}^{(3)},
\]

and \(M_1(-1)=0\). For every positive integer \(r\),

\[
\begin{aligned}
M_r(N)={}&M_1(N+r-1)-M_1(r-2)\\
&+\sum_{d=1}^{r-1}\left[
\frac{H_{N+d}^{(2)}-H_{d-1}^{(2)}}{r-d}
+\frac{H_{N+r}-H_{r-1}-H_{N+d}+H_{d-1}}{(r-d)^2}
\right].
\end{aligned}
\]

This follows from \(T_k=T_{k+r-1}+\sum_{d=1}^{r-1}(k+d)^{-2}\) and elementary partial fractions. Thus

\[
\sum_{k=0}^N\phi_{ijk}
=\sum_r\left[A_rM_r(N)+B_r(H_{N+r}-H_{r-1})\right].
\]

Finite summation over the two fixed indices supplies the cumulative \(P\) terms in the exact coefficient inequality. This formula was shared with the agents closing the remaining fixed-pair families; it is an algebraic byproduct and was not used for another numerical scan.

[scalar_family.py](effective-index-boundary/scalar_family.py) exports the exact rational \(A_r,B_r\) lists for \(0\le i\le j\le4\) to [scalar-family.json](effective-index-boundary/scalar-family.json). Its symbolic partial fractions reconstruct the finite-index recurrences exactly. No values of the long index \(k\) are sampled by this calculation.

## Scope and reproduction

No negative cube coefficient was found. Every finite coefficient statement reported here has an exact algebraic expression and a certified sign enclosure. The asymptotic statements prove eventual positivity only after the indicated index or pair is fixed, and the global physical-moment bounds are not by themselves the full counterterm inequality. Since the reference point \((1,1,1)\) lies outside \(P\), even a negative coefficient would obstruct the stronger cube extension rather than directly refute the original amplitude proposition.

From the repository root:

```sh
uv run research/six-point-complete-monotonicity/work/effective-index-boundary/recurrence.py \
    --n 8 16 32 64 128
uv run research/six-point-complete-monotonicity/work/effective-index-boundary/recurrence.py \
    --physical-lower-bound
uv run research/six-point-complete-monotonicity/work/effective-index-boundary/constant_bound.py
uv run research/six-point-complete-monotonicity/work/effective-index-boundary/scalar_family.py
```

The recurrence script pins `python-flint==0.9.0` for Arb enclosures; the scalar-family script pins `sympy==1.14.0`. Previous source and test artifacts remain unchanged.

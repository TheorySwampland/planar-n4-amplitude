# Pairwise moment inequality

Research date: 2026-11-15. This note derives uniform lower bounds for the pairwise contribution in [the effective-counterterm coefficient reduction](effective-series.md). The bounds hold at every indicated index; they are not inferred from a finite scan. Together with the physical and scalar-hexagon bounds, they now form part of the [completed proof that the effective counterterm is CM on the unit cube](effective-cm.md), used in the [full three-loop theorem](../three-loop-cm.md). The new derivations have not been independently reviewed.

Write

\[
A^m_{ij}=(i+1)\sum_{n=0}^jg^m_{in}+(j+1)\sum_{m=0}^ig^m_{mj},
\qquad
A^W_{ij}=(i+1)\sum_{n=0}^jg^W_{in}+(j+1)\sum_{m=0}^ig^W_{mj},
\]

where \(g^m=[s^2]g^s\) and \(g^W\) are the Mellin and physical moments in that reduction. Thus its \(A_{ij}=A^W_{ij}+3A^m_{ij}\). Use

\[
h_i=H_i,\quad a_i=\frac1{i+1},\quad
\delta_i=\zeta_2-H_i^{(2)},\quad
S_i=\sum_{n=0}^i\frac{\delta_n}{n+1},
\]

and define the explicit Jensen sum

\[
J_{ij}=\frac12\sum_{n=0}^j\frac{(h_i-H_n)^2}{n+1}
+\frac12\sum_{m=0}^i\frac{(h_j-H_m)^2}{m+1}.
\]

## Uniform retained-variance bound

For every \(i,j\ge1\),

\[
\boxed{\begin{aligned}
A^m_{ij}\ge J_{ij}+R_{ij},\qquad
R_{ij}={}&\frac12\left[S_i+S_j+
\delta_i(H_{j+1}-1)+\delta_j(H_{i+1}-1)\right]\\
&-\zeta_2\left[\frac{j}{i(j+1)}+\frac{i}{j(i+1)}\right].
\end{aligned}}
\]

The correction \(R_{ij}\) is retained explicitly. Replacing it by zero loses a finite constant that matters in the full cyclic inequality. In particular, \(R_{ij}\to2\zeta_3\) when both indices tend to infinity with bounded harmonic difference.

To prove the bound, first expand the exact normalized Beta generator,

\[
g^s_{ij}=\frac1{\Gamma(1+s)\Gamma(1-s)}
\sum_{\ell\ge0}B(\ell+1+s,i+1-s)B(\ell+1-s,j+1+s).
\]

Set

\[
w_\ell=B(\ell+1,i+1)B(\ell+1,j+1),
\qquad w_0=\frac1{(i+1)(j+1)}.
\]

The first logarithmic derivative of each normalized summand at \(s=0\) equals \(h_j-h_i\), independently of \(\ell\). The second logarithmic derivative is

\[
2\zeta_2-2H_\ell^{(2)}-H_i^{(2)}-H_j^{(2)}.
\]

Consequently

\[
g^m_{ij}=f_{ij}g^0_{ij}-\sum_{\ell\ge0}w_\ell H_\ell^{(2)},
\qquad
f_{ij}=\frac12(h_i-h_j)^2+\frac12(\delta_i+\delta_j).
\]

The second logarithmic derivative of an individual normalized summand can be negative. No positivity is attributed to these individual derivatives.

For \(i,j\ge1\), let \(X,Y\) be independent random variables with respective densities \((i+1)(1-X)^i\) and \((j+1)(1-Y)^j\) on \((0,1)\). Then

\[
\frac{g^0_{ij}-w_0}{w_0}
=\mathbb E\frac{XY}{1-XY}
\le\mathbb E\frac{XY}{(1-X)(1-Y)}
=\frac1{ij}.
\]

Using \(f_{ij}\ge0\), \(g^0_{ij}\ge w_0\), and \(H_\ell^{(2)}\le\zeta_2\), this proves

\[
g^m_{ij}\ge\frac1{(i+1)(j+1)}
\left[\frac12(h_i-h_j)^2+\frac12(\delta_i+\delta_j)-\frac{\zeta_2}{ij}\right].
\]

The exact axis formula is

\[
g^m_{i0}=\frac12\delta_i(h_i^2+\zeta_2)
+\frac12(\zeta_4-H_i^{(4)}).
\]

It follows by expanding the known univariate \(N(u,1)/(1-u-1)\), or by summing its harmonic coefficient difference. Since \((i+1)\delta_i>1\),

\[
(i+1)g^m_{i0}>\frac12h_i^2+\frac12\zeta_2.
\]

Apply the interior bound to \(1\le n\le j\) in the first row of \(A^m\), and the last axis bound at \(n=0\). Use

\[
\sum_{n=1}^j\frac1{n(n+1)}=\frac{j}{j+1}.
\]

The axis \(\zeta_2/2\) exactly restores the omitted \(\delta_0/2\) term in \(S_j/2\). Adding the second row gives the boxed formula, with no lost boundary term.

## Jensen identity

The positive triangle representation in [effective-series.md](effective-series.md) and the first derivative of the Beta generator give

\[
g^m_{ij}\ge\frac12(h_i-h_j)^2g^0_{ij}
\ge\frac{(h_i-h_j)^2}{2(i+1)(j+1)}.
\]

Here Jensen is applied to the full positive triangle measure, not to the individual normalized Beta summands. Summation proves \(A^m_{ij}\ge J_{ij}\).

For a closed form define the tails

\[
\tau_i=\zeta_3-H_i^{(3)},\qquad
\chi_i=\sum_{r=i+1}^{\infty}\frac{\delta_{r-1}}r
=\sum_{m=i+1}^{\infty}\frac{H_m-H_i}{m^2}.
\]

The harmonic shuffle identity \(\sum_{m\ge1}H_m/m^2=2\zeta_3\) gives

\[
\chi_i=2\zeta_3-\zeta_2H_i+
\sum_{r=1}^i\frac{H_{r-1}^{(2)}}r,
\qquad S_i=2\zeta_3-\chi_{i+1}.
\]

Finite harmonic summation gives the exact identity

\[
\begin{aligned}
J_{ij}={}&\frac{h_i^3+h_j^3}{6}
+\frac{\zeta_2}{2}(h_i+h_j)-\frac{4\zeta_3}{3}\\
&+\frac{a_i+a_j}{2}(h_i-h_j)^2
+\frac12(h_i-h_j)(\delta_i-\delta_j)\\
&+\frac{\chi_i+\chi_j}{2}
-\frac{\tau_i+\tau_j}{3}.
\end{aligned}
\]

The identity can be obtained by expanding each square in the finite definition of \(J\), using \(\sum_{n=0}^jH_n/(n+1)=[H_{j+1}^2-H_{j+1}^{(2)}]/2\), and summing the remaining cubic harmonic product by shuffle. It is valid also when either index is zero.

If \(i\ge j\), then

\[
\delta_j-\delta_i
=\sum_{r=j+1}^i\frac1{r^2}
\le a_j(h_i-h_j).
\]

Thus the second line of the identity is nonnegative. Also \(\chi_i\ge\tau_i\), term by term in the tail sum. In particular,

\[
J_{ij}\ge\frac{h_i^3+h_j^3}{6}
+\frac{\zeta_2}{2}(h_i+h_j)-\frac{4\zeta_3}{3}.
\]

## Axis allocation

The following allocation handles precisely the univariate part of the coefficient subtraction:

\[
\boxed{3A^m_{i0}>\frac{v_i+v_0}{2}\qquad(i\ge0).}
\]

By symmetry the same holds on the other axis. Here \(v_i\) is the exact coefficient defined in [effective-series.md](effective-series.md), not an asymptotic replacement.

Put \(N=i+1\), \(h=H_i\), \(r_2=\delta_i\), and \(r_4=\zeta_4-H_i^{(4)}\). Summing the axis moment above gives

\[
\begin{aligned}
A^m_{i0}={}&r_2\left[N(h^2+\zeta_2)-(N-\tfrac12)h+N-1\right]+Nr_4\\
&+\frac{h^3}{6}-\frac{h^2}{2}+h-\frac{H_i^{(2)}}2
+\frac{H_i^{(3)}}3+\frac{\zeta_2h}{2}.
\end{aligned}
\]

One can derive this finite identity by interchanging the harmonic tail sums in the exact \(g^m_{m0}\). The needed ordinary sum is
\(\sum_{m=0}^iH_m^2=(i+1)H_i^2-(2i+1)H_i+2i\); the remaining weighted sums are harmonic shuffle identities.

Use \(r_2>1/N\), \(r_4>1/(3N^3)\), \(H_i^{(2)}<\zeta_2\), and \(H_i^{(3)}\ge0\). The bracket multiplying \(r_2\) is positive, so

\[
3A^m_{i0}\ge\frac{h^3}{2}+\frac{3h^2}{2}
+\frac{3\zeta_2h}{2}+\frac{3\zeta_2}{2}
+3-\frac3N+\frac{3h}{2N}+\frac1{N^2}.
\]

Direct finite summation of \(v_i\) gives the useful exact tail expression

\[
v_i=H_N^3+3\zeta_2H_N-H_N\delta_N-2\tau_N+\chi_N.
\]

Since \(\chi_N\le2\zeta_3\), it follows that
\(v_i\le H_N^3+3\zeta_2H_N+2\zeta_3\). Also \(v_0=4+\zeta_2\). Subtracting half of these bounds yields

\[
\begin{aligned}
3A^m_{i0}-\frac{v_i+v_0}{2}\ge{}&
\frac32(1-N^{-1})h^2
+\frac{3h}{2}(N^{-1}-N^{-2})
+N^{-2}-\frac1{2N^3}\\
&+\zeta_2+1-\zeta_3
-\frac{3+3\zeta_2/2}{N}.
\end{aligned}
\]

For \(N\ge3\), use \(h\ge1\). The right side is at least
\(1+\zeta_2/2-\zeta_3>0\), since \(\zeta_2>1\) and \(\zeta_3<3/2\). The two remaining exact differences are

\[
3A^m_{00}-v_0=\frac{21}{2}\zeta_4-\zeta_2-4>0,
\]

\[
3A^m_{10}-\frac{v_1+v_0}{2}=21\zeta_4-\frac54\zeta_2-15>0.
\]

Both signs already follow from \(\zeta_4>1\), \(\zeta_2<2\).

## Strong axis compensation

For the zero-index slab of the full cyclic coefficient, retaining the quadratic surplus is more useful than merely allocating \(v_i\). For every \(i\ge1\),

\[
\boxed{3A^m_{i0}-\frac{v_i}{2}
\ge\frac32H_i^2+\frac32\zeta_2+3.}
\]

In fact the left side minus the displayed right side is at least

\[
a_i(\tfrac12-a_i)H_i+\frac54a_i^2-\frac32a_i^3
+\zeta_3-\frac{\chi_i}{2}\ge0.
\]

Every term in this last bound is nonnegative for \(i\ge1\). This is a uniform analytic bound, with no finite exception calculation.

To see the cancellation explicitly, put \(h=H_i\), \(a=(i+1)^{-1}\), and \(N=i+1\). The exact univariate coefficient can be rewritten as

\[
v_i=h^3+3ah^2+4a^2h+4a^3+3\zeta_2h+3\zeta_2a
-h\delta_i-2a\delta_i-2\tau_i+\chi_i.
\]

Together with the exact axis moment, this gives

\[
\begin{aligned}
3A^m_{i0}-\frac{v_i}{2}={}&
\delta_i\left[3N(h^2+\zeta_2)-(3N-2)h+3N-\tfrac32+a\right]
+3N(\zeta_4-H_i^{(4)})\\
&-\frac32(1+a)h^2+(3-2a^2)h
-\frac32\zeta_2(1+a)+\zeta_3-\frac{\chi_i}{2}-2a^3.
\end{aligned}
\]

The bracket multiplying \(\delta_i\) is positive. The convex trapezoid bound gives

\[
\delta_i\ge a+\frac{a^2}{2},\qquad
\zeta_4-H_i^{(4)}\ge\frac{a^3}{3}.
\]

Substituting these bounds in the exact difference and collecting terms yields the stronger displayed estimate. Notice that the terms proportional to \(a\zeta_2\) cancel. This cancellation avoids the \(1/N\) losses of the coarser axis allocation proof.

For completeness, the cumulative axis moment itself has the exact expression

\[
\begin{aligned}
\sum_{m=0}^i g^m_{m0}={}&\delta_i
\left[\frac N2(h^2+\zeta_2)-(N-\tfrac12)h+N-1\right]
+\frac N2(\zeta_4-H_i^{(4)})\\
&+\frac{h^3}{6}-\frac{h^2}{2}+h-\frac{H_i^{(2)}}2
+\frac{H_i^{(3)}}3+\frac{\zeta_2h}{2}.
\end{aligned}
\]

## Coarse interior allocation

The same allocation also holds uniformly when both indices are at least 64:

\[
\boxed{3A^m_{ij}>\frac{v_i+v_j}{2}\qquad(i,j\ge64).}
\]

This cutoff is only a convenient analytic bound, not a claim of optimality. The [completed cyclic coefficient proof](effective-cm.md) uses the sharper retained-variance expression above without this loss.

For \(i\ge1\), the tail satisfies
\(\chi_i\le1/i\), because \(\delta_{r-1}\le1/(r-1)\). Drop the positive \(\delta\)-terms in \(R\), and combine the preceding Jensen bound with \(S_i=2\zeta_3-\chi_{i+1}\). This gives

\[
A^m_{ij}\ge\frac{h_i^3+h_j^3}{6}
+\frac{\zeta_2}{2}(h_i+h_j)+\frac{2\zeta_3}{3}
-\frac{\chi_{i+1}+\chi_{j+1}}2
-\zeta_2(i^{-1}+j^{-1}).
\]

The exact tail expression for \(v_i\) also implies

\[
v_i-h_i^3-3\zeta_2h_i
\le\frac{3h_i^2+3\zeta_2+1}{i+1}
+\frac{4h_i}{(i+1)^2}+\frac4{(i+1)^3}.
\]

Thus

\[
A^m_{ij}-\frac{v_i+v_j}{6}
\ge\frac{2\zeta_3}{3}-E_i-E_j,
\]

\[
E_i=\frac{\zeta_2}{i}
+\frac{3h_i^2+3\zeta_2+4}{6(i+1)}
+\frac{2h_i}{3(i+1)^2}+\frac2{3(i+1)^3}.
\]

Every summand of \(E_i\) decreases for \(i\ge5\). For the only nontrivial factor, \(H_i^2/(i+1)\), the one-step inequality is equivalent to \(H_i^2\ge2H_i+1/(i+1)\), which holds at \(i=5\) and remains true. The factor \(H_i/(i+1)^2\) decreases already for \(i\ge1\).

Using \(\zeta_2<2\) and \(H_{64}<11/2\),

\[
E_{64}<\frac2{64}+\frac{3(11/2)^2+10}{6\cdot65}
+\frac{11}{3\cdot65^2}+\frac2{3\cdot65^3}
=\frac{7657519}{26364000}<\frac13.
\]

The harmonic bound follows from \(H_{64}\le1+\log64\) and \(\log2<3/4\). Finally \(\zeta_3>1\) makes the displayed allocation strict. This proves an infinite region of indices; it is not a finite coefficient test.

## First-strip allocation

[The first-strip derivation](effective-pair/first-strip.md) additionally proves

\[
3A^m_{i1}>\frac{v_i+v_1}{2}\qquad(i\ge0),
\]

and its symmetric counterpart. Its exact moment is particularly simple:

\[
g^m_{i1}=\frac12\left[
\bigl((i+1)\delta_i-1\bigr)\bigl((H_i-1)^2+\zeta_2+1\bigr)
+(i+1)(\zeta_4-H_i^{(4)})-\delta_i\right].
\]

An analytic bound proves \(A^m_{i1}-(v_i+v_1)/6>767/12240\) for all \(i\ge15\). The fifteen remaining cases are closed by [exact rational zeta enclosures](effective-pair/first-strip.json), reproduced by [the finite certificate script](effective-pair/first-strip.py). This finite exception calculation is tied to an infinite-index bound and is not a scan-based conjecture.

## Positive physical tail expansion

Use \(q,r\in(0,1)\) and \(L(q)=-\log(1-q)\). The physical moment can be written

\[
g^W_{ij}=\int_0^1\!\int_0^1
\frac{q^ir^j}{q+r-qr}
\left[L(q)L(r)+\sum_{n\ge1}
\frac{[1-(1-q)^n][1-(1-r)^n]}{n^2}\right]dq\,dr.
\]

All terms in this representation are nonnegative. Define

\[
b_i(\ell)=B(i+1,\ell+1),\qquad
t_i(\ell)=b_i(\ell)(H_{i+\ell+1}-H_\ell),
\]

\[
d_i(\ell,n)=b_i(\ell)-b_i(\ell+n).
\]

Expanding \([q+r-qr]^{-1}=\sum_{\ell\ge0}(1-q)^\ell(1-r)^\ell\) and using Tonelli gives the exact positive series

\[
\boxed{g^W_{ij}=\sum_{\ell\ge0}t_i(\ell)t_j(\ell)
+\sum_{\ell\ge0}\sum_{n\ge1}\frac{d_i(\ell,n)d_j(\ell,n)}{n^2}.}
\]

The cumulative sums required for \(A^W\) also have closed forms:

\[
\sum_{r=0}^jb_r(\ell)=
\begin{cases}
H_{j+1},&\ell=0,\\
\ell^{-1}-B(j+2,\ell),&\ell\ge1,
\end{cases}
\]

\[
\sum_{r=0}^jt_r(\ell)=
\begin{cases}
\tfrac12(H_{j+1}^2+H_{j+1}^{(2)}),&\ell=0,\\
\ell^{-2}-B(j+2,\ell)(H_{j+\ell+1}-H_{\ell-1}),&\ell\ge1.
\end{cases}
\]

For the \(d\)-sum take the difference of the corresponding \(b\)-sums. These formulas allow finite positive portions of the physical measure to be retained without alternating binomial cancellation.

For example, the simple pointwise bound on the bracket
\(L(q)L(r)+\zeta_2qr\) gives the all-index lower bound

\[
\begin{aligned}
A^W_{ij}\ge{}&\frac12H_{i+1}(H_{j+1}^2+H_{j+1}^{(2)})
+\frac12H_{j+1}(H_{i+1}^2+H_{i+1}^{(2)})\\
&+\zeta_2\left[
\frac{i+1}{i+2}(H_{j+2}-1)
+\frac{j+1}{j+2}(H_{i+2}-1)\right].
\end{aligned}
\]

Indeed, \(1-(1-q)^n\ge q\), while \((q+r-qr)^{-1}\ge1\). Stronger physical bounds may keep further terms of the exact positive series.

## Scope

The retained-variance bound and exact axis surplus are inputs to the [completed cyclic inequality](effective-cm.md), which includes the physical moments and scalar hexagon and proves CM of \(F=-C_{\rm eff}\) on the unit cube. The resulting bulk theorem is combined with boundary transport and a value bound in [the complete three-loop argument](../three-loop-cm.md).

The stronger standalone allocation \(3A^m_{ij}>(v_i+v_j)/2\) remains unresolved here on the strips \(2\le\min(i,j)\le63\). This optional pairwise question is unnecessary for the completed theorem for \(F\): that proof retains the compensating terms in the full cyclic expression. Its coefficient definition and normalization remain those in [effective-series.md](effective-series.md).

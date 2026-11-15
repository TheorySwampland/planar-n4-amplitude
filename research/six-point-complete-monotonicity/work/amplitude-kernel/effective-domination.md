# Uniform interior coefficient domination

Date: 2026-11-15. This note supplies the uniform interior part of [the completed coefficient theorem](effective-cm.md), using the exact criterion in [effective-series.md](effective-series.md). It proves the infinite-index result

\[
\boxed{e_{ijk}>0\qquad\text{whenever }i,j,k\ge5.}
\]

No finite coefficient scan or large-index asymptotic assumption enters the argument. The slabs with at least one index in \(\{0,1,2,3,4\}\) are proved by the companion arguments listed below. This interior lemma is one input to complete monotonicity of \(-C_{\rm eff}\) and [the full three-loop amplitude theorem](../three-loop-cm.md). The derivation has not been independently reviewed.

## Notation

The starting identity is

\[
16e_{ijk}=\sum_{\{p,q\}}(A^W_{pq}+3A^m_{pq})-E_{ijk}-D_{ijk},
\qquad E=B-D.
\]

The sum is over the three pairs of positions \((i,j),(j,k),(k,i)\), counting multiplicities when indices coincide. Write

\[
h_i=H_i,\qquad a_i=\frac1{i+1},\qquad
\delta_i=\zeta_2-H_i^{(2)},\qquad c_i=H_i^{(3)},
\]

\[
\xi_i=c_i-\sum_{r=1}^i\frac{H_{r-1}}{r^2}-h_i\delta_i.
\]

[The elementary grouping](effective-elementary.md) proves

\[
0\le\xi_i\le a_i,\qquad
0<\delta_i\le a_i+a_i^2,
\qquad
\xi_{i+1}=\xi_i+2a_i^3-a_i\delta_i.
\]

Ordinary powers such as \(h_i^3\) are distinct from the harmonic sum \(c_i\).

## Physical pair bound

Put \(I=i+1,J=j+1\), and let

\[
U_N=\sum_{r=1}^N\frac{H_r^{(2)}}r
=\zeta_2H_N-H_N^{(3)}+\xi_N.
\]

The positive physical weight obeys

\[
\frac{\mathcal W(a,b)}{1-ab}
\ge\log a\log b+\zeta_2-\operatorname{Li}_2(a)-\operatorname{Li}_2(b).
\]

Indeed, \(\mathcal W\ge0\), while subtracting the right side from \(\mathcal W\) gives \(\operatorname{Li}_2(ab)\ge0\). Integrating this inequality against the positive row and column weights defining \(A^W\) gives

\[
\begin{aligned}
A^W_{ij}\ge{}&\frac12H_IH_J(H_I+H_J)
+\frac32\bigl(H_IH_J^{(2)}+H_JH_I^{(2)}\bigr)\\
&-\zeta_2(H_I+H_J)+U_I+U_J.
\end{aligned}
\tag{1}
\]

For example, the required elementary integrals are

\[
I\int_0^1(1-a)^{I-1}\log a\,da=-H_I,
\qquad
I\int_0^1(1-a)^{I-1}\operatorname{Li}_2(a)\,da
=\zeta_2-H_I^{(2)},
\]

\[
\int_0^1\frac{1-(1-b)^J}{b}\log b\,db
=-\frac12(H_J^2+H_J^{(2)}),
\]

\[
\int_0^1\frac{1-(1-b)^J}{b}\operatorname{Li}_2(b)\,db
=\zeta_2H_J-U_J.
\]

Thus (1) is a direct parameter inequality, including its finite harmonic terms.

## Mellin pair bound with retained variance

Define

\[
J_{ij}=\frac12\sum_{n=0}^j\frac{(h_i-H_n)^2}{n+1}
+\frac12\sum_{n=0}^i\frac{(h_j-H_n)^2}{n+1},
\qquad
S_i=\sum_{n=0}^i\frac{\delta_n}{n+1}
=2c_i-\xi_i+a_i\delta_i.
\]

For all \(i,j\ge1\), the retained-variance estimate in [the pair-moment note](effective-pair.md) gives

\[
A^m_{ij}\ge J_{ij}+R_{ij},
\tag{2}
\]

\[
\begin{aligned}
R_{ij}={}&\frac12\left[S_i+S_j
+\delta_i(H_{j+1}-1)+\delta_j(H_{i+1}-1)\right]\\
&-\zeta_2\left[\frac{j}{i(j+1)}+\frac{i}{j(i+1)}\right].
\end{aligned}
\]

For completeness, this estimate does not assume positivity of each normalized beta summand. Write \(w_l=\mathrm B(l+1,i+1)\mathrm B(l+1,j+1)\). The exact normalized Mellin formula is

\[
g^m_{ij}=\sum_{l\ge0}w_l
\left[\frac12(h_i-h_j)^2+\frac12(\delta_i+\delta_j)-H_l^{(2)}\right].
\]

For \(i,j\ge1\),

\[
\sum_{l\ge1}w_l\le\frac{w_0}{ij},\qquad
w_0=\frac1{(i+1)(j+1)}.
\]

The first inequality follows by integrating
\(xy/(1-xy)\le xy/[(1-x)(1-y)]\) against \((1-x)^i(1-y)^j\). Keeping the \(l=0\) term and bounding the negative part of the remaining terms by \(-\zeta_2\) proves

\[
g^m_{ij}\ge\frac1{(i+1)(j+1)}
\left[\frac12(h_i-h_j)^2+\frac12(\delta_i+\delta_j)-\frac{\zeta_2}{ij}\right].
\]

The axis is retained before summing:

\[
g^m_{i0}=\frac12\delta_i(h_i^2+\zeta_2)
+\frac12(\zeta_4-H_i^{(4)}),
\qquad
(i+1)g^m_{i0}\ge\frac12(h_i^2+\zeta_2).
\]

Summing these bounds over rows and columns gives exactly (2).

The finite harmonic identity

\[
\begin{aligned}
\sum_{n=0}^j\frac{(h_i-H_n)^2}{n+1}
={}&h_i^2h_j-h_ih_j^2+\frac13h_j^3
+a_j(h_i-h_j)^2+\zeta_2h_i\\
&+(h_j-h_i)\delta_j-\frac43c_j+\xi_j
\end{aligned}
\]

is useful because all standalone \(c_i\) terms cancel when (1) and three times (2) are combined. Dropping the variance correction \(R\) would lose this cancellation.

## Exact harmonic lower gap

Let \(\mathcal L_{ijk}\) denote the sum of the lower bounds (1) and \(3\times(2)\), minus the exact elementary coefficient \(E_{ijk}\). Set

\[
T_{ij}=\frac{j}{i(j+1)}+\frac{i}{j(i+1)}
=\frac{a_i(1-a_j)}{1-a_i}+\frac{a_j(1-a_i)}{1-a_j}.
\]

For \(i,j,k\ge1\), straightforward finite algebra gives

\[
\begin{aligned}
\mathcal L_{ijk}={}&3h_ih_jh_k+3\zeta_2\sum_i h_i+\sum_i\xi_i
-3\zeta_2\sum_{\{i,j\}}T_{ij}\\
&+\sum_{\rm cyc}a_i(-2h_ih_j-2h_ih_k+4h_jh_k)\\
&+\sum_{\rm cyc}a_i^2(-4h_i+2h_j+2h_k)
+\sum_{\{i,j\}}a_ia_j(h_i+h_j)\\
&+2\sum_{\{i,j\}}a_ia_j(a_i+a_j)-2\sum_i a_i^3\\
&+\sum_{\rm cyc}\delta_i
\left[-2a_j-2a_k+4h_i-2h_j-2h_k-3\right].
\end{aligned}
\tag{3}
\]

All sums over a single index in this display run over the three positions. Consequently

\[
16e_{ijk}\ge\mathcal L_{ijk}-D_{ijk}.
\]

The exact algebraic regrouping is reproduced by [effective-domination.py](effective-domination.py). This is an identity check with formal variables, not a finite-index sign scan.

## Uniform interior estimate

Suppose \(i,j,k\ge N\ge1\), and abbreviate

\[
a=\frac1{N+1},\qquad d=a+a^2,
\qquad x=h_i,\ y=h_j,\ z=h_k.
\]

Then \(a_i\le a\), \(\delta_i\le d\), and \(T_{ij}\le2/N\). Discard only the explicitly positive terms in (3). The term quadratic in the harmonic numbers satisfies

\[
\sum_{\rm cyc}a_i(-2h_ih_j-2h_ih_k+4h_jh_k)
\ge-4a(xy+yz+zx).
\]

The other terms give

\[
\begin{aligned}
\mathcal L_{ijk}\ge{}&3xyz-4a(xy+yz+zx)
+(3\zeta_2-4d-4a^2)(x+y+z)\\
&-\frac{18\zeta_2}{N}-6a^3-3(3+4a)d.
\end{aligned}
\]

[The scalar-hexagon bound](effective-hexagon-bound.md) implies

\[
D_{ijk}\le2\zeta_2+\zeta_2(x+y+z)+(xy+yz+zx)+xyz.
\]

Its sharper version uses \(H_{i-1},H_{j-1},H_{k-1}\); the weaker form above suffices here. Combining the bounds gives

\[
\begin{aligned}
16e_{ijk}\ge{}&2xyz-(1+4a)(xy+yz+zx)
+(2\zeta_2-4d-4a^2)(x+y+z)\\
&-2\zeta_2-\frac{18\zeta_2}{N}-6a^3-3(3+4a)d.
\end{aligned}
\tag{4}
\]

Choose \(N=5\). Then \(a=1/6\), \(d=7/36\), and (4) becomes

\[
16e_{ijk}\ge Q(x,y,z)
=2xyz-\frac53(xy+yz+zx)
+\left(2\zeta_2-\frac89\right)(x+y+z)
-\frac{28}5\zeta_2-\frac{13}6.
\]

Here \(x,y,z\ge H_5=137/60=:h\). The derivative

\[
Q_x=2yz-\frac53(y+z)+2\zeta_2-\frac89
\]

increases in \(y,z\ge h\), because \(2h-5/3>0\), and its minimum is

\[
Q_x(h,h,h)=\frac{3469}{1800}+2\zeta_2>0.
\]

The same applies to \(Q_y,Q_z\). Therefore

\[
16e_{ijk}\ge Q(h,h,h)
=\frac{81}{10}\zeta_2-\frac{1135597}{108000}
>\frac{176603}{108000}>0,
\]

using the elementary bound \(\zeta_2>3/2\). This completes the uniform interior proof.

## Boundary completion

The proof retains full cyclic compensation and controls three arbitrarily large, arbitrarily unequal indices. The exact lower gap (3) also supplies the proofs for [one small positive index](effective-small-strip.md) and [two small positive indices](effective-small-pair.md), where the fixed harmonic shifts and tails are retained. Exact Mellin axis compensation handles [the zero slab](effective-zero-slab.md) and [the four fixed zero-containing pairs](../effective-pair-family.md); [the edge theorem](effective-edge.md) handles two zero indices. Thirty exact finite certificates close the complement. [effective-cm.md](effective-cm.md) assembles these disjoint regions into the complete all-index theorem.

# Effective-counterterm coefficient reduction

Research date: 2026-11-15. This note gives the exact arithmetic coefficient criterion for complete monotonicity of \(F=-C_{\rm eff}\) on the unit cube. [The completed theorem](effective-cm.md) proves the inequality for every index using uniform analytic bounds and thirty exact finite certificates. The formulas and implementation below supply that proof's exact coefficients; the derivation awaits independent review.

Use the exact definitions in [amplitude-kernel.md](../amplitude-kernel.md): \(C_{\rm eff}=C+C_{\rm b}+C_{\rm R}\), \(G=I_W+3I_m\), and the original coupling convention. Put

\[
z=1-u,\qquad y=1-v,\qquad t=1-w,
\qquad
F=\sum_{i,j,k\ge0}e_{ijk}z^iy^jt^k.
\]

All singularities at \(u=1\), \(v=1\), or \(w=1\) in the displayed counterterm formulas are removable. The functions are holomorphic in a neighborhood of the closed reference point \((1,1,1)\), and their integral or HPL representations give convergence in the polydisk \(|z|,|y|,|t|<1\). Thus

\[
F\text{ is CM on }(0,1)^3
\quad\Longleftrightarrow\quad
e_{ijk}\ge0\text{ for every }i,j,k.
\]

The forward implication follows by continuity of the signed derivatives at \((1,1,1)\); the reverse implication follows by termwise differentiation of the convergent nonnegative power series. The proved cube statement implies the desired property on \(S\). The distinction between these domains still matters: a hypothetical negative coefficient at this reference point would refute only the cube extension, because \((1,1,1)\notin S\).

## Pairwise contribution

Write

\[
G(1-z,1-y)=\sum_{m,n\ge0}g_{mn}z^my^n.
\]

The proved CM property of \(G\) implies \(g_{mn}\ge0\). The exact expression

\[
-16C_{\rm R}=\sum_{\rm cyc}
\left[\frac{(1-u)(-G_u)+G}{vw}
+\frac{(1-v)(-G_v)+G}{uw}\right]
\]

gives a particularly simple coefficient structure. Define

\[
A_{ij}=(i+1)\sum_{n=0}^jg_{in}
+(j+1)\sum_{m=0}^ig_{mj}.
\]

Then

\[
[z^iy^jt^k](-16C_{\rm R})=A_{ij}+A_{jk}+A_{ki}.
\]

This follows because \((1-u)(-G_u)+G=zG_z+G\) multiplies each \(z^i\) coefficient by \(i+1\), while \((vw)^{-1}\) takes a cumulative sum in \(y\) and has coefficient 1 at every order in \(t\). No numerical evaluation of \(G\) enters this relation.

## Elementary and boundary coefficient

Use \(H_n^{(p)}=\sum_{r=1}^nr^{-p}\), \(H_n=H_n^{(1)}\), with zero value at \(n=0\). Define

\[
f_{jk}=\zeta_2+\frac12(H_j-H_k)^2
-\frac12(H_j^{(2)}+H_k^{(2)}),
\]

\[
v_i=\sum_{n=1}^{i+1}
\left[\frac4{n^3}+\frac{4H_{n-1}}{n^2}
+\frac{2H_{n-1}^{(2)}+3H_{n-1}^2+\zeta_2}{n}\right].
\]

The first expression is the Taylor coefficient at \((1,1)\) of
\([\frac12\log^2(v/w)+\zeta_2]/(vw)\), obtained from its positive Laplace representation in [amplitude-counterterm.md](../amplitude-counterterm.md). The second is the coefficient of the univariate function \(V\) in that note. Explicitly, the coefficient of \(z^n\) in its numerator is

\[
\frac4{n^3}+\frac{4H_{n-1}}{n^2}
+\frac{2H_{n-1}^{(2)}+3H_{n-1}^2+\zeta_2}{n},
\]

and division by \(z(1-z)\) takes the displayed cumulative sum.

Let

\[
\Phi_6(1-z,1-y,1-t)=\sum_{a,b,c\ge0}\phi_{abc}z^ay^bt^c,
\qquad
P_{ijk}=\sum_{a=0}^i\sum_{b=0}^j\sum_{c=0}^k\phi_{abc},
\]

and set a cumulative sum with any negative index to zero. The scalar term in \(16C\) has coefficient

\[
D_{ijk}=-2P_{ijk}+P_{i-1,j,k}+P_{i,j-1,k}+P_{i,j,k-1}.
\]

The factor \(-2+z+y+t\) is \(\epsilon\) at this reference point. Its sign cannot be discarded: although \(\epsilon\Phi_6/(uvw)\) is CM on \(S\), it is not a nonnegative function near \((1,1,1)\).

The exact line identity

\[
[t^i]\bigl(\Phi_6(1,1,1-t)-\zeta_2\ell(1-t)\bigr)
=\frac{\zeta_2-H_i^{(2)}}{i+1}
\]

then gives the complete coefficient of the subtracted \(C+C_{\rm b}\):

\[
\begin{aligned}
B_{ijk}:={}&[z^iy^jt^k]16(C+C_{\rm b})\\
={}&\sum_{\rm cyc(i,j,k)}
\left[\left(H_{i+1}+\frac3{i+1}\right)f_{jk}
+v_i+\frac{3(\zeta_2-H_i^{(2)})}{i+1}\right]+D_{ijk}.
\end{aligned}
\]

Consequently the exact cube-CM criterion is

\[
\boxed{16e_{ijk}=A_{ij}+A_{jk}+A_{ki}-B_{ijk}\ \ge0
\qquad\text{for all }i,j,k\ge0.}
\]

This formula retains every normalization and scalar-hexagon contribution. Positivity of \(g_{mn}\), \(f_{jk}\), and \(v_i\) separately does not prove the inequality; [the completed proof](effective-cm.md) establishes strict positivity of their full combination for every index.

## Finite scalar-hexagon recurrence

All \(\phi_{ijk}\) can be calculated exactly without a multidimensional quadrature. Divide the established equation \(\mathscr D_1\Phi_6=\Omega^{(1)}\) by \(w\), then expand at \((1,1,1)\). With \(n=i+j+k\),

\[
(n+1)\phi_{ijk}=(i+k)\phi_{i-1,j,k}+(j+k)\phi_{i,j-1,k}-q_{ijk}.
\]

Negative-index coefficients vanish. Here \(q\) is the coefficient array of \(\Omega^{(1)}/w\), where

\[
\Omega^{(1)}=L(z)L(y)+\operatorname{Li}_2(z)
+\operatorname{Li}_2(y)+\operatorname{Li}_2(t)-2\zeta_2,
\qquad L(z)=-\log(1-z).
\]

Thus \(q_{00k}=H_k^{(2)}-2\zeta_2\), \(q_{i0k}=1/i^2\) for \(i>0\), \(q_{0jk}=1/j^2\) for \(j>0\), and \(q_{ijk}=1/(ij)\) for \(i,j>0\). In particular \(\phi_{00k}=(2\zeta_2-H_k^{(2)})/(k+1)\), and each \(\phi_{ijk}\) is a rational linear combination of \(\zeta_2\) and 1. The recurrence is triangular and follows directly from the full differential equation; it is not a fitted expansion.

## Moment formula for the physical part of G

For \(a,b\in(0,1)\), put

\[
\mathcal W(a,b)=\log a\log b+\zeta_2
-\operatorname{Li}_2(a)-\operatorname{Li}_2(b)+\operatorname{Li}_2(ab).
\]

The substitution from the positive rung variables to the unit square gives

\[
I_W(1-z,1-y)=\int_0^1\!\int_0^1
\frac{\mathcal W(a,b)}{(1-ab)[1-z(1-a)][1-y(1-b)]}\,da\,db.
\]

Hence \(g^W_{ij}\) is a positive unit-square moment with weight \((1-a)^i(1-b)^j\). It also has a finite harmonic formula. Define

\[
T_{ab}=\int_0^1\!\int_0^1
\frac{x^{a-1}y^{b-1}\mathcal W(x,y)}{1-xy}\,dx\,dy,
\qquad a,b\in\mathbb Z_{\ge1}.
\]

Then

\[
g^W_{ij}=\sum_{r=0}^i\sum_{s=0}^j
(-1)^{r+s}{i\choose r}{j\choose s}T_{r+1,s+1}.
\]

The symmetric moments \(T_{ab}=T_{ba}\) are explicitly

\[
T_{aa}=\frac74\zeta_4-
\sum_{p=1}^{a-1}\left[\frac1{p^4}
+\frac{\zeta_2-H_p^{(2)}}{p^2}\right],
\]

and, for \(a=b+d\), \(d>0\),

\[
\begin{aligned}
T_{b+d,b}={}&\frac1{d^2}
\left[\zeta_2+\frac12(H_d^2-H_d^{(2)})-\frac{H_d}{d}\right]\\
&-\sum_{p=1}^{b-1}\left[
\frac1{p^2(p+d)^2}
+\frac{H_{p+d}-H_p}{p(p+d)d}\right].
\end{aligned}
\]

For a short derivation, expand \((1-xy)^{-1}\). The double monomial moment of \(\mathcal W\), before that geometric sum, is

\[
\int_0^1\!\int_0^1x^{a-1}y^{b-1}\mathcal W(x,y)\,dx\,dy
=\frac1{a^2b^2}+\frac{H_b-H_a}{ab(b-a)}
\quad(a\ne b),
\]

and equals \(a^{-4}+(\zeta_2-H_a^{(2)})/a^2\) when \(a=b\). Partial fractions in the resulting one-dimensional sum yield the displayed \(T\) formulas. The diagonal initial value follows from \(\zeta(2,2)=3\zeta_4/4\). Thus every \(g^W_{ij}\) is a rational linear combination of \(\zeta_4,\zeta_2,1\), despite the cancellations in this finite formula.

## Moment formula for the Mellin part of G

The positive Schwinger representation from the kernel note gives an alternative compact coefficient integral. Set \(x=q\alpha\), \(y=q\beta\), \(t=q(1-\alpha-\beta)\), and integrate \(q\). For the Mellin generator,

\[
g^s_{ij}={i+j\choose i}
\int_{\alpha,\beta\ge0,\,\alpha+\beta\le1}
\alpha^i\beta^j(1-\alpha)^{s-1}(1-\beta)^{-s-1}
\,d\alpha\,d\beta.
\]

Therefore

\[
g^m_{ij}=\frac12{i+j\choose i}
\int_{\alpha+\beta\le1}
\frac{\alpha^i\beta^j}{(1-\alpha)(1-\beta)}
\log^2\frac{1-\alpha}{1-\beta}\,d\alpha\,d\beta\ge0.
\]

A finite arithmetic form follows directly from \(I_m=N/(1-u-v)\). Let \(n_{rs}=[z^ry^s]N(1-z,1-y)\). Then

\[
g^m_{ij}=-\sum_{r=0}^i\sum_{s=0}^j
{i+j-r-s\choose i-r}\,n_{rs}.
\]

All \(n_{rs}\) are explicit finite harmonic expressions. The univariate coefficient needed is

\[
[z^n]A_4(1-z)=\frac{H_n^3+3H_nH_n^{(2)}+2H_n^{(3)}}{6n}
\quad(n\ge1),
\]

and powers of \(L(y)-L(z)\) are obtained by finite convolution, using \([z^n]L(z)^p=p!\left[{n\atop p}\right]/n!\), with unsigned Stirling numbers of the first kind. Finally \(g_{ij}=g^W_{ij}+3g^m_{ij}\). This makes every coefficient \(e_{ijk}\) a rational linear combination of \(\zeta_4,\zeta_2,1\).

## Exact calculation and completed inequality

[effective_series.py](effective_series.py) implements these formulas using only exact rational arithmetic and the three symbolic basis elements \(\zeta_4,\zeta_2,1\). Run, for example,

```sh
uv run research/six-point-complete-monotonicity/work/amplitude-kernel/effective_series.py --index 0,0,0 --index 1,0,0
```

It returns

\[
e_{000}=\frac{21}{8}\zeta_4-\frac54\zeta_2-\frac34,
\qquad
e_{100}=\frac{35}{8}\zeta_4-\frac32\zeta_2-\frac{55}{32}.
\]

Both are positive, agreeing with the separately obtained reference-point formulas. No broad coefficient scan is part of this derivation, and no finite collection of positive coefficients is taken as proof of the infinite inequality.

The inequality \(A_{ij}+A_{jk}+A_{ki}>B_{ijk}\) is now proved for arbitrary nonnegative indices. The positive compact moment formulas retain the physical and Mellin compensation, while the finite harmonic formulas make each individual coefficient exact and reproducible. [effective-cm.md](effective-cm.md) records the exhaustive analytic partition and the thirty exact finite certificates. Together with the established integral term, this gives all three-variable derivative signs used in [the full three-loop theorem](../three-loop-cm.md).

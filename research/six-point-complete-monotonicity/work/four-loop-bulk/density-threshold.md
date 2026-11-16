# Positive threshold coefficient for every transverse pair

Research date: 2026-11-15. For every fixed $i,j\ge1$, the actual four-loop density has a strictly positive leading coefficient at $r\to1$:

\[
\boxed{
\mathcal W_{ij}(r)=\kappa_{ij}\log^4\frac r{1-r}
+O_{ij}\!\left(\log^3\frac r{1-r}\right),\qquad \kappa_{ij}>0.
}
\tag{1}
\]

The coefficient is an explicit positive scalar-hexagon cut moment. In particular, $c_{ijk}>0$ for all sufficiently large $k$ at each fixed transverse pair. Neither the threshold nor the remainder bound is uniform in $i,j$, and no finite set of remaining triples is identified. This is not a proof of the full bulk theorem. The derivation awaits independent review.

## Exact residue projection

Work near $u=v=1$ on the branch $u+v>1$ and let $w\to0$. The leading logarithmic derivatives of the parity letters are

\[
y_u\sim\frac{1-v}{u},\qquad
y_v\sim\frac{1-u}{v},\qquad
y_w\sim\frac{(u+v-1)^2}{w(1-u)(1-v)}.
\]

Thus the constant residue is $R_w=M_w-M_{y_w}$. Applying it to the physical amplitude projection gives

\[
\begin{aligned}
\frac{R_w^5}{5!}\mathcal E^{(4)}
&=-\frac{G_{3,9}}{128}-\frac{3G_{3,12}}{64}+\frac{G_{3,13}}{128},\\
\frac{R_w^6}{6!}\mathcal E^{(4)}
&=-\frac{G_{2,2}+G_{2,4}+7G_{2,6}}{768},\\
\frac{R_w^7}{7!}\mathcal E^{(4)}&=-\frac{G_{1,3}}{768},\\
\frac{R_w^8}{8!}\mathcal E^{(4)}&=\frac1{6144}.
\end{aligned}
\tag{2}
\]

These are finite rational contractions of the unchanged authoritative coproduct system. The exact output and source hash are in [density-threshold.json](density-threshold.json); [density-threshold.py](density-threshold.py) reproduces the extraction. The extraction was performed once inline before this executable was preserved; no coefficient scan or repeated certificate calculation was used.

Taking the constant logarithmic part of $R_w^m\mathcal E^{(4)}/m!$ selects the coefficient of $\log^m w$. The weight-two functions in (2) are univariate. The function $G_{3,12}$ is univariate in $w$, while

\[
G_{3,9}=2\zeta_2\ell_w+\frac{\ell_w^3}{6}
+\frac{\ell_w(\ell_u-\ell_v)^2}{2},\qquad \ell_u=-\log u,
\]

has zero constant logarithmic part at $w=0$. Therefore every mixed transverse coefficient of the powers $\log^6w,\log^7w,\log^8w$ vanishes. The mixed coefficient of $\log^5w$ is $1/128$ times the finite part of $G_{3,13}=\sqrt\Delta\,\Phi_6$.

## Positive scalar cut moment

Set $x=1-u$, $y=1-v$, $R=1-x-y=u+v-1$, and

\[
L_x=-\log(1-x),\quad L_y=-\log(1-y),\quad
Z=\zeta_2-\operatorname{Li}_2(x)-\operatorname{Li}_2(y),
\quad T=Z-L_xL_y.
\]

The scalar hexagon has the small-$w$ expansion

\[
\sqrt\Delta\,\Phi_6=-T\log w+\Psi(x,y)+O(w\log^M w).
\tag{3}
\]

Its logarithmic coefficient has the positive integral

\[
\boxed{
A(x,y):=\frac{T}{R}
=\int_{a,b>0}\frac{da\,db}
{(a+b+ab)[1+(1-x)a][1+(1-y)b]}.
}
\tag{4}
\]

This follows either by taking the coefficient of $-\log w$ in the established scalar kernel $k(q,w)$ or from its $w=0$ residue. It is the distinguished-channel scalar cut at zero cut parameter. The apparent pole at $R=0$ is removable; the positive integral fixes its continuation.

Write $A(x,y)=\sum a_{mn}x^my^n$. Expanding the two denominators about $x=y=0$ gives

\[
a_{mn}=\int_{a,b>0}
\frac{a^m b^n\,da\,db}
{(a+b+ab)(1+a)^{m+1}(1+b)^{n+1}}>0
\qquad(m,n\ge0).
\tag{5}
\]

Local domination follows from $a/(1+a),b/(1+b)<1$ and finiteness of the zero moment.

## Mixed finite part

The scalar-hexagon coproduct, with the asymptotic parity letters above, gives

\[
d\Psi=-Z(d\log u+d\log v)+2T\,d\log R
+\log u\log v[d\log(1-u)+d\log(1-v)].
\]

Equivalently,

\[
\Psi_x=\frac Z{1-x}-2A+\frac{L_xL_y}{x}.
\]

Differentiate in $y$, interchange $x,y$, and average the two equal expressions. The elementary terms cancel exactly, leaving

\[
\boxed{\Psi_{xy}=-(A_x+A_y).}
\tag{6}
\]

An additive integration constant has no effect on this identity. Hence, for $i,j\ge1$,

\[
[x^iy^j]\Psi
=-\frac{i a_{i,j-1}+j a_{i-1,j}}{ij}<0.
\tag{7}
\]

## Density and moment conclusion

For the upper-minus-lower cut in $t=1-w$, the logarithms of negative $w$ occur in the order $\log|w|-i\pi$ minus $\log|w|+i\pi$. Put $B=\log[r/(1-r)]=-\log|w|$. The normalized discontinuity of $\log^5w$ therefore has leading term $-5B^4$. Equations (2) and (7) give

\[
\boxed{
\kappa_{ij}=\frac5{128ij}
\left(i a_{i,j-1}+j a_{i-1,j}\right)>0.
}
\tag{8}
\]

For example,

\[
\kappa_{11}=\frac{5(\zeta_2-1)}{64},\qquad
\kappa_{22}=\frac{5(12\zeta_2-19)}{512},
\]

agreeing with the independently derived endpoint expressions used in the two completed global density proofs. No new numerical check is needed for (8).

For each fixed pair, the exact finite HPL density has a convergent endpoint power-log expansion. Terms with a positive power of $1-r$ are exponentially small in $B$, and the remaining logarithms have degree at most three after subtracting (8). This proves (1).

The moment formula then gives the sharper asymptotic

\[
\boxed{
c_{ijk}=\frac{\kappa_{ij}}k\log^4k
+O_{ij}\!\left(\frac{\log^3k}{k}\right)
\qquad(k\to\infty).
}
\tag{9}
\]

One may obtain (9) by differentiating the beta integral: the fourth moment of $-\log(1-r)$ against $r^{k-1}$ is $k^{-1}[H_k^4+6H_k^2H_k^{(2)}+3(H_k^{(2)})^2+8H_kH_k^{(3)}+6H_k^{(4)}]$. Replacing $-\log(1-r)$ by $B$ changes only lower asymptotic orders. The compact part of the density contributes exponentially small terms. Thus each fixed pair has an eventual positive tail.

Together with the [positive $r\to0$ coefficient](density-endpoint-tensor.md), this proves that every fixed-pair density is positive near both endpoints. Its sign in the middle, a uniform endpoint cutoff, and the finite initial moments for arbitrary pairs remain open. The [upper-primitive lemma](upper-density.md) is available once a quantitative negative-mass budget is supplied.

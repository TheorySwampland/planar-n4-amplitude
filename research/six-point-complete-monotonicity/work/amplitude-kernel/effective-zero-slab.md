# Effective-counterterm zero slab

Research date: 2026-11-15. With the exact coefficient convention of [effective-series.md](effective-series.md),

\[
\boxed{e_{0jk}>0\qquad(j,k\ge5).}
\]

The same holds for any permutation of the indices. This infinite index family is one part of the [completed coefficient theorem proving CM of \(-C_{\rm eff}\) on the unit cube](effective-cm.md), which supplies the bulk step in [the full three-loop theorem](../three-loop-cm.md). The proof below uses the uniform moment bounds in [effective-pair.md](effective-pair.md), and no finite coefficient scan. The new derivations have not been independently reviewed.

## Scalar contribution

The scalar-hexagon moments \(\phi_{ijk}\) are nonnegative. At a zero first index,

\[
D_{0jk}=-2P_{0jk}+P_{0,j-1,k}+P_{0,j,k-1}\le0.
\]

Thus \(-D_{0jk}\) can be dropped in a lower bound. This fact is exact and valid for every \(j,k\ge0\); it does not replace \(D\) by a guessed boundary value.

## Pair contribution

Put

\[
y=H_j,\quad z=H_k,\quad b=\frac1{j+1},\quad c=\frac1{k+1},\quad q=\zeta_2,
\]

\[
d=\zeta_2-H_j^{(2)},\quad e=\zeta_2-H_k^{(2)},\qquad
T=\frac{k}{j(k+1)}+\frac{j}{k(j+1)}.
\]

The strong axis compensation proved in the pair note gives

\[
3A^m_{0j}+3A^m_{0k}
\ge\frac{v_j+v_k}{2}+\frac32(y^2+z^2)+3q+6.
\]

For the remaining pair, combine its exact Jensen identity with the retained-variance correction, then subtract \((v_j+v_k)/2\). The result is the lower bound

\[
\begin{aligned}
3A^m_{jk}-\frac{v_j+v_k}{2}\ge{}&
\frac32(b+c)(y-z)^2-\frac32(by^2+cz^2)
-2(b^2y+c^2z)-2(b^3+c^3)\\
&-\frac32q(b+c)-3qT\\
&+d(2y+\tfrac52b+\tfrac32c-\tfrac32)
+e(2z+\tfrac32b+\tfrac52c-\tfrac32).
\end{aligned}
\]

The only extra term dropped in this formula is
\(2\zeta_3-(\chi_j+\chi_k)/2\ge0\), using the positive tails \(\chi_i\le2\zeta_3\) defined in the pair note. In particular, the \((b+c)(y-z)^2\) term is retained: dropping it would lose control of highly unequal indices.

Set \(Y=y+b\), \(Z=z+c\), \(Q=q-d+b^2=H_{j+1}^{(2)}\), and \(R=q-e+c^2=H_{k+1}^{(2)}\). The positive physical measure gives

\[
A^W_{jk}\ge\frac12(YZ^2+ZY^2+YR+ZQ),
\]

\[
A^W_{0j}+A^W_{0k}
\ge\frac12(Y^2+Z^2+Q+R)+(1+q/2)(Y+Z).
\]

For the second formula, the \(\zeta_2qr\) portion of the physical weight is included exactly in the elementary lower bound: it contributes \(qY/2\) to \(A^W_{0j}\). The additional nonnegative physical portion of \(A^W_{jk}\) is simply discarded.

The subtraction other than \(v_j+v_k\) and \(D\) is explicitly

\[
2(y-z)^2+2(d+e)
+\frac{y+4b}{2}(z^2+q+e)
+\frac{z+4c}{2}(y^2+q+d)
+4+4q+3bd+3ce.
\]

Combining these displayed formulas cancels every cubic harmonic monomial. The complete remaining lower polynomial is

\[
\begin{aligned}
16e_{0jk}\ge{}&
(4-2b-2c)yz+(1+q/2)(y+z)+2
-q\left[\frac52(b+c)+3T\right]\\
&-2(b^3+c^3)+bc(b+c)+(b^2+c^2)
+bc(y+z)+by+cz+b+c\\
&-2b^2y-2c^2z+b^2z+c^2y\\
&+d(2y-z-4-b/2-c)
+e(2z-y-4-b-c/2).
\end{aligned}
\]

This is an algebraic consequence of the bounds, with all finite counterterms included. The quadratic compensation from the axis moments is essential to the displayed cancellation.

## Uniform sign

For \(j,k\ge5\),

\[
b,c\le\frac16,\qquad d,e\le\frac7{36},\qquad
T\le\frac25,\qquad y,z\ge2.
\]

The tail bound follows from
\(\zeta_2-H_j^{(2)}\le b+b^2\), by the integral test. Drop the explicitly positive rational terms. The negative cubic term is bounded below by \(-1/54\), and

\[
-2b^2y-2c^2z\ge-\frac1{18}(y+z).
\]

For the terms with \(d,e\), discard their positive \(2dy+2ez\) parts and use

\[
d(-z-4-b/2-c)+e(-y-4-b-c/2)
\ge-\frac7{36}\left(y+z+\frac{17}{2}\right).
\]

The full lower polynomial therefore obeys

\[
\boxed{16e_{0jk}\ge
\frac{10}{3}yz+\left(\frac q2+\frac34\right)(y+z)
-\frac{61q}{30}+\frac{71}{216}.}
\]

Its derivatives with respect to \(y,z\) are positive. Evaluate at \(y=z=2\), then use \(q<2\), to obtain

\[
16e_{0jk}>\frac{49}{3}-\frac1{15}+\frac{71}{216}>0.
\]

Every inequality holds uniformly in the two indices. This proves the stated zero slab, including arbitrarily asymmetric pairs.

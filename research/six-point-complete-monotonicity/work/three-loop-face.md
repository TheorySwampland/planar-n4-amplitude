# Three-loop face exploration

Status: the full mixed-derivative theorem for $-\mathcal E^{(3)}(u,v,1)$ remains unresolved. An exact bivariate representation and proofs for the first and second normal derivative families are available, each at every tangential derivative order. No counterexample to the face claim or to the original amplitude conjecture was obtained. The new derivations await independent review.

## Target and representation

Let

$$
F(x,y)=-\mathcal E^{(3)}(1-x,1-y,1),\qquad 0<x,y<1.
$$

The desired face statement is $\partial_x^i\partial_y^jF\ge0$ for every $i,j\ge1$. Positivity of the value is not requested on this face, which lies outside $P$.

Use the exact author coproduct system already retained in [system.json](three-loop-scan/system.json), including the noncosmic normalization and supplied values at $(1,1,1)$. On $w=1$, choose the analytic parity sheet $\sqrt\Delta=v-u$. The tangential logarithmic derivatives of the odd letters are

$$
\begin{aligned}
d\log y_u&=-d\log u-d\log(1-v)+2d\log(u-v),\\
d\log y_v&=d\log v+d\log(1-u)-2d\log(u-v),\\
d\log y_w&=-d\log(1-u)+d\log(1-v).
\end{aligned}
$$

The apparent $u-v$ singularity disappears under the radial Euler derivative $D=x\partial_x+y\partial_y$:

$$
\boxed{
DG=G^{1-u}+G^{1-v}
-\frac{x}{1-x}G^u-\frac{y}{1-y}G^v
+\frac1{1-x}G^{y_u}-\frac1{1-y}G^{y_v}.
}
$$

Every coproduct function on the right has lower weight. Integration along $(x,y)\mapsto(tx,ty)$ therefore constructs a finite sum of iterated integrals with kernels

$$
\omega_0=\frac{dt}{t},\qquad
\omega_1=\frac{x\,dt}{1-tx},\qquad
\omega_2=\frac{y\,dt}{1-ty}.
$$

For a word $w$, let $G_w(x,y)$ denote the corresponding ordered iterated integral from $t=0$ to $1$. These kernels give nonnegative Taylor coefficients on the bidisk $|x|,|y|<1$. The zero-letter operator is applied only to functions with zero constant term, as checked in the exact recurrence.

[derive.py](three-loop-face/derive.py) reconstructs all required weights and writes [radial.json](three-loop-face/radial.json). The amplitude has 343 word terms, of which 262 involve both colors. The mixed sector has 64 negative raw word coefficients; raw coefficient signs therefore do not provide the proof. Its pure-color restriction agrees exactly with the existing line HPL expression, and its word coefficients are exactly symmetric under $1\leftrightarrow2$.

## New boundary theorem

The [first-normal-derivative proof](three-loop-face/strip-proof.md) establishes

$$
\boxed{
(-1)^{i+1}\partial_u^i\partial_v[-\mathcal E^{(3)}](u,1,1)>0
\qquad(i\ge0,\ 0<u<1).
}
$$

The proof extracts $[y]F=C(x)/x+B(x)$ exactly and bounds its few negative HPL terms by convergent endpoint values. It supplies a finite analytic certificate for every derivative order, extending the previously proved pure-line information. It controls the first normal derivative only, not the whole face.

The [second-normal-derivative proof](three-loop-face/normal-family.md) now also establishes

\[
(-1)^{i+2}\partial_u^i\partial_v^2[-\mathcal E^{(3)}](u,1,1)>0
\qquad(i\ge0,\ 0<u<1).
\]

It uses an exact polynomial-times-HPL restriction, positive coefficient inequalities, and a finite initial certificate followed by an analytic infinite-tail bound. The same calculation derives a recurrence valid at every normal order. Its principal generating function reduces to 53 tensor products of ordinary HPLs, but positivity of that expression and uniform control of the lower-polynomial remainder remain open. This reduction avoids treating individual normal orders as a proof of the full face.

## Exact finite diagnostic

If $c_w(i,j)=[x^iy^j]G_w$, then for $i+j>0$,

$$
\begin{aligned}
c_{0w}(i,j)&=\frac{c_w(i,j)}{i+j},\\
c_{1w}(i,j)&=\frac1{i+j}\sum_{r=0}^{i-1}c_w(r,j),\\
c_{2w}(i,j)&=\frac1{i+j}\sum_{s=0}^{j-1}c_w(i,s).
\end{aligned}
$$

The empty word has coefficient one at $(0,0)$ and zero elsewhere. Thus every coefficient is obtained by exact rational arithmetic, and the amplitude coefficients are polynomials in $\zeta_2$. [coefficient.py](three-loop-face/coefficient.py) evaluated the 276 mixed coefficients with total degree at most 24. All have positive rigorous rational zeta enclosures. For example,

$$
[x y]F=\frac{21}{10}\zeta_2^2,\qquad
[x y^2]F=\frac{21}{20}\zeta_2^2,
$$

$$
[x^2y^2]F=\frac{21}{40}\zeta_2^2-\frac{17}{96}\zeta_2+\frac{25}{768}>0.
$$

The [diagnostic record](three-loop-face/coefficient-diagnostic.json) concerns finitely many Taylor coefficients at $(1,1,1)$ only. It is not a proof of all coefficients, nor of derivative signs throughout the face.

## Ladder boundary obstruction

The complementary [ladder calculation](three-loop-face/ladder.md) gives an exact separable formula for a physical even-ladder component:

$$
\Omega^{(3)}_{uv}(u,v,1)
=\frac{A_2(u)A_2(v)-C_3(u)t_v-t_uC_3(v)}
{uv(1-u)(1-v)},
$$

where $t_u=-\log u$, $A_2=H_{01}+H_{11}$, and $C_3=H_{001}+H_{011}$, with HPL argument $1-u$. This expression tends to $-1$ at $(u,v)=(1,1)$ and is positive near the double origin. Thus a proof from signs of isolated even-ladder components cannot work; the amplitude's cyclic and lower-weight compensation is essential.

## Remaining gap

The ordinary colored-word extension of the earlier HPL domination rules does not certify the face. It fails already for the known-positive two-loop face mixed sector, so this failure diagnoses an inadequate inequality cone rather than a physical counterexample. The exploratory linear programs are retained in [search.py](three-loop-face/search.py) and [tail-search.py](three-loop-face/tail-search.py).

A useful added inequality is a convergent-tail bound: if a prefix contains every color occurring in a convergent tail $w$, then $G_{pw}\preceq G_w(1,1)G_p$ coefficientwise. One proves this by assigning each tail color degree to the innermost occurrence of that color in the prefix; every nested denominator becomes no larger. Together with the two-color harmonic inequality

$$
H_{111}(x)H_1(y)+H_1(x)H_{111}(y)
+\zeta_2H_1(x)H_1(y)
\succeq H_{11}(x)H_{11}(y),
$$

it enlarges the available cone. The latter inequality follows coefficientwise from

$$
\frac12(H_{i-1}-H_{j-1})^2
+\zeta_2-\frac12\bigl(H_{i-1}^{(2)}+H_{j-1}^{(2)}\bigr)\ge0.
$$

Even this larger finite cone did not close the full face calculation. The missing result is a coefficientwise domination involving the actual combination of two-color iterated integrals, or an alternative positive kernel for $\partial_u\partial_v[-\mathcal E^{(3)}](u,v,1)$. The exact radial representation, first two normal families, and uniform principal-part reduction isolate that remaining requirement without substituting a finite scan for the theorem.

If this entire face theorem and the bulk cube theorem for $\mathcal E^{(3)}_{uvw}$ are established, the [conditional value argument](three-loop-value.md) completes three-loop CM on the simplex: boundary transport gives every nonzero sign, and a cubic Taylor bound gives $-\mathcal E^{(3)}>779/1000$. Neither open mixed-derivative premise is assumed as an existing result.

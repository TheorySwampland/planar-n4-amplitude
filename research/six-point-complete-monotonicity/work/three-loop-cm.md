# Three-loop complete monotonicity

Research date: 2026-11-15. **The three-loop coefficient in the prescribed noncosmic BDS-like normalization is completely monotone with its loop sign on the full positive simplex.** This completes the fixed-loop argument through three loops. The all-loop proposition remains unresolved. The new research derivation has not been independently reviewed.

## Theorem

Use exactly the input convention

\[
\mathcal E=\exp\!\left[R_6-\frac{\gamma_K}{8}Y\right]
=1+\sum_{L\ge1}a^L\mathcal E^{(L)},
\qquad a=\frac{g_{\rm YM}^2N_c}{8\pi^2},
\]

with the conventional BDS remainder, its specified collinear constant, and the real Euclidean branch. No cosmic normalization factor is introduced. Define

\[
S=\{u,v,w>0:u+v+w<1\}.
\]

Then $\mathcal E^{(3)}$ is smooth on $S$, and

\[
\boxed{
(-1)^{3+i+j+k}\partial_u^i\partial_v^j\partial_w^k
\mathcal E^{(3)}(u,v,w)>0
\qquad(i,j,k\ge0,\ (u,v,w)\in S).
}
\]

For every nonzero multiindex, the same strict sign holds on the larger cube $(0,1)^3$. The value claim is deliberately restricted: $-\mathcal E^{(3)}(1,1,1)<0$, so full CM on that cube is not asserted. Since the problem's positive-twistor domain $P$ is contained in $S$, this proves its complete three-loop case.

## Full-support bulk derivative

The exact, source-normalized [amplitude regrouping](amplitude-kernel.md) gives

\[
\partial_u\partial_v\partial_w\mathcal E^{(3)}
=\mathcal I_\eta+F,\qquad F=-C_{\rm eff}.
\]

All finite rational, boundary, and lower-weight terms are retained in this identity. In particular, the enveloping indexed source terms are included; no representative modulo a bivariate function is substituted before differentiation.

Both summands have CM proofs on the cube:

* The physical-weight part of $\mathcal I_\eta$ has a pointwise CM kernel. Its combined second Mellin moment has a [positive Laplace density](amplitude-kernel/mellin-log.md), proved using exact integration by parts and variance bounds for positive mixtures of gamma distributions. Individual auxiliary moments have wrong derivative signs, so their compensation is kept in this representation.
* The [effective-counterterm theorem](amplitude-kernel/effective-cm.md) proves that every Taylor coefficient of $F(1-x,1-y,1-z)$ is strictly positive. Positive compact physical and Mellin moments, a uniform scalar-hexagon bound, and exact harmonic tail estimates cover the infinite index ranges. Thirty remaining coefficients have directed rational certificates, while the two-zero-index family has an analytic all-order proof. The full cyclic subtraction is included throughout.

Thus $G=\mathcal E^{(3)}_{uvw}$ is CM on $(0,1)^3$, with every signed derivative strictly positive. The local domination in the parameter representations, and the convergent counterterm series, justify differentiation at every fixed finite order.

## Boundary derivative

The [uniform face theorem](three-loop-face/face-uniform.md) proves

\[
(-1)^{i+j}\partial_u^i\partial_v^j[-\mathcal E^{(3)}](u,v,1)>0
\qquad(i,j\ge1,\ 0<u,v<1).
\]

Its covered-tail bound controls every sufficiently large pair of indices. The first normal family handles the boundary case where one index equals one. A directed-integer certificate treats precisely the remaining 7,185 pairs; no finite cutoff is substituted for the infinite statement. Permutation symmetry supplies each of the other faces.

The established [line theorem](three-loop-line.md) gives every nonzero pure derivative sign of $-\mathcal E^{(3)}(u,1,1)$, and likewise for the permuted lines. These face and line values retain the prescribed amplitude constant.

## Transport to the cube

Put $x=1-u$, $y=1-v$, $z=1-w$, and

\[
H(x,y,z)=-\mathcal E^{(3)}(1-x,1-y,1-z).
\]

The bulk result says $H_{xyz}=G(1-x,1-y,1-z)$ has nonnegative derivatives of every order, and in fact they are strictly positive. Hence every derivative of $H$ involving all three variables is positive.

For a derivative involving exactly two variables, integrate its third-variable derivative from the corresponding face. For example, for $p,q\ge1$,

\[
\partial_x^p\partial_y^qH(x,y,z)
=\partial_x^p\partial_y^qH(x,y,0)
+\int_0^z\partial_x^p\partial_y^q\partial_tH(x,y,t)\,dt>0.
\]

The boundary term is strictly positive by the face theorem, and the integrand by the bulk theorem. Finally, integrate these support-two inequalities from a boundary line to prove every pure derivative of positive order. The pure line derivatives are already strictly positive.

All integrations stay in the cube and its regular coordinate-one boundary. The exact bulk kernels and boundary HPL representations provide the smooth continuation across apparent discriminant singularities; their locally dominated derivatives justify these identities. This establishes every nonzero independent derivative sign on the whole cube, not merely on a diagonal or a boundary approximation.

## Positive value on the simplex

The [finite value argument](three-loop-value.md) now applies with its formerly conditional derivative premise proved. The exact cubic Taylor coefficients at $(1,1,1)$ give

\[
\boxed{-\mathcal E^{(3)}(u,v,w)>B>\frac{779}{1000}
\qquad((u,v,w)\in S),}
\]

\[
B=-\frac{59}{15}\zeta_2^3-\zeta_3^2
+\frac{118}{45}\zeta_2^2+\frac{3301}{1296}\zeta_2
+\frac{131353}{15552}
=0.7793214802\ldots.
\]

It is an ordinary finite Taylor lower bound with a positive remainder, followed by an exact polynomial minimization on $x+y+z=2$. The constants have rational enclosures. No convergence of the perturbative loop series, infinite Taylor truncation, or numerical amplitude scan is used for this sign.

Combining this value bound with the cube derivative theorem proves the stated CM result on $S$, including the zeroth derivative and smoothness.

## Scope of the research result

The [one-loop](one-loop.md) and [two-loop](two-loop.md) arguments, together with this theorem, establish every requested derivative sign through three loops. Higher-loop boundary models and numerical checks through five loops remain subsidiary evidence. The all-loop scalar odd-ladder theorem concerns an auxiliary family and is not an all-loop amplitude theorem.

The stronger signed-logarithm conjecture remains false at three loops. This proof succeeds by retaining the amplitude's compensation between its integral and normalized counterterms; it never assumes CM of the third logarithmic coefficient. The all-loop amplitude proposition still requires a proof or counterexample beyond these fixed-loop results.

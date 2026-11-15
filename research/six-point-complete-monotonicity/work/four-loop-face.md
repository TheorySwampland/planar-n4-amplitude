# Four-loop face exploration

Status: an exact representation of the actual four-loop face is available, its first two mixed normal derivative families are proved at every tangential order, and an analytic bound confines every possible remaining mixed Taylor-coefficient defect to a finite region. The full face mixed-derivative theorem remains open. The separate pure-line failure does not refute the amplitude conjecture on $P$. The new derivations await independent review.

## Exact normalization and face

Set

$$
F(x,y)=\mathcal E^{(4)}(1-x,1-y,1).
$$

[derive.py](four-loop-face/derive.py) reads the unmodified [exact weight-eight coproduct export](four-loop-scan/system-exact.json), retains the 441 lower-weight states, and projects the highest-weight differential directly onto $\mathtt{euvw[4]}/16$. This is the task's coupling convention. It avoids constructing 72 unnecessary weight-eight basis expansions.

The result uses the same radial kernels as the three-loop proof:

$$
\omega_0=dt/t,\qquad
\omega_1=x\,dt/(1-tx),\qquad
\omega_2=y\,dt/(1-ty).
$$

The exact [radial expression](four-loop-face/radial.json) has 3,527 words, including 3,184 mixed words and 766 negative mixed word coefficients. Exchange of the two colors is an exact symmetry. The genuine depth-two zeta value is retained in the constant,

$$
\mathcal E^{(4)}(1,1,1)
=-\frac{5477}{350}\zeta_2^4-\frac32\zeta_2\zeta_3^2
-\frac52\zeta_3\zeta_5+\frac32\zeta(5,3).
$$

It is absent from every nonconstant coefficient because it first occurs at the highest weight. This is differentiation of the specified amplitude, not a replacement of the multiple-zeta constant or an additional finite normalization.

## First normal family

The [first-normal proof](four-loop-face/first-normal.md) establishes

$$
\boxed{(-1)^{i+1}\partial_u^i\partial_v
\mathcal E^{(4)}(u,1,1)>0
\qquad(i\ge0,\ 0<u<1).}
$$

It extracts $[y]F=C(x)/x+B(x)$ exactly. HPL convergent-tail bounds make $C$ coefficientwise nonnegative. An explicit harmonic polynomial bounds $B$ and is positive for $H_{n-1}\ge3$, covering every degree $n\ge12$. The twelve remaining coefficients have positive exact rational enclosures. Thus the proof has no derivative cutoff.

[First-normal-coefficient.json](four-loop-face/first-normal-coefficient.json) separately records the exact coefficients $c_{n,1}$ for $0\le n\le12$, for use in compensating the finite pure-line defects. For example,

$$
c_{11}=\frac{286}{35}\zeta_2^3-\frac12\zeta_2\zeta_3+\frac54\zeta_5>0.
$$

The four named low-order mixed challenges $(1,1),(1,2),(1,3),(2,2)$ are also explicitly enclosed in [initial.json](four-loop-face/initial.json). They are limited local facts, not a proof of the full mixed sector.

The subsequent [normal-family proof](four-loop-face/normal-family.md) also establishes

$$
(-1)^{i+2}\partial_u^i\partial_v^2\mathcal E^{(4)}(u,1,1)>0
\qquad(i\ge1,\ 0<u<1).
$$

Its exact 204-term HPL form has an analytic coefficient tail for every degree $n\ge1536$ and a directed-integer certificate for precisely the 1,535 remaining positive degrees. The constant is explicitly excluded because it is the known negative pure-line coefficient. These two theorems cover every mixed Taylor coefficient with minimum index at most two.

## Analytic mixed tail

The [tail argument](four-loop-face/tail.md) applies covered-tail MZV bounds to the complete mixed radial combination. Its positive highest-degree product terms are

$$
\frac{15}{16}\bigl[H_{11}(x)H_{1^6}(y)+H_{1^6}(x)H_{11}(y)\bigr]
+\frac9{16}H_{1^4}(x)H_{1^4}(y).
$$

The negative product terms have smaller total depth and are retained explicitly. Exact elementary-harmonic estimates prove

$$
c_{ij}>0\quad\text{if }H_{i-1},H_{j-1}\ge7,
$$

and

$$
c_{ij}>0\quad\text{if }\min(i,j)\ge3,
\quad\max(H_{i-1},H_{j-1})\ge12.
$$

The first two normal theorems supply $\min(i,j)\le2$. Consequently every possible remaining mixed-coefficient defect satisfies $i,j\ge3$, maximum harmonic number below 12, and minimum harmonic number below 7. The current bound still leaves a large finite set; no arbitrary or oversized coefficient box has been evaluated. Banded analytic thresholds improve this description and are recorded in the tail note.

The exact all-normal-order recurrence reduces its principal generating function to 422 tensor products of ordinary HPLs. The [principal harmonic structure](four-loop-face/principal-structure.md) proves positivity of the highest harmonic layers while retaining finite harmonic tails; the degree-five layer vanishes. The degree-at-most-three core, 257 terms with leading zeros, and the lower normal remainder are not yet controlled uniformly. Replacing finite sums by endpoint zeta values destroys necessary cutoff correlations. This finite functional representation retains information lost by coarse endpoint replacement and is recorded in the normal-family note.

## Relation to the pure-line obstruction

The [pure-line calculation](four-loop-line.md) finds negative coefficients at degrees two through eight in $\mathcal E^{(4)}(1-x,1,1)$. Hence the three-loop strategy of proving every nonzero derivative sign on the entire cube cannot be transplanted unchanged.

The present first-normal result remains positive and provides a possible compensation for those finitely many pure-line defects on the smaller simplex or $P$. Such a repair must retain quantitative mixed terms and the domain constraint. It is not established by positivity of the first normal family alone, nor by the presently incomplete full face theorem.

The subsequent [conditional simplex repair](four-loop-simplex.md) makes that compensation precise: the seven pure-line defects and the amplitude value have positive finite allocations, conditional on the remaining full face and bulk mixed inequalities. This closes the finite-defect bookkeeping under those hypotheses; it does not supply the missing mixed inequalities.

## Continuation

The strongest available face input is the first two mixed normal theorems plus the analytic mixed tail. A simple catalog of positive zero-containing shuffle products yields only products whose two factors start with zero, so it does not provide the needed nondecaying harmonic lower terms; the tail note records this bounded failure. More general regrouping or uniform all-normal-family inequalities may reduce the remaining region to a tractable certificate. Any sign-changing mixed coefficients would need to be distinguished from a counterexample on $P$, since this face is outside the target domain.

Reproduce the exact face by

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-face/derive.py
```

The first-normal and tail notes give their separate certificate commands. All source-dependent sign claims use exact algebra and rigorous rational bounds; finite sampled data are identified by their limited scope.

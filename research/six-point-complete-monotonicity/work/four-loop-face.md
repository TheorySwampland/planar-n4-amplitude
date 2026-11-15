# Four-loop mixed face theorem

Status: every mixed Taylor coefficient of the actual four-loop face is strictly positive. Infinite harmonic-region proofs and a rigorous certificate of their complete finite complement establish

$$
\boxed{(-1)^{a+b}\partial_u^a\partial_v^b
\mathcal E^{(4)}(u,v,1)>0
\qquad(a,b\ge1,\ 0<u,v<1).}
$$

The result also holds on the cyclically related faces. It includes every derivative order. The [assembled proof](four-loop-face/face-uniform.md) gives the exhaustive index coverage, certificate, and provenance. The separate pure-line failure remains, and the three-variable mixed bulk signs are not established here. The new proof awaits independent review.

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

The full 422-term principal tensor from the all-normal-order recurrence is now uniformly controlled. Its [principal theorem](four-loop-face/principal-uniform-new.md) proves

$$
S_4(x,y)\succeq\frac{10691}{500}H_1(x)H_1(y),
$$

and retains explicit positive harmonic-polynomial lower bounds on every infinite index region. Finite harmonic tails remain symbolic until the necessary cancellations have been made; they are not replaced by their endpoint zeta values.

Subtract the symmetrized principal tensor exactly from the full mixed face, and apply covered-tail MZV and index-aware zero-removal bounds to the remainder. Combining that residual with the full principal polynomial gives the [uniform bulk region](four-loop-face/principal-residual.md)

$$
\boxed{c_{ij}>0\qquad(i,j\ge90).}
$$

The precise harmonic threshold is $H_{i-1},H_{j-1}\ge81/16$. All 24 coefficients of the shifted lower polynomial have positive exact rational enclosures. The [refined directional proof](four-loop-face/refined-tail.md) separately controls the remaining infinite strips. For example, the exact fixed normal indices $j=3,4,5,6,7$ require respectively

$$
H_{i-1}\ge\frac{67}{8},\ \frac{33}{4},\ \frac{33}{4},\ \frac{65}{8},\ 8,
$$

and finite normal-index bands have progressively smaller sufficient thresholds. The first two normal theorems already cover $\min(i,j)\le2$. Every possible remaining mixed coefficient defect therefore lies in a finite, explicitly specified complement. The [exact coverage manifest](four-loop-face/certificate-engine-principal-core.json) leaves 41,391 unordered pairs, requiring 52,701 downward-closed recurrence cells; the larger index is at most 2,435 and the smaller at most 89. The following finite certificate completes this analytic partition.

Two subsidiary bounds are preserved. The original [direct radial tail](four-loop-face/tail.md) already established eventual positivity but left a large finite region. A [compensated five-product allocation](four-loop-face/product-regroup.md), sharpened by finite inner-index retention in the refined note, keeps useful positive zero-containing words. It gives constructive lower polynomials but is weaker than the completed principal-residual combination. These auxiliary bounds alone do not cover the finite complement.

The alternative [uniform remainder recurrence](four-loop-face/remainder-uniform.md) reduces the physical source graph to 42 nonzero sources and preserves positive joint harmonic-tail kernels. Some grouped layers and intermediate states are negative, so this representation does not permit discarding every remainder contribution separately. The principal-residual proof above supplies the required compensation at the level of the complete amplitude.

## Finite certificate and derivative theorem

The [complete finite certificate](four-loop-face/certificate-engine/certificate.json) encloses every one of the 41,391 prescribed coefficients strictly above zero, with no negative or uncertain cases. It uses 128-bit Arb arithmetic in FLINT 3.6.0, and every target retains at least 107 relative accuracy bits. The smallest certified coefficient occurs at $(i,j)=(227,89)$ and exceeds $0.07216$. The [engine proof and reproduction guide](four-loop-face/certificate-engine.md) records the exact recurrence, analytic coverage, and input provenance.

The partition is exhaustive: the first two normal families cover $\min(i,j)\le2$; the principal-residual bulk covers $i,j\ge90$; the directional harmonic bounds cover the infinite parts of all remaining strips; and the interval certificate covers precisely the remaining unordered pairs. Exchange symmetry supplies the other orientation. Therefore

$$
c_{ij}>0\qquad\text{for every }i,j\ge1.
$$

The exact colored-word expression is analytic in the open bidisk. Its Taylor series and every fixed derivative converge locally uniformly there. Termwise differentiation gives, for $a,b\ge1$ and $0<x,y<1$,

$$
\partial_x^a\partial_y^bF(x,y)
=\sum_{i\ge a,\,j\ge b}
c_{ij}\frac{i!}{(i-a)!}\frac{j!}{(j-b)!}
x^{i-a}y^{j-b}>0.
$$

Substituting $x=1-u$, $y=1-v$ proves the stated mixed face theorem. This reasoning concerns the complete Taylor series; the finite computation serves only the explicitly bounded complement of the analytic proof.

## Relation to the pure-line obstruction

The [pure-line calculation](four-loop-line.md) finds negative coefficients at degrees two through eight in $\mathcal E^{(4)}(1-x,1,1)$. Hence the three-loop strategy of proving every nonzero derivative sign on the entire cube cannot be transplanted unchanged.

The positive mixed face coefficients provide quantitative compensation for the finitely many pure-line defects on the smaller simplex. Such a repair must retain those mixed terms and the domain constraint; it does not follow merely by discarding the negative pure-line coefficients.

The [conditional simplex repair](four-loop-simplex.md) makes that compensation precise: the seven pure-line defects and the amplitude value have positive finite allocations. Its mixed face hypothesis is now proved. Its remaining three-variable bulk hypothesis is not supplied by this face theorem.

## Continuation

The mixed face task is complete. The next four-loop requirement is control of the genuinely three-variable mixed sector, to combine with the proved face inequalities and the finite pure-line repair. The face result alone does not prove four-loop complete monotonicity on $P$.

Reproduce the exact face by

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-face/derive.py
```

The first-normal and tail notes give their separate certificate commands. All source-dependent sign claims use exact algebra and rigorous rational bounds; finite sampled data are identified by their limited scope.

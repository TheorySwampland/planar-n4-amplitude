# Uniform four-loop mixed face theorem

The exact BDS-like amplitude in the task normalization obeys

$$
(-1)^{a+b}\partial_u^a\partial_v^b\mathcal E^{(4)}(u,v,1)>0
\qquad(a,b\ge1,\ 0<u,v<1).
$$

The proof covers every derivative order, and cyclic symmetry gives the corresponding statement on the other two faces. It combines analytic bounds on unbounded index regions with a rigorous certificate of their complete finite complement. The assembled proof awaits independent review.

## Normalization and coefficient statement

Set

$$
F(x,y)=\mathcal E^{(4)}(1-x,1-y,1)
=\sum_{i,j\ge0}c_{ij}x^iy^j.
$$

The [exact radial derivation](derive.py) projects the supplied noncosmic amplitude onto $\mathtt{euvw}[4]/16$. Its [colored-word expression](radial.json) contains 3,527 words, uses the face branch $\sqrt\Delta=v-u$, and is symmetric under $x\leftrightarrow y$. The additive constant is retained exactly:

$$
c_{00}=-\frac{5477}{350}\zeta_2^4-rac32\zeta_2\zeta_3^2
-\frac52\zeta_3\zeta_5+\frac32\zeta(5,3).
$$

The theorem follows from the stronger coefficient statement

$$
\boxed{c_{ij}>0\quad\text{for every }i,j\ge1.}
$$

Only coefficients with both indices positive are claimed. The known negative pure-line coefficients at degrees two through eight and the negative constant are consistent with this statement.

## Infinite region

By exchange symmetry it suffices to take $i\ge j\ge1$.

The [first normal proof](first-normal.md) and [second normal proof](normal-family.md) establish $c_{i1},c_{i2}>0$ for every $i\ge1$. Their analytic tails and finite initial certificates have no derivative cutoff. In the second family the negative constant $c_{02}$ is explicitly excluded.

The [principal theorem](principal-uniform-new.md) controls the entire 422-term tensor $S_4$ from the all-normal-order decomposition, including its 257 leading-zero terms. It establishes

$$
S_4\succeq\frac{10691}{500}H_1(x)H_1(y),
$$

and retains a stronger positive polynomial in the two harmonic indices. The [principal compensation proof](principal-residual.md) subtracts the symmetrized tensor from the complete amplitude, bounds its negative residual words by covered-tail MZVs and index-aware zero removal, and compensates them with that retained principal polynomial. The result is

$$
c_{ij}>\frac{27}{ij}\qquad(i,j\ge90).
$$

The precise harmonic threshold is $H_{i-1},H_{j-1}\ge81/16$; all 24 coefficients after this shift are rigorously positive. Finite harmonic tails are retained until their correlated contributions have been combined.

The [directional proof](refined-tail.md) and [exact band certificate](principal-band.json) also bound every infinite strip with $3\le j\le89$. Their rational harmonic thresholds give the following complete remaining set:

| Smaller index $j$ | Remaining larger index $i$ |
| --- | --- |
| $3$ | $3\le i<2436$ |
| $4,5$ | $j\le i<2150$ |
| $6$ | $6\le i<1898$ |
| $7$ | $7\le i<1675$ |
| $8\le j\le11$ | $j\le i<1304$ |
| $12\le j\le15$ | $j\le i<897$ |
| $16\le j\le23$ | $j\le i<699$ |
| $24\le j\le31$ | $j\le i<481$ |
| $32\le j\le47$ | $j\le i<424$ |
| $48\le j\le63$ | $j\le i<258$ |
| $64\le j\le89$ | $j\le i<228$ |

Every cutoff is certified by rational harmonic enclosures, including its integer minimality. The [coverage manifest](certificate-engine-principal-core.json) binds the analytic band and bulk artifacts to the [domain file](core-domain.txt). The sum of the displayed row lengths is exactly 41,391 unordered pairs. Thus the finite region is forced by proved tail inequalities; it is not a freely chosen sampling box.

## Finite certificate

The [streamed interval proof](certificate-engine.md) evaluates precisely this finite complement from the exact coproduct system. Removing basis states that are not ancestors of the physical target leaves 429 states. For a retained state $r$, its coefficient recurrence is

$$
(i+j)g_{r;i,j}
=\sum_s(A_0)_{rs}g_{s;i,j}
+\sum_s(A_1)_{rs}\sum_{p=0}^{i-1}g_{s;p,j}
+\sum_s(A_2)_{rs}\sum_{q=0}^{j-1}g_{s;i,q},
$$

where every parent $s$ has lower weight than $r$. The exact rational matrices are the pullback of the supplied coproduct system to the face. Boundary constants through weight seven are exact zeta polynomials and are enclosed by rigorous Arb zeta evaluations. The physical weight-eight constant does not enter this recurrence for any nonconstant target coefficient, so omitting it inside this derivative calculation leaves all certified coefficients unchanged. The analytic amplitude above retains it.

The finite target set needs 52,701 downward-closed recurrence cells. [The completed certificate](certificate-engine/certificate.json), using 128-bit Arb arithmetic in FLINT 3.6.0, reports

$$
N_{\mathrm{checked}}=N_{\mathrm{positive}}=41391,
\qquad N_{\mathrm{negative}}=N_{\mathrm{uncertain}}=0.
$$

Every target retains at least 107 relative accuracy bits. The smallest certified coefficient occurs at $(227,89)$ and has the rigorous displayed enclosure

$$
[\,0.07216969772783654144547644
\ \pm\ 3.36\cdot10^{-27}\,].
$$

In particular all coefficients in the finite complement exceed $0.07216$. Every individual enclosure is retained in [certificate-coefficient.jsonl](certificate-engine/certificate-coefficient.jsonl).

The [input manifest](certificate-engine/manifest.json) records exact-data and authoritative-source hashes, the projected physical normalization, and the retained-state map. The [domain record](certificate-engine/check-domain.json) binds the final analytic coverage, exact domain, and prepared data. The [output verification](certificate-engine/verification.json) binds the engine and outputs and checks equality with the prescribed pair set, absence of duplicate or omitted pairs, and positivity of the printed rational interval endpoints. Reproduction commands are in the engine proof; no additional precision or amplitude scan was needed after this complete certificate passed.

The normal families, bulk region, directional regions, finite complement, and exchange symmetry now cover every pair $i,j\ge1$. This proves the coefficient statement.

## Derivative conclusion

The colored iterated-integral expression is analytic for $|x|,|y|<1$. Its Taylor series and each fixed derivative converge locally uniformly. For $a,b\ge1$ and $0<x,y<1$,

$$
\partial_x^a\partial_y^bF(x,y)
=\sum_{i\ge a,\,j\ge b}
c_{ij}\frac{i!}{(i-a)!}\frac{j!}{(j-b)!}
x^{i-a}y^{j-b}>0.
$$

Every summand is nonnegative and the $(a,b)$ summand is strictly positive. Substituting $x=1-u$, $y=1-v$ gives the theorem.

This proves the mixed face premise of the [four-loop simplex repair](../four-loop-simplex.md). The genuinely three-variable mixed bulk premise remains separate. Neither positivity of the face value nor positivity of every pure face derivative is asserted.

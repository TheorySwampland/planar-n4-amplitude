# New odd structure at four loops

Date: 2026-11-15. Exact coproduct algebra proves that the four-loop amplitude requires new indecomposable weight-seven odd functions beyond the entire cyclic double-pentaladder space, even after all products of lower-weight hexagon functions are admitted. At least two independent new classes occur. The obstruction survives in the highest-weight part of the independently differentiated triple derivative away from the positive diagonal. This is a representation result, not a failure of complete monotonicity. The new derivation awaits independent review.

## Input and alphabet

Use the authoritative non-cosmic amplitude coefficient

\[
\mathcal E^{(4)}=\texttt{euvw[4]}/16,
\qquad a=2g^2,
\]

from the author [coproduct file](../three-loop/hexagon_coproducts_5loops.m), supplied with arXiv:1609.00669. The exact [first-coproduct extraction](first-coproduct.json) is the input to this calculation; it is not extracted again by the certificate program. Its odd weight-seven functions are \(G[7,n]\), \(196\le n\le225\). Define

\[
F_u=C_{y_u}\mathcal E^{(4)},\qquad
F_v=C_{y_v}\mathcal E^{(4)},\qquad
F_w=C_{y_w}\mathcal E^{(4)}.
\]

Here \(C_\ell F=F^\ell\) extracts the final-letter coproduct component. It is not an ordinary partial derivative in a kinematic variable. The original alphabet is

\[
\{u,v,w,1-u,1-v,1-w,y_u,y_v,y_w\}.
\]

The pentaladder alphabet uses

\[
a=\frac{u}{vw},\quad b=\frac{v}{uw},\quad c=\frac{w}{uv},
\qquad m_u=\frac{1-u}{u},
\]

with cyclic definitions of \(m_v,m_w\). In particular,

\[
\boxed{
C_b=-\frac12(C_u+C_{1-u}+C_w+C_{1-w}),
\qquad C_{m_u}=C_{1-u}.
}
\]

The notation \(a\) for this alphabet letter is confined to the displayed alphabet relations; the amplitude coupling remains the task's \(a=2g^2\).

## First obstruction to the ladder space

The general odd-pentaladder constraints in [arXiv:1806.01361v2, Appendix C](../two-loop/source/1806.01361v2/omega.tex) state that every odd function in one orientation has

\[
C_aO=C_bO=C_cO=0,
\qquad C_{m_w}O=0,
\qquad (C_{m_u}+C_{m_v})O=0.
\]

The first three equalities and the total \(m\)-sum equality persist under cyclic permutations and linear combinations. The actual amplitude coproduct obeys

\[
C_aF_u=0,\qquad
(C_{m_u}+C_{m_v}+C_{m_w})F_u=0,
\]

but

\[
C_bF_u=\frac1{1024}\sum_{n=100}^{112}b_nG[6,n],
\]

\[
(b_{100},\ldots,b_{112})
=(-2,-2,2,-2,-2,2,-1,1,-1,1,-1,-1,1).
\]

For example, \([G[6,100]]C_bF_u=-1/512\). Thus \(F_u\) is outside the bare cyclic pentaladder space. This observation alone would still allow the missing terms to be products; the next certificate excludes that possibility.

## Primitive functional

Define the following single right-nested commutator:

\[
\boxed{
\Lambda=
[C_u,[C_{1-u},[C_{1-v},[C_{1-u},[C_v,[C_v,C_{y_w}]]]]]].
}
\]

The convention is \([A,B]=AB-BA\), with operators acting on a target from the right. This functional lowers transcendental weight by seven. Its nonzero values on the supplied odd basis are

| Basis index \(n\) in \(G[7,n]\) | \(\Lambda G[7,n]\) |
| --- | --- |
| 209 | \(4\) |
| 210 | \(-2\) |
| 212 | \(-4\) |
| 213 | \(2\) |
| 216 | \(-4\) |
| 220 | \(4\) |
| 221 | \(-4\) |
| 222 | \(8\) |
| 223 | \(-4\) |
| 224 | \(-4\) |
| 225 | \(8\) |

All other indices from 196 through 225 have value zero. Exact evaluation gives

\[
\boxed{
\bigl(\Lambda F_u,\Lambda F_v,\Lambda F_w\bigr)
=\frac1{256}(-1,1,0).
}
\]

The [cyclic ladder construction](ladder-span.md) gives [twelve constraint-space generators](ladder-span.json) spanning a ten-dimensional superset of the cyclic odd ladder space. Every actual cyclic ladder satisfies the source single- and adjacent-entry constraints used to construct this superset. The fixed functional vanishes on each of the twelve generators exactly; the twelve zeros are recorded in [odd-structure.json](odd-structure.json). Hence it annihilates the actual cyclic ladder space, regardless of the extra direction admitted by those necessary constraints. The companion construction also fixes the true nine-dimensional space, but its normalization is not needed for this stronger annihilation test.

To see why \(\Lambda\) also annihilates **every** lower-weight product, the coproduct product rule gives

\[
C_\ell(UV)=(C_\ell U)V+U(C_\ell V).
\]

Thus each \(C_\ell\) is a derivation of degree \(-1\). A commutator of derivations is a derivation, so \(\Lambda\) is a derivation of degree \(-7\). If \(U,V\) have positive weights summing to seven, each has weight less than seven and therefore \(\Lambda U=\Lambda V=0\). It follows that \(\Lambda(UV)=0\). The same argument applies to any number of factors, and to zeta-valued factors, whose final-letter coproducts vanish. This is an algebraic statement about all lower-weight products, not just a tested product pool.

Consequently

\[
\boxed{
F_u\notin
\Omega^{\rm odd}_{\rm cyc,7}
+\operatorname{span}\{\text{products of positive weights below seven, totaling seven}\}.
}
\]

The spaces here use constant scalar coefficients. The same fixed functional can be extended coefficientwise when considering a specified pure-function basis with algebraic prefactors, as in the highest-weight calculation below.

## Cyclic rank

Both the cyclic ladder space and the full lower-product space are invariant under cycling \((u,v,w)\). Cycling \(\Lambda\) therefore gives three functionals with evaluation matrix on \((F_u,F_v,F_w)\)

\[
\frac1{256}
\begin{pmatrix}
-1&1&0\\
0&-1&1\\
1&0&-1
\end{pmatrix}.
\]

This matrix has rank two. Thus the amplitude's three odd coproducts require **at least two independent new weight-seven classes** modulo the cyclic ladder space and all lower-weight products. This is a lower bound; no assertion of exactly two classes is made.

## Symbol depth

A separate short certificate is

\[
C_{y_u}^4F_u=-\frac{25}{64}G[3,13]
=-\frac{25}{64}\widetilde\Phi_6.
\]

One more \(y_u\) coproduct is nonzero, while the next vanishes. Since the first two symbol entries contain no parity-odd letters, this proves that \(F_u\) has genuine five-\(y\) symbol terms, the maximum at weight seven. It cannot consist solely of products such as \(\widetilde\Phi_6\) times weight-four even functions or weight-five odd functions times weight-two functions: these have at most three \(y\) letters.

This depth observation does not by itself distinguish a new function from a higher pentaladder, which can also have five \(y\) letters. The primitive functional supplies that distinction. In fact its defining word contains only one \(y\) letter, so the primitive obstruction is not inferred merely from maximal \(y\)-depth.

## Survival in the ordinary triple derivative

The [ordinary derivative calculation](ordinary-mixed.json) gives the actual target \(-\partial_u\partial_v\partial_w\mathcal E^{(4)}\), with pure basis weights five, six, and seven and algebraic prefactors. Apply \(\Lambda\) **only to the pure weight-seven basis factors**, holding those prefactors fixed. This is a formal projection of the highest-weight sector, not an ordinary differential operator on the full kinematic expression.

Set \(\epsilon=1-u-v-w\), \(\Delta=\epsilon^2-4uvw\), and \(r=\sqrt\Delta>0\) on \(P\). The exact result is

\[
\boxed{
\Lambda\!\left[\left(-\mathcal E^{(4)}_{uvw}\right)_{\rm weight\ 7}\right]
=-\frac{(u-v)\,[\epsilon(1-u-v+2w)+2uvw]}{64r\Delta^2}.
}
\]

The bracket is strictly positive on \(P\). Thus this projection is nonzero whenever \(u\ne v\). Its cyclic rotations collectively detect every point away from \(u=v=w\), while all three vanish on that diagonal. The new sector therefore survives full-support differentiation; a diagonal restriction would hide this particular obstruction.

The sign of the displayed rational projection has no implication for complete monotonicity. A coproduct or primitive projection need not preserve positivity, and the actual amplitude combines this sector with the remaining functions and lower-weight contributions.

## Reproduction

[odd_structure.py](odd_structure.py) evaluates the fixed commutator, invariant coproducts, and short depth certificates using exact rational arithmetic. It reads the existing first-coproduct data and the supplied exact sparse system. It performs no search over kinematic points and does not generate a full weight-seven symbol.

```sh
uv run research/six-point-complete-monotonicity/work/four-loop-kernel/odd_structure.py
WolframKernel -script research/six-point-complete-monotonicity/work/four-loop-kernel/odd_top.wl
```

The first command writes [odd-structure.json](odd-structure.json), including hashes of its exact inputs. The second applies the same fixed functional to the existing ordinary derivative and writes [odd-top.json](odd-top.json) and [odd-top.m](odd-top.m). Its symbolic difference from the displayed compact formula is exactly zero.

# Mixed finite source cobracket

The Gram-free integrable combination \(E_1+E_4-2W_4\) retains a nonzero mixed nonclassical component. Its formal \(\delta_{2,2}\) matrix has rank fourteen, with an exact seven-wedge factorization. The part involving complementary conic letters has rank eight. This gives a concrete target for a mixed weight-four function basis and rules out a reduction to rational-\(\tau\) functions using only classical \(\operatorname{Li}_4\) terms and products.

## Tensor operation

Use the invertible extended letter basis of [qbar-finite-even.md](qbar-finite-even.md) and the complete integrable tensor from [qbar-finite-gram.md](qbar-finite-gram.md). Define

\[
\delta_{2,2}(a\otimes b\otimes c\otimes d)
=(a\wedge b)\wedge(c\wedge d).
\]

Each inner pair and then the pair of pairs is put in lexicographic order, carrying the corresponding signs. This fixes the normalization used in the data. The same symbol test is discussed for triangle functions in [Chavez–Duhr, arXiv:1209.2722v1, equations (88)–(89)](https://arxiv.org/html/1209.2722v1#A1.E88).

The operation kills classical weight-four polylogarithms because their last pair is \([z]\wedge[z]\). It also kills products of positive-weight symbols: the shuffle interleavings cancel in the antisymmetrization. Consequently, adding such terms cannot change the result below. A symbol entirely in the rational \(\tau\) alphabet has no conic component under this operation.

## Exact result

The complete symbol has 4372 words, of which 1592 involve at least one of the three complementary letters

\[
\mathcal C=\{x+u,vx-w,vx-uw\}.
\]

Its \(\delta_{2,2}\) tensor and the projection onto terms containing \(\mathcal C\) have the following exact statistics:

| Tensor | Nonzero pair-pair coefficients | Pair-space dimension | Alternating rank | Minimal decomposable wedge count |
| --- | ---: | ---: | ---: | ---: |
| Full | 491 | 48 | 14 | 7 |
| Conic projection | 280 | 37 | 8 | 4 |

For example, the conic coefficient of

\[
([u]\wedge[v])\wedge([vx-uw]\wedge[w])
\]

is four. The three conic directions are independent of the rational \(\tau\) subspace in the recorded invertible letter map. The witness is therefore not an artifact of writing a rational logarithm in an unreduced alphabet.

It follows that no constant linear combination of products and classical \(\operatorname{Li}_4\) functions can convert this particular complete function into one with only rational \(\tau\) letters. The statement allows arbitrary classical arguments whose symbols exist; their \(\delta_{2,2}\) images still vanish. It does not prohibit a representation using mixed \(\operatorname{Li}_{2,2}\), more general GPLs, or additional nonclassical triangle-type functions.

## Wedge factorization

The script regards the coefficients as a skew matrix \(M\) on the independent inner pairs. At a nonzero pivot \(c=M_{ij}\), it sets

\[
A=M_{:,i}/c,\qquad B=M_{:,j},\qquad
M\longmapsto M-(AB^T-BA^T).
\]

The two pivot rows and columns then vanish and the rank drops by two. Repeating this produces an exact minimal wedge decomposition. Sparse pivots are chosen to keep the factor vectors short; the full seven pairs of factor supports have sizes

\[
(6,11),(11,5),(6,13),(12,8),(16,14),(1,16),(10,11).
\]

All rational vectors are saved in [qbar-finite-cobracket.json](qbar-finite-cobracket.json). Their reconstructed skew matrix equals the original exactly. The conic projection separately has a four-wedge decomposition, also stored there.

## Integrability of the full factors

There is a useful distinction between the full and projected factorizations. Define

\[
\omega:\Lambda^2V\to\Omega^2,
\qquad [f]\wedge[g]\mapsto d\log f\wedge d\log g.
\]

Because the original weight-four symbol is integrable in its first pair and its last pair, both terms in the outer antisymmetrization satisfy

\[
(\omega\otimes\mathrm{id})\delta_{2,2}(S)=0,
\qquad
(\mathrm{id}\otimes\omega)\delta_{2,2}(S)=0.
\]

Every column contraction of the full matrix therefore belongs to \(\ker\omega\). The factorization above selects only such columns; after subtracting their wedge, the residual matrix has the same property. Inductively, every full factor \(A,B\) is an integrable weight-two antisymmetric symbol. Thus the seven full wedge pairs provide a concrete collection of local weight-two function symbols, not merely arbitrary formal pair vectors.

The conic projection need not preserve the two integrability equations. Its four-wedge factorization is only a formal statement. Neither rank should be read as the number of required \(\operatorname{Li}_{2,2}\) functions: explicit Bloch/dilogarithm representatives for the full factors and the lifting of their wedges to weight four remain to be found.

## Physical scope and reproduction

This is a per-function obstruction before the cyclic projection onto the physical form-factor differential. A cyclic-common seed contribution can cancel there; no claim is made that every nonclassical component survives in the physical integrated source or in the target observable.

```sh
uv run research/antipodal-amplitude-duality/work/qbar-finite-cobracket.py
```

The script computes the exact cobrackets, their ranks, and both wedge factorizations. It does not rerun the completed regulator-logarithm integrations or infer an all-loop obstruction from this finite source structure.

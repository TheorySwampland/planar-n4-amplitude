# Exact endpoint reduction

[mzv-reduction.json](mzv-reduction.json) supplies every convergent binary-HPL endpoint of weight at most six as a polynomial in \(\mathbb Q[\zeta_2,\zeta_3,\zeta_5]\). It contains 31 admissible nonempty words, together with the empty-word value one. No numerical identification or Hurwitz-zeta substitution is used.

The source is the existing local [principal_mzv.py](../../four-loop-face/principal_mzv.py), which derives the table by exact linear algebra. The new export records its SHA-256 hash and exposes all relations, their exact residuals, and the rational matrix ranks.

## Convention

Use the positive HPL kernels \(\omega_0=dt/t\) and \(\omega_1=dt/(1-t)\). For \(s_1\ge2\),

\[
H_{0^{s_1-1}1\cdots0^{s_d-1}1}(1)
=\zeta(s_1,\ldots,s_d)
=\sum_{n_1>\cdots>n_d\ge1}\prod_{j=1}^dn_j^{-s_j}.
\]

Admissible endpoint words therefore begin with zero and end with one. The routine `admissible_endpoint(word)` rejects other nonempty words: the associator calculation must first remove leading ones and trailing zeros by its shuffle regularization. In particular, no naive numerical value is assigned to a divergent leading-one endpoint.

## Relation

At each weight, the unknowns are all admissible compositions of that weight. The rational relation system uses:

* Word shuffle products of two convergent lower-weight endpoints.
* Series stuffle products of the same convergent factors.
* Duality, reversing the binary word and exchanging zero with one.
* The difference between the stuffle and shuffle expansions of one \(\zeta(1)\) factor times a convergent endpoint.
* The ordinary single-zeta values, with \(\zeta_4=2\zeta_2^2/5\) and \(\zeta_6=8\zeta_2^3/35\).

For the regularized relation, the only divergent composition is \((1,s_1,\ldots,s_d)\), with multiplicity one in both expansions. It cancels exactly before forming the relation among admissible values. The regularization polynomial has degree at most one, where the shuffle and stuffle regularizations agree. No products requiring a quadratic or higher regularization correction are used.

| Weight | Admissible unknown | Recorded relation | Rational rank |
| --- | --- | --- | --- |
| 2 | 1 | 2 | 1 |
| 3 | 2 | 4 | 2 |
| 4 | 4 | 9 | 4 |
| 5 | 8 | 21 | 8 |
| 6 | 16 | 49 | 16 |

Every relation vanishes exactly after substituting the exported reductions. Full rational rank proves uniqueness of the solution to these relations once the lower-weight and single-zeta inputs are fixed; it does not require assuming algebraic independence of the chosen zeta generators.

For example,

\[
\zeta(2,1)=\zeta_3,\qquad
\zeta(3,1)=\frac1{10}\zeta_2^2,\qquad
\zeta(2,2)=\frac3{10}\zeta_2^2,
\]

and

\[
\zeta(5,1)=\frac6{35}\zeta_2^3-\frac12\zeta_3^2,
\qquad
\zeta(3,3)=\frac12\zeta_3^2-\frac4{35}\zeta_2^3.
\]

The full table is available both by binary word (`endpoint_by_word`) and by comma-separated composition (`endpoint_by_index`). The Python module also exports `known`, `word`, and `comp` for compatibility with the existing symbolic machinery.

## Reproduction

From the repository root:

```sh
uv run research/six-point-complete-monotonicity/work/four-loop-bulk/density/mzv-reduction.py
```

The dependency is pinned to `sympy==1.14.0`. The table is restricted to weight six; it makes no claim that higher-weight MZVs, such as \(\zeta(5,3)\), reduce to ordinary zeta values.

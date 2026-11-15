# Exact rank of the weight-six product extension

Research date: 2026-11-15. All **80 generators** in [product-space.json](product-space.json) are linearly independent over $\mathbb Q$. The 67 lower products have rank 67 and have zero intersection with the span of the thirteen supplied odd weight-six functions. Thus the proposed spanning list is already a basis for this finite extension. This is a statement about the specified function space, not a completeness or physical-moment identification theorem.

## Rank and primitive image

Let $\mathcal P_6^-$ be the 67-product space and let $\mathcal G_6^-=\operatorname{span}\{G[6,100],\ldots,G[6,112]\}$. The exact result is

\[
\dim\mathcal P_6^-=67,\qquad
\dim\mathcal G_6^-=13,\qquad
\mathcal P_6^-\cap\mathcal G_6^-=\{0\},
\]

\[
\boxed{\dim(\mathcal P_6^-+\mathcal G_6^-)=80.}
\]

There are no nonzero rational linear relations among the listed generators. Choose the basis order $P01,\ldots,P67$, followed by $G[6,100],\ldots,G[6,112]$. The [fixed degree-six primitive functional](../joint-mellin/cubic-primitive.md) has basis row

\[
\boxed{\Lambda_6=(\underbrace{0,\ldots,0}_{67},4,4,4,4,4,4,10,12,18,10,12,18,20).}
\]

The product entries vanish by the Lie-derivation argument already established for $\Lambda_6$. The thirteen remaining values reuse that exact certificate. In particular, adding products does not alter the primitive value of a specified supplied-function component, although it can change whether the differential constraints admit that component.

## Compressed coaction calculation

The calculation uses the source [exact coproduct and boundary data](../four-loop-scan/system-exact.json), retaining the period monomials $\zeta_2^{a}\zeta_3^{b}\zeta_5^{c}$ and the standard even-zeta reductions. For each product, the nine coproduct components follow from the Leibniz rule. Recursing through its finite derivative closure gives the following sizes:

| Weight | Monomial count in the closure | Compressed rank |
| --- | ---: | ---: |
| 0 | 1 | 1 |
| 1 | 3 | 3 |
| 2 | 13 | 10 |
| 3 | 45 | 30 |
| 4 | 147 | 87 |
| 5 | 412 | 242 |
| 6 | 80 | 80 |

At each weight, a function is represented by its nine lower-weight coordinate vectors and its boundary-period polynomial. Incremental rational row reduction identifies an independent subset and expresses every other closure monomial in that subset. The lower coordinates are then used at the next weight. This computes the same recursive coproduct-and-boundary information as an iterated-word expansion without constructing the full words. The closure contains 701 monomials and the compressed system contains 453 basis functions in total.

The weight-six rank calculation, including the symbol split below, took about 0.4 seconds after Python startup on the local machine. It neither samples function values nor repeats the existing lower-weight identity proofs. The complete recursion is reproducible with

```sh
uv run --with sympy python research/six-point-complete-monotonicity/work/physical-log-moment/product-fit-rank.py
```

The exact ranks, source hashes, basis, coordinates, primitive row, and empty full relation list are in [product-fit-rank.json](product-fit-rank.json).

## Symbol and period separation

Keeping only zero-period coproduct words gives symbol rank 74. Its entire six-dimensional nullspace is the span of the individual generators

\[
P37,\ P38,\ P64,\ P65,\ P66,\ P67.
\]

These are exactly

\[
\zeta_2G[4,26],\quad\zeta_2G[4,27],\quad
\zeta_2\ell_u\Phi,\quad\zeta_2\ell_v\Phi,\quad
\zeta_2\ell_w\Phi,\quad\zeta_3\Phi,
\]

where $\Phi=G[3,13]$. Every other listed generator contributes an independent top symbol.

This gives a full-function independence argument that does not require an unproved algebraic-independence assumption for periods. A relation among the 80 functions first has zero top symbol, so it reduces to these six period products. The weight-four symbols of $G[4,26],G[4,27],\ell_u\Phi,\ell_v\Phi,\ell_w\Phi$ have rank five by the existing [lower certificate](product-low.json). Taking four coproduct steps therefore kills the coefficient of each $\zeta_2$ product. The remaining term is a multiple of $\zeta_3\Phi$, which is nonzero. Only $\zeta_2\ne0$ and $\zeta_3\ne0$ are used.

The intermediate compressed ranks in the table describe the formal period-decorated coproduct representation. Their use as an exact coordinate representation is unconditional: every exported reduction is a verified identity in that representation. The separate symbol-and-period argument above establishes the asserted actual rank 80 without relying on independence of all intermediate boundary-period monomials.

## Differential-system export

[product-fit-system.json](product-fit-system.json) exports the complete compressed system for subsequent differential work. It follows the sparse convention of the source system:

* `dimension` is `[1,3,10,30,87,242,80]`, and `offset` is `[0,1,4,14,44,131,373]`.
* `matrix` has the nine keys `u`, `v`, `w`, `1-u`, `1-v`, `1-w`, `yu`, `yv`, `yw`. Each entry is `[higher_global_index,lower_global_index,rational_string]`. Global indices start at zero. Restricting the higher index to a weight block gives that weight's nine coproduct matrices. There are 12,233 nonzero entries in total.
* `basis` gives each global index, its weight and one-based within-weight index, its Wolfram-compatible product expression, its original source factors, its period powers, and its parity sign.
* `boundary` gives the boundary value at $(1,1,1)$ both as a Wolfram-compatible exact expression and as a list of period-power triples with rational coefficients.
* `generator` maps all 80 top generators to compressed global coordinates. Their top order is $P01,\ldots,P67,G[6,100],\ldots,G[6,112]$.
* `closure_normal_form` gives the same coordinate map for every one of the 701 monomials in the derivative closure.

Thus no product rule or large rational differentiation has to be reconstructed to use this basis. Multiplying these exact coproduct matrices by the known logarithmic-letter derivatives gives the ordinary differential system. A fit to the physical-rung equations and physical branch data is a separate calculation; no such fit is claimed here.

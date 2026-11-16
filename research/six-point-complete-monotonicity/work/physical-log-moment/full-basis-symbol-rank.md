# Maximal-symbol projection of the complete import

Research date: 2026-11-15. The saved [full-basis-system.json](full-basis-system.json) projects to a weight-six maximal-symbol space of rank **115**, with a seven-dimensional kernel in its 122-function top basis. This calculation only projects the existing compressed coproduct system: it does not evaluate a differential operator, recompute a fit matrix, fit equations, or expand complete symbol words.

## Dimension and kernel

| Weight | Saved basis dimension | Symbol dimension | Kernel dimension |
| --- | ---: | ---: | ---: |
| 0 | 1 | 1 | 0 |
| 1 | 3 | 3 | 0 |
| 2 | 10 | 9 | 1 |
| 3 | 30 | 26 | 4 |
| 4 | 88 | 75 | 13 |
| 5 | 258 | 218 | 40 |
| 6 | 122 | 115 | 7 |

The seven top-kernel basis vectors are single original basis functions:

| Original global index | Function |
| --- | --- |
| 409 | $\zeta_2G[4,26]$ |
| 410 | $\zeta_2G[4,27]$ |
| 436 | $\zeta_2G[1,1]G[3,13]$ |
| 437 | $\zeta_2G[1,2]G[3,13]$ |
| 438 | $\zeta_2G[1,3]G[3,13]$ |
| 439 | $\zeta_3G[3,13]$ |
| 511 | $\zeta_2F_1(u,v,w)$ |

All are lower products. The original global indices refer to the exact input hash stored in the output; they should not be assumed stable after a future basis rebuild.

## Projection and export

At positive weight the projection sets every boundary-period contribution to zero. At weight zero it retains the constant unit. Each function is then represented by the nine pairs of a last-entry letter and an already reduced lower symbol coordinate. Exact rational row reduction at each weight yields an independent symbol basis and the normal form of every input function. The input global indices are not grouped by weight, so the script explicitly processes weight grades.

[full-basis-symbol-system.json](full-basis-symbol-system.json) contains:

* `normal_form`: one record for each of the 512 original basis functions, with `basis_global` and `coordinates`, the latter a list of `[symbol_global,rational_string]` pairs. An empty list denotes zero maximal symbol.
* `symbol_basis`: 447 records with `global_index`, `weight`, `representative_basis_global`, the original expression, and parity.
* `generator`: all 122 original generator IDs and their projected symbol coordinates, retaining their metadata.
* `matrix`: the nine compressed symbol coproduct matrices, using sparse triples `[higher_symbol_global,lower_symbol_global,rational_string]`.
* `period_zero_kernel` and `top_basis_kernel`: exact kernel relation vectors in the original global basis coordinates, at every weight and at weight six respectively.
* `dimension`, `offset`, the input SHA-256 hash, and elapsed runtime.

The symbol global indices start at zero and are grouped by weight, with offsets `[0,1,4,13,39,114,332]`. Projection of a saved coefficient vector is linear: replace each original basis coordinate by its `normal_form` and collect equal symbol indices. This applies directly to previously saved rational coefficient rows; it needs no function-value evaluation.

[full-basis-symbol-rank.py](full-basis-symbol-rank.py) regenerates the output using only the Python standard library:

```sh
uv run python research/six-point-complete-monotonicity/work/physical-log-moment/full-basis-symbol-rank.py
```

The local run took approximately 0.36 seconds. The output is about 1.49 MB. No conclusion about solvability of the projected physical equations is made in this projection artifact.

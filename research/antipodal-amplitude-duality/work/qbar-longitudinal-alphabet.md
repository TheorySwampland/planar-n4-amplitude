# Longitudinal source alphabet

The regulated normal-cone pullback of the four-point alphabet becomes rational after the conic substitution derived in [collinear-root.md](collinear-root.md). The complete 88-letter alphabet uses six kinematic factors and fourteen longitudinal factors. The independently supplied two-loop NMHV ratio uses 78 of those letters; in this sector both quartic longitudinal factors disappear, leaving five linear and seven quadratic factors.

These are exact algebraic calculations on the source alphabet. They do not yet give the integrated physical source or prove that its final symbol uses only the six form-factor letters.

## Input and substitution

The [regulated alphabet result](qbar-collinear-alphabet-result.wl) records each letter as

\[
\ell_i=\epsilon^{m_i}L_i(u,v,\tau,\mathrm{rad})[1+O(\epsilon)],
\]

with its analytic root branch fixed during the transverse expansion. This is stronger than setting the transverse parity invariant to zero before expanding. The strict longitudinal variables obey

\[
\tau=\frac{(vx-uw)(x+1)}{(w-vx)(x+u)},\qquad
\mathrm{rad}=\frac{(v+w)(vx^2+uw)}{(w-vx)(x+u)},\qquad
w=1-u-v.
\]

The script substitutes these formulas, checks the conic equation exactly, and factors every \(L_i\) over \(\mathbb Q[u,v,x]\). It discards only nonzero rational constant factors, which have zero logarithmic symbol. The six kinematic factors, up to constant signs, are exactly

\[
u,\ v,\ w,\ 1-u,\ 1-v,\ 1-w.
\]

The five linear longitudinal factors can be written as

\[
x,\quad x+1,\quad x+u,\quad vx-w,\quad vx-uw.
\]

The remaining factors, including their complete polynomial coefficients, are stored in [qbar-longitudinal-alphabet.json](qbar-longitudinal-alphabet.json). The count by degree in \(x\) is:

| Sector | Source letter count | Linear factor | Quadratic factor | Quartic factor |
| --- | ---: | ---: | ---: | ---: |
| Full normal-cone alphabet | 88 | 5 | 7 | 2 |
| Active two-loop NMHV ratio | 78 | 5 | 7 | 0 |

The active letter set is extracted from the union of the nonzero tensor positions in the downloaded `NMHVFF4pt2LRatioFunction.wxf`; it is not inferred from a sampled word list. The 88-position index maps to the original 93-letter numbering by deleting \(43,44,73,76,87\).

## Tensor substitution matrix

The result contains an integer matrix with 88 rows and 21 columns. Row order is `letter_index`; column order is `matrix_basis`, starting with the explicit regulator letter \(\epsilon\), followed by the six kinematic and fourteen longitudinal irreducible factors. The matrix expresses

\[
[\ell_i]=m_i[\epsilon]+\sum_j M_{ij}[P_j].
\]

Its rank is 21 over \(\mathbb Q\); the 78 active two-loop rows have rank 19. Thus the active source alphabet genuinely spans the regulator plus six kinematic and twelve longitudinal factors before the physical components are combined. A reduction to the form-factor alphabet requires coefficient cancellations or the longitudinal integration; it is not an identity of each separate source letter.

The matrix can be applied to each tensor slot of the sparse weight-four source. Keep the regulator column until the complete prefactor-weighted residue and endpoint subtraction have been assembled. A zero regulator exponent for an individual letter does not prove regularity of the integrated source.

## Interpretation

The quadratic factors are polynomials on a rational curve. Their appearance is not evidence of an elliptic period: after adjoining their algebraic roots, they are ordinary punctures of the longitudinal projective line. Conversely, genus zero alone does not establish the required endpoint cancellations or an all-loop MPL statement for an independently defined observable. The calculation gives an explicit finite alphabet in which to attempt the three-loop source integration.

## Coefficient pullback

The five independent coefficient tensors of the two-loop NMHV ratio were subsequently transformed slot by slot using the integer matrix, with all rational coefficients kept exact. The result is [qbar-symbol-pullback.json](qbar-symbol-pullback.json):

| Component | Input word count | Reduced output word count | Output word containing the regulator |
| --- | ---: | ---: | ---: |
| \(f_+\) | 9794 | 14933 | 3362 |
| \(f_{\mathrm{odd},1}\) | 8346 | 0 | 0 |
| \(f_{\mathrm{odd},2}\) | 7034 | 0 | 0 |
| \(f_{\mathrm{odd},3}\) | 8374 | 0 | 0 |
| \(f_s\) | 3516 | 7009 | 1600 |
| \(C f_+\), the second cyclic even coefficient | 9794 | 8247 | 1994 |
| \(C^3 f_+\), the fourth cyclic even coefficient | 9794 | 14468 | 3206 |
| \(C f_s\), the second triangle coefficient | 3516 | 12706 | 1736 |

Thus all three independent odd components have identically zero leading normal-cone maximal symbol. This is an exact cancellation after the multiplicative letter identities, rather than setting every parity-related letter to one. It holds for the recorded fixed-\(\tau\) branch and leading approximation. Subleading transverse terms, beyond-symbol constants, and nonuniform endpoint regions are not tested by this calculation.

The cyclic map is applied in the ambient alphabet before the fixed collinear pullback; rotating the already restricted tensor would describe a different boundary operation. The exact map, including its non-permutation parity letters, is stored in [qbar-cyclic-alphabet.json](qbar-cyclic-alphabet.json). Its composition with the normal-cone letter matrix has integer entries for the three required cyclic images, even though one ambient letter map contains halves.

The even and triangle coefficients still contain regulator words individually. Their prefactor-weighted sum must be assembled before a finite integrated source is claimed. The output contains a common integer denominator for each component and zero-based word indices in the recorded factor basis. To reproduce the export and pullback:

```sh
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-source-inspect.wl
uv run research/antipodal-amplitude-duality/work/qbar-symbol-pullback.py
```

## Reproduction

```sh
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-longitudinal-alphabet.wl
```

This reads the recorded normal-cone result and the independent two-loop ratio tensor, and writes the adjacent `.json` and `-result.wl` files. The source versions and hashes are recorded in [source/manifest.json](source/manifest.json). No amplitude or form-factor duality is used in this factorization.

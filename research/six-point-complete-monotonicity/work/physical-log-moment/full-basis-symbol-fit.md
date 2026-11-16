# Complete physical-symbol obstruction

Research date: 2026-11-15. **The fixed-rung first moments fail the necessary differential equations already at maximal-symbol level in the complete physical first-entry hexagon space.** The full-function exclusion is therefore not caused only by period-valued branch additions. This calculation still does not prove that a new alphabet letter is necessary: nonphysical first entries or branch structures using the nine-letter alphabet remain outside the tested physical space.

## Projection

The calculation projects the saved [264-row full-function matrix](full-basis-fit-matrix.json); it does not reconstruct a differential operator, resample a function, or rerun the full-function fit.

For each pure descendant of weight \(n\), retain only its length-\(n\) word component in the nine-letter alphabet. Equivalently, recursively keep the weight-zero unit and set every positive-weight boundary period to zero. A factor such as \(\zeta_2 F_{n-2}\) then has zero maximal symbol. All rational differential coefficients, the specialization point, and the weight of each descendant are retained. Symbols of different weights are not identified with one another.

The [recursive compressed projection](full-basis-symbol-rank.md) gives dimensions

\[
(1,3,9,26,75,218,115)
\]

at weights zero through six. All 512 full-coaction basis directions are mapped explicitly in [full-basis-symbol-system.json](full-basis-symbol-system.json). The 122 numerator generators have symbol rank 115; their seven-dimensional kernel consists entirely of lower period products. The [primitive quotient calculation](full-basis-symbol-primitive.md) identifies the first 33 A-coefficients with the primitive symbol coordinates modulo all lower products.

If \(R^{(n)}\) denotes the normal-form map at weight \(n\), the saved coordinate equations are projected by

\[
A^{\rm sym}_{(\mathcal D,s),c}
=\sum_f R^{(n)}_{s f}A_{(\mathcal D,f),c},
\qquad
b^{\rm sym}_{(\mathcal D,s)}
=\sum_f R^{(n)}_{s f}b_{(\mathcal D,f)},
\]

where \(\mathcal D\in\{L_w,D_0\}\) and \(f\) ranges only over descendants of weight \(n\). [full-basis-symbol-fit.py](full-basis-symbol-fit.py) performs exactly these contractions. The \(Q_{\rm ep}\) correction is proportional to \(\zeta_4\), so it vanishes under this projection: the symbol conclusion is independent of that source-period repair and of all MZV or boundary normalizations.

## Exact inconsistency

After zero equations are removed, the projected system has 103 \(L_w\) rows and 129 \(D_0\) rows:

\[
A^{\rm sym}\in\mathbb Q^{232\times122},\qquad
\operatorname{rank}A^{\rm sym}=115.
\]

For both first moments,

\[
\operatorname{rank}[A^{\rm sym}\mid b^{\rm sym}_{10}]
=\operatorname{rank}[A^{\rm sym}\mid b^{\rm sym}_{01}]=116.
\]

The exact certificate uses 106 coordinate rows and satisfies

\[
\lambda^T A^{\rm sym}=0,
\qquad
\lambda^Tb^{\rm sym}_{10}>0,
\qquad
\lambda^Tb^{\rm sym}_{01}>0.
\tag{1}
\]

The two source images are exact positive rational numbers, approximately \(0.08644684585\) and \(0.09231975403\). Their full numerator/denominator strings and every coefficient of \(\lambda\) are preserved in [full-basis-symbol-fit.json](full-basis-symbol-fit.json). The script verifies all 122 zero left images and both exact nonzero right images against [full-basis-symbol-fit-matrix.json](full-basis-symbol-fit-matrix.json). Construction, elimination, and those contractions took about eighteen seconds.

No solution or primitive candidate family exists within the tested physical symbol space. Moreover, the matrix rank equals the entire symbol-space dimension 115. Its only seven homogeneous coefficient directions are precisely the zero-symbol period directions; there is no nonzero homogeneous physical symbol and no homogeneous primitive freedom that can repair (1).

The subsequent [joint source-space calculation](full-basis-combination.md) also excludes every nonzero combination \(\alpha h_{10}+\beta h_{01}\), including the centered direction \(h_{10}-h_{01}/2\). That stronger statement requires two independent left witnesses; it does not follow from the individual exclusions alone.

## Consequence and remaining distinction

The excluded class is the complete physical first-entry nine-letter hexagon symbol space, including every lower physical product. The obstruction survives after all positive-weight periods are discarded. Therefore an extension consisting solely of period multiples of lower nonphysical functions cannot repair these first-moment equations at maximal-symbol level.

This does not yet distinguish two possibilities: the weighted integral may require nonphysical first entries within the same alphabet, or it may require a larger alphabet. The established algebraic-MPL purity result permits both. Nor does the present necessary-equation test identify a primitive of the actual integral in some larger symbol algebra. Such an identification would require a new ansatz and verification of the complete source block and physical branch.

The weighted degree-two matching is not advanced on the assumption that these moments lie in the physical hexagon space. A useful next question is whether the explicit additional letters in the direct hyperlogarithmic integration survive in an actual symbol or can be traded for a nine-letter symbol with nonphysical first entries.

## Reproduction

```sh
uv run python research/six-point-complete-monotonicity/work/physical-log-moment/full-basis-symbol-rank.py
uv run python research/six-point-complete-monotonicity/work/physical-log-moment/full-basis-symbol-fit.py
```

These commands read the completed full-coaction system and saved full-function matrix. They do not rerun the original full-function differential construction or fit.

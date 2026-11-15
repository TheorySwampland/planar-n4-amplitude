# Full four-loop derivative exploration

## Result

At \((u,v,w)=(0.1,0.1,0.1)\), all 165 independent-variable Taylor coefficients of the specified four-loop amplitude through total degree eight are strictly positive. This includes one function value, 24 pure derivatives, 84 derivatives involving exactly two variables, and 56 involving all three variables. Symmetry-related coefficients are counted separately. No zero or negative coefficient was observed.

The convention is exactly \(\mathcal E^{(4)}=\mathtt{euvw[4]}/16\), with no cosmic normalization. The evaluated value is

\[
\mathcal E^{(4)}(0.1,0.1,0.1)
=1359.921219659420109798695365399305759312550257753\ldots.
\]

The stored coefficients are

\[
C_{ijk}=[s^it^jr^k]\mathcal E^{(4)}(0.1(1-s),0.1(1-t),0.1(1-r))
=\frac{(-1)^{i+j+k}10^{-(i+j+k)}}{i!j!k!}
\partial_u^i\partial_v^j\partial_w^k\mathcal E^{(4)}(0.1,0.1,0.1).
\]

They therefore have precisely the signs required at this even loop order. Examples are

\[
C_{111}=80.3769712307754759830819900167206792989492234,
\qquad
C_{222}=17.1723612438091623073408625635961623146500417.
\]

The minimum over this finite set is approximately 9.95028273568388817637214176185, attained at permutations of \((2,3,3)\). The full output is [mixed-jet.json](four-loop-scan/mixed-jet.json).

This is a bounded numerical check of the actual four-loop amplitude at one interior point, extending the derivative orders examined in the supplied baseline. It does not prove four-loop complete monotonicity or the all-loop proposition.

## Source and method

The source is the same unchanged [official Steinmann coproduct file](https://s3df.slac.stanford.edu/people/lance/Steinmann/hexagon_coproducts_5loops.m) used in the three-loop calculation, locally preserved as [hexagon_coproducts_5loops.m](three-loop/hexagon_coproducts_5loops.m). This extension has its own [directory](four-loop-scan/) and leaves the completed three-loop artifacts unchanged.

The [three-loop note](three-loop-scan.md) derives the rational Fuchsian continuation in \(t=\sqrt{1-4x}\) and the triangular independent-variable Taylor-jet recurrence. The four-loop implementation applies the same construction through weight eight. Residues now have vanishing ninth power, so the regular-singular starting recurrence uses the nilpotent inverse through that order.

[extract.wl](four-loop-scan/extract.wl) exports exact rational letter matrices and exact boundary expressions through weight eight to [system-exact.json](four-loop-scan/system-exact.json). The raw dimensions are

\[
(1,3,6,13,27,54,112,225,72),
\]

giving 513 states. [prepare_boundary.py](four-loop-scan/prepare_boundary.py) inserts the separately computed genuine multiple-zeta value and projects the highest-weight block directly to the physical amplitude. In the resulting [system.json](four-loop-scan/system.json), there are 442 states, and the sole weight-eight state at flattened index 441 is \(\mathcal E^{(4)}\), **not** the source's original \(G[8,1]\). Lower-weight indices retain the source ordering. This projection reduces the numerical transport cost without changing the function.

[diagonal.py](four-loop-scan/diagonal.py) starts at the supplied \((1,1,1)\) boundary, continues through the regular diagonal discriminant point, and evaluates the full basis at \((0.1,0.1,0.1)\). [mixed_jet.py](four-loop-scan/mixed_jet.py) then computes genuine three-variable jets from that interior basis. No small-cross-ratio approximation is made.

## Multiple-zeta boundary

The only depth-greater-than-one boundary constant through weight eight is

\[
\zeta(5,3)=\sum_{n>m\ge1}n^{-5}m^{-3}.
\]

It is kept distinct from the ordinary and Hurwitz zeta functions. Its evaluation has a separate [analytic derivation](four-loop-scan/mzv53.md), [executable implementation](four-loop-scan/mzv53.py), and [Arb enclosure](four-loop-scan/mzv53.json). The certified enclosure radius is below \(1.66\times10^{-207}\), using an explicit Euler–Maclaurin remainder bound and ball arithmetic for finite calculations. The boundary preparation uses 160 decimal digits.

Exact projection of the source data gives

\[
\mathcal E^{(4)}(1,1,1)
=-\frac{5477}{350}\zeta_2^4-\frac32\zeta_2\zeta_3^2
-\frac52\zeta_3\zeta_5+\frac32\zeta(5,3)
\simeq-121.194212419612217935854074889.
\]

Because this MZV first occurs at weight eight, it affects the four-loop function value but none of its nonzero kinematic derivatives, which are determined by lower-weight coproduct data.

## Boundary-parser correction

Before integration of this batch, a concrete parser error was identified: splitting a Mathematica number at its precision backtick discarded a scientific-notation exponent appearing after the precision, for example the `*^6` in ``3.635948...`160.*^6``. The shared [number parser](mathematica_number.py) now removes precision metadata while preserving the exponent; six regression cases cover positive and negative exponents, precision and accuracy marks, and ordinary decimal notation.

The format inspection found 28 affected source rows, all at weight eight. The three-loop boundary export contains no such exponent-form strings, and the four-loop boundary through weight seven is unchanged. The differential matrices are unchanged, and the projected top state has no outgoing dependency. Consequently the error changes only the four-loop additive constant. [repair_boundary.py](four-loop-scan/repair_boundary.py) shifted the top transported value and the degree-zero jet coefficient by approximately \(-121.250652678315560162381780191\), preserving all 164 nonzero derivative coefficients. The [correction audit](four-loop-scan/boundary-correction.json) records the affected indices, old and corrected values, exact boundary formula, and checked scope. The corrected function value remains positive, so the 165-coefficient sign result above is unchanged. The current saved system and run records include the correction.

## Accuracy and limitation

The amplitude transport used 90 decimal digits and local Taylor order 120. Its [run record](four-loop-scan/diagonal-point.json) retains every basis value and segment diagnostic. The largest imaginary residual over the 442 transported states is approximately \(5.09\times10^{-59}\); the largest imaginary part among the amplitude jets is approximately \(2.36\times10^{-61}\). The simultaneously reconstructed one-, two-, and three-loop values agree with the previously obtained values to the displayed precision, supporting the extension's normalization and branch choice.

Only the MZV boundary constant has a certified enclosure. The later amplitude continuation and jet arithmetic use arbitrary precision without rigorous truncation or rounding enclosures. Their last-term and imaginary-residual diagnostics do not by themselves constitute error bounds. The positive numerical coefficients are therefore finite exploratory evidence, not a proof of their signs as exact real numbers.

## Reproduction

From the repository root:

```sh
WolframKernel -script research/six-point-complete-monotonicity/work/four-loop-scan/extract.wl
uv run research/six-point-complete-monotonicity/work/four-loop-scan/mzv53.py
uv run research/six-point-complete-monotonicity/work/four-loop-scan/prepare_boundary.py
uv run research/six-point-complete-monotonicity/work/four-loop-scan/diagonal.py \
    --x 0.1 --digits 90 --order 120
uv run research/six-point-complete-monotonicity/work/four-loop-scan/mixed_jet.py --order 8
```

The scripts declare their Python dependencies for `uv run`. The MZV evaluator pins `python-flint==0.9.0`; the transport and jet code use `mpmath`.

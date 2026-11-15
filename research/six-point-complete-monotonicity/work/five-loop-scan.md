# Full five-loop derivative exploration

## Result

All 84 signed Taylor coefficients through total derivative order six at \((0.1,0.1,0.1)\) are strictly positive. They comprise one function value, 18 pure derivatives, 45 derivatives involving exactly two variables, and 20 involving all three variables. Symmetry-related coefficients are counted separately; no zero coefficient was observed. The complete output is [mixed-jet.json](five-loop-scan/mixed-jet.json).

The physical amplitude value is

\[
\mathcal E^{(5)}(0.1,0.1,0.1)
=-9489.437161195335229887789705111307386792999898682\ldots.
\]

For the scaled signed coefficients defined below,

\[
C_{111}=835.516634610114136775784590663437754840243861,
\qquad
C_{222}=211.431865081637446576389862305509912909254314.
\]

The latter is the minimum coefficient in this finite set. This bounded test found no counterexample to the requested five-loop signs; it does not establish complete monotonicity.

## Scope

This calculation evaluates the actual five-loop BDS-like amplitude at the single interior point \((u,v,w)=(0.1,0.1,0.1)\), then constructs independent-variable Taylor jets through total degree six. It uses the source normalization

\[
\mathcal E^{(5)}=\frac{\mathtt{euvw[5]}}{32}
=\frac{G[10,1]}{65536}.
\]

The sign-tested coefficients are

\[
C_{ijk}=[s^it^jr^k]\bigl[-\mathcal E^{(5)}\bigr](0.1(1-s),0.1(1-t),0.1(1-r))
=\frac{(-1)^{5+i+j+k}10^{-(i+j+k)}}{i!j!k!}
\partial_u^i\partial_v^j\partial_w^k\mathcal E^{(5)}(0.1,0.1,0.1).
\]

The target is the specified amplitude itself. No logarithmic coefficient, small-cross-ratio approximation, or additional normalization enters this computation.

## Source and implementation

The input is the unchanged [official Steinmann coproduct file](https://s3df.slac.stanford.edu/people/lance/Steinmann/hexagon_coproducts_5loops.m), locally preserved as [hexagon_coproducts_5loops.m](three-loop/hexagon_coproducts_5loops.m). The [three-loop note](three-loop-scan.md) derives the rational Fuchsian diagonal transport and the weight-recursive full mixed-jet construction. This extension retains those methods in its own [directory](five-loop-scan/), leaving the previous three- and four-loop artifacts unchanged.

[extract.wl](five-loop-scan/extract.wl) exports all nine exact letter matrices and exact boundary expressions through weight ten to [system-exact.json](five-loop-scan/system-exact.json). Raw basis dimensions are

\[
(1,3,6,13,27,54,112,225,72,24,6),
\]

giving 543 states. [prepare_boundary.py](five-loop-scan/prepare_boundary.py) evaluates the separate genuine MZVs and projects the highest-weight block to the physical five-loop amplitude. The prepared [system.json](five-loop-scan/system.json) has 538 states. Its sole weight-ten state at flattened index 537 is \(\mathcal E^{(5)}\), rather than the source's unscaled \(G[10,1]\); every lower-weight index retains the original ordering. In particular, this extension needs the full weight-eight basis, not only its physical four-loop projection.

[diagonal.py](five-loop-scan/diagonal.py) transports from the supplied \((1,1,1)\) boundary using \(t=\sqrt{1-4x}\). Its four rational-kernel residues lower transcendental weight, and their eleventh powers vanish. The regular-singular initial recurrence therefore uses the finite nilpotent inverse through degree ten. [mixed_jet.py](five-loop-scan/mixed_jet.py) subsequently constructs genuine independent-variable derivatives from the transported interior basis.

The boundary parser is the previously repaired [Mathematica real-number parser](mathematica_number.py), which preserves scientific exponents following precision metadata. In this export, scientific notation occurs in 28 weight-eight rows and four weight-ten rows; these are all parsed by that routine. The physical highest-weight boundary is additionally matched to the explicit expression below.

## Multiple-zeta boundary

Inspection of the complete boundary through weight ten finds exactly two genuine depth-two values,

\[
\zeta(5,3)=\sum_{n>m\ge1}n^{-5}m^{-3},\qquad
\zeta(7,3)=\sum_{n>m\ge1}n^{-7}m^{-3}.
\]

The [existing \(\zeta(5,3)\) certificate](four-loop-scan/mzv53.md) is reused unchanged. The new [\(\zeta(7,3)\) derivation](five-loop-scan/mzv73.md), [implementation](five-loop-scan/mzv73.py), and [enclosure](five-loop-scan/mzv73.json) use an Euler–Maclaurin tail with an explicit remainder bound and Arb arithmetic. Its enclosure radius is below \(1.63\times10^{-213}\). Neither MZV is identified with the Hurwitz zeta function at the same pair of arguments.

The exact physical boundary is

\[
\begin{aligned}
\mathcal E^{(5)}(1,1,1)={}&
\frac{379957}{5775}\zeta_2^5+\frac{29}{5}\zeta_2^2\zeta_3^2
-\frac{111}{8}\zeta_5^2-\frac{63}{2}\zeta_3\zeta_7\\
&+12\zeta_2\zeta_3\zeta_5
-\frac32\zeta_2\zeta(5,3)-6\zeta(7,3).
\end{aligned}
\]

It is approximately 786.401515765155. The preparation code compares this explicit expression with the source projection at 160-digit precision. The \(\zeta(7,3)\) contribution first appears at weight ten, so it affects only the five-loop additive constant; \(\zeta(5,3)\) already enters lower-weight basis functions needed for five-loop derivatives.

## Limitation

The [transport record](five-loop-scan/diagonal-point.json) uses 90 decimal digits and local Taylor order 120. The largest imaginary residual over all 538 states is approximately \(9.68\times10^{-56}\); among the five-loop Taylor coefficients it is approximately \(5.52\times10^{-60}\). The lower-loop values reconstructed in the same run agree with the completed records, including the corrected four-loop value 1359.921219659420109798695365399305759312550257753 at this point. The recorded transport time is approximately 208 seconds, followed by 17 seconds for the jets.

The isolated MZV constants have certified enclosures. The subsequent amplitude transport and mixed-jet arithmetic use arbitrary precision without rigorous truncation and rounding enclosures. The recorded last-term norms and imaginary residuals are diagnostics, not certified error bounds. A finite set of positive numerical coefficients cannot prove complete monotonicity at five loops or at all loops.

## Reproduction

From the repository root:

```sh
WolframKernel -script research/six-point-complete-monotonicity/work/five-loop-scan/extract.wl
uv run research/six-point-complete-monotonicity/work/five-loop-scan/mzv73.py
uv run research/six-point-complete-monotonicity/work/five-loop-scan/prepare_boundary.py
uv run research/six-point-complete-monotonicity/work/five-loop-scan/diagonal.py \
    --x 0.1 --digits 90 --order 120
uv run research/six-point-complete-monotonicity/work/five-loop-scan/mixed_jet.py --order 6
```

The existing `four-loop-scan/mzv53.json` is an input. The scripts declare their Python dependencies for `uv run`; the MZV evaluator pins `python-flint==0.9.0` and the amplitude evaluator uses `mpmath`.

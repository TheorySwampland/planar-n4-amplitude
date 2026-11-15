# Four-loop cube derivative diagnostic

## Result and scope

At \((u,v,w)=(0.9,0.9,0.9)\), the function

\[
H=-\partial_u\partial_v\partial_w\mathcal E^{(4)}
\]

and all its sampled signed derivatives through two additional derivative orders are positive. This is ten coefficients in total: the value, three first derivatives, three pure second derivatives, and three mixed second derivatives. No zero or negative coefficient was observed. The complete output is [mixed-jet.json](four-loop-cube/mixed-jet.json).

\[
H(0.9,0.9,0.9)
=34.41775417271881159506649124100022603974699\ldots.
\]

This point lies inside the unit cube but **outside both the original domain \(P\) and the simplex \(S\)**. Its coordinate sum is 2.7 and \(\Delta=-0.026\). The test challenges a stronger cube-wide strategy for the nonzero derivative signs; it is not a sample of the original amplitude proposition. No obstruction to that stronger mixed-derivative strategy was found at this point.

For the negative-displacement Taylor variables \(u=0.9(1-s)\), \(v=0.9(1-t)\), \(w=0.9(1-r)\), the four symmetry classes of coefficients of \(H\) are:

| Degree, including permutations | Multiplicity | Signed scaled coefficient, approximately |
| --- | --- | --- |
| \((0,0,0)\) | 1 | 34.4177541727188115951 |
| \((1,0,0)\) | 3 | 38.9915343110439478945 |
| \((2,0,0)\) | 3 | 46.5001982730927543746 |
| \((1,1,0)\) | 3 | 39.7083733361697425814 |

The amplitude itself is approximately \(-112.9559879945951567505\) there. Thus this diagnostic does not assert full CM of \(\mathcal E^{(4)}\) on the cube, including its value. It concerns only the specified full-support derivative and its further derivatives.

## Exact normalization and input

The source coefficient is exactly

\[
\mathcal E^{(4)}=\mathtt{euvw[4]}/16.
\]

The unchanged [prepared four-loop system](four-loop-scan/system.json) has 442 states. Its final state at flattened index 441 is the physical four-loop amplitude, and its lower-weight states retain the original author-basis ordering. The [raw exact export](four-loop-scan/system-exact.json) remains available for the parallel symbolic line and face analyses.

The corrected physical boundary is

\[
\mathcal E^{(4)}(1,1,1)
=-\frac{5477}{350}\zeta_2^4-\frac32\zeta_2\zeta_3^2
-\frac52\zeta_3\zeta_5+\frac32\zeta(5,3).
\]

The genuine \(\zeta(5,3)\) input and the repaired [Mathematica number parser](mathematica_number.py) are inherited from the completed four-loop calculation. No boundary constant is reevaluated, no further normalization is introduced, and no previous \((0.1,0.1,0.1)\) jet is repeated.

## Continuation and coefficient shift

[transport.py](four-loop-cube/transport.py) uses one short Taylor segment in the existing rational diagonal coordinate:

\[
x=\frac{1-t^2}{4},\qquad
t=i\sqrt3\longrightarrow i\sqrt{2.6}.
\]

The Euclidean branch has

\[
\sqrt\Delta=(1-x)t=+0.1i\sqrt{2.6}.
\]

The segment avoids the discriminant-zero point. The regular-singular starting values are the supplied \((1,1,1)\) data, and the finite nilpotent recurrence is the same established four-loop construction.

[mixed_jet.py](four-loop-cube/mixed_jet.py) builds the independent-variable amplitude jet through total degree five, then extracts only the ten requested coefficients of \(H\). If

\[
c_{ijk}=[s^it^jr^k]\mathcal E^{(4)}
\bigl(u_0(1-s),v_0(1-t),w_0(1-r)\bigr),
\]

then the exact normalization is

\[
\boxed{
[s^it^jr^k]H
\bigl(u_0(1-s),v_0(1-t),w_0(1-r)\bigr)
=\frac{(i+1)(j+1)(k+1)}{u_0v_0w_0}
c_{i+1,j+1,k+1}.
}
\]

The three coordinate derivatives each supply a minus sign, and the defining minus sign of \(H\) cancels their product. This factor retains both the factorial ratios and the separate coordinate scales. The square-root branch in the full three-variable jet is explicitly checked to have positive imaginary part.

## Accuracy and limitation

The [transport record](four-loop-cube/point.json) uses 90 decimal digits and Taylor order 80. The single segment took approximately 6.9 seconds, and the independent jet took approximately 3.5 seconds. The last retained transport-term norm is approximately \(5.07\times10^{-95}\); the largest imaginary residual among the reported \(H\) coefficients is approximately \(3.87\times10^{-85}\).

These diagnostics are not rigorous truncation or rounding enclosures. The positive finite sample supplies numerical evidence only. Because every requested sign was positive and well separated from zero, no targeted precision repeat or additional point was evaluated.

## Reproduction

From the repository root:

```sh
uv run research/six-point-complete-monotonicity/work/four-loop-cube/transport.py \
    --digits 90 --order 80
uv run research/six-point-complete-monotonicity/work/four-loop-cube/mixed_jet.py --extra-order 2
```

Both scripts declare `mpmath` for `uv run`. Previous source, system, boundary, and scan files remain unchanged.

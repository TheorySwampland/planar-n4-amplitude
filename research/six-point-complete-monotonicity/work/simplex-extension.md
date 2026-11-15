# Simplex-extension diagnostic

## Result and scope

At \((u,v,w)=(0.32,0.32,0.32)\), all 84 signed Taylor coefficients of the full three-loop amplitude through total derivative order six are strictly positive. They comprise one value, 18 pure derivatives, 45 derivatives involving exactly two variables, and 20 involving all three variables. The complete numerical output is [mixed-jet.json](simplex-extension/mixed-jet.json).

This point lies in the positive simplex

\[
S=\{u,v,w>0:\ u+v+w<1\},
\]

but **outside the original target domain \(P\)**: the coordinate sum is 0.96 and \(\Delta=-0.129472\). This is a diagnostic of a possible extension to \(S\), motivated by the domain of the current positive-kernel arguments. Its positive result leaves that extension viable at this sampled point. It neither proves the extension nor adds an in-domain sample to the original proposition.

The value in the prescribed coupling convention is

\[
\mathcal E^{(3)}(0.32,0.32,0.32)
=-25.14590226145121172925884477533195794435450691\ldots.
\]

Define

\[
C_{ijk}=[s^it^jr^k]\bigl[-\mathcal E^{(3)}\bigr]
\bigl(x(1-s),x(1-t),x(1-r)\bigr),\qquad x=0.32.
\]

Then \(C_{ijk}=(-1)^{3+i+j+k}x^{i+j+k}\partial_u^i\partial_v^j\partial_w^k\mathcal E^{(3)}/(i!j!k!)\). In particular,

\[
C_{111}=4.18706276004062902490251989701089148989352259,
\qquad
C_{222}=0.535008032987613651972242769751017846385433488.
\]

The latter is the minimum among the 84 coefficients. No zero coefficient was observed.

## Branch and continuation

[transport.py](simplex-extension/transport.py) reuses the exact non-cosmic three-loop differential system and supplied \((1,1,1)\) boundary values from [the existing evaluator](three-loop-scan.md). Its rational coordinate satisfies

\[
x=\frac{1-t^2}{4},\qquad y_u=y_v=y_w=\frac{1-t}{1+t}.
\]

The path runs directly along the imaginary axis,

\[
t=i\sqrt3\longrightarrow i\sqrt{0.28}.
\]

It does not pass through \(t=0\), so no discriminant-zero crossing is needed. This selects

\[
\sqrt\Delta=(1-x)t
=+i\sqrt{0.129472}
\simeq0.359822178304784320308219742495\,i.
\]

The independent-variable [mixed-jet evaluator](simplex-extension/mixed_jet.py) explicitly checks that the square-root constant has positive imaginary part for this negative-discriminant point. Parity-odd basis functions can be imaginary on this branch; the physical amplitude and its derivatives are real. The reality diagnostics therefore concern the amplitude, not the magnitudes of imaginary parity-odd basis values.

The source coefficient remains \(\mathcal E^{(3)}=\mathtt{euvw[3]}/8\), with no further normalization. After transport, the saved [system.json](simplex-extension/system.json) and [point.json](simplex-extension/point.json) use the established 105-state projection whose final state is the physical three-loop amplitude. All independent derivatives are constructed from the full three-variable letters; they are not inferred from derivatives along the diagonal path.

## Accuracy and limitation

The transport used 90 decimal digits and local Taylor order 120, requiring four segments and approximately 7.5 seconds. The full degree-six jet took less than one second. The reconstructed two-loop value agrees with the direct GSVV formula at this same point within approximately \(2.56\times10^{-63}\), supporting the new complex-branch continuation. The largest imaginary residual among the three-loop signed coefficients is approximately \(8.30\times10^{-89}\).

These are numerical diagnostics, not rigorous truncation or rounding enclosures. The isolated finite positive sample does not establish complete monotonicity on \(S\). A sign failure here would have concerned the enlarged-domain assertion rather than the original claim on \(P\); no such failure was found.

## Reproduction

From the repository root:

```sh
uv run research/six-point-complete-monotonicity/work/simplex-extension/transport.py
uv run research/six-point-complete-monotonicity/work/simplex-extension/mixed_jet.py --order 6
```

The scripts declare `mpmath` for `uv run`. The original three-loop source, prior transport data, and prior scan artifacts remain unchanged. Only this single three-loop point was evaluated.

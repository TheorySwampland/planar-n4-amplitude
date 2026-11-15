# Finite even coefficient alphabet

The regulator-free weight-four even coefficients retain conic dependence, unlike two of the simpler single-logarithm coefficients. An exact invertible letter change nevertheless reduces their size and turns four additional quadratic factors in \(x\) into affine functions of the original longitudinal variable \(\tau\). These finite tensors are inputs for the weight-five source integration, not evaluations of that integral.

## Additional longitudinal letter

Use \(s=1-u\), \(w=1-u-v\), and

\[
D=(w-vx)(x+u),\qquad
\tau=\frac{(vx-uw)(x+1)}{D}.
\]

The existing [single-logarithm reduction](qbar-single-log-even.md) rewrites the old factors \(x,x+1,Q_1,Q_2\) in terms of \(\tau,1+\tau,\tau+u,1+u\tau\), the external letters, and three complementary conic directions. At weight four the additional factors numbered 15–18 in the zero-based source basis also occur. Direct substitution gives the exact polynomial identities

\[
\begin{aligned}
P_{15}&=D\,[u\tau+u+v],\\
P_{16}&=-D\,[u+(1-v)\tau],\\
P_{17}&=-D\,[u+(1-v)^2\tau],\\
P_{18}&=-D\,[u\tau+(u+v)^2].
\end{aligned}
\tag{1}
\]

Here \(P_i\) denotes the polynomial recorded at index \(i\) in `qbar-source-assembly.json["basis"]`. Equation (1) can also be verified simply by clearing the displayed denominator and expanding. In logarithmic notation every replacement is therefore the corresponding new affine letter plus \([x+u]+[vx-w]\); the constant sign has zero maximal symbol.

Their longitudinal poles are

\[
-\frac{u+v}{u},\qquad -\frac{u}{1-v},\qquad
-\frac{u}{(1-v)^2},\qquad -\frac{(u+v)^2}{u}.
\]

They are rational in the external kinematics and strictly negative on the open simplex. This observation does not make the complete tensors rational in \(\tau\): the complementary letters \(x+u,vx-w,vx-uw\) and the Gram factor remain.

## Exact tensor reduction

The complete finite coefficients \(E_{i,0}\) are taken from [qbar-source-assembly.json](qbar-source-assembly.json); the previously unused cyclic coefficient \(E_{3,0}\) comes from [qbar-cyclic-relation.json](qbar-cyclic-relation.json). The source convention is

\[
E_i=\sum_{k=0}^2\frac{\log^k\epsilon}{k!}E_{i,k}.
\]

No regulator-logarithm tensor is recomputed here. The exact reduction of the \(k=0\) coefficient gives:

| Component | Original words | Reduced words | Words retaining a conic letter | Words containing the Gram letter |
| --- | ---: | ---: | ---: | ---: |
| \(E_{1,0}\) | 11571 | 5080 | 2295 | 160 |
| \(E_{2,0}\) | 6253 | 2202 | 1234 | 80 |
| \(E_{3,0}\) | 5984 | 2141 | 1260 | 80 |
| \(E_{4,0}\) | 11262 | 4353 | 1855 | 140 |

The conic count includes the Gram letter and the three complementary directions. It is a diagnostic of this explicitly specified basis, not a basis-independent count of nonclassical functions. The part with conic words removed is not asserted to be an integrable symbol by itself.

In every even coefficient, the Gram letter occurs only in tensor slot three, with slots numbered one through four. It never occurs as the first or final entry. This restricts its possible weight-four function representation and motivates the triangle-function decomposition being pursued separately. The new affine letters in (1) likewise never occur as final entries of these tensors; their slot counts are retained in the JSON.

The first and fourth even coefficients require the first two new affine arguments in (1); the middle two additionally require the squared arguments. The complete reduced alphabets, final-entry counts, exact rational coefficients, and forward and inverse letter maps are stored in [qbar-finite-even.json](qbar-finite-even.json).

## Reproduction and use

```sh
uv run research/antipodal-amplitude-duality/work/qbar-finite-even.py
```

The script uses rational arithmetic only. For every component it applies the inverse letter substitution and requires exact reconstruction of the original tensor. Thus no conic direction is projected out by the reduction. Coefficients in the output are already normalized rational strings.

The new affine-pole metadata can be used directly by an integration routine after an integrable function component has been isolated. A joint linearization of the full mixed \(\tau,x\) alphabet, or an exact function decomposition that removes its overlap, remains necessary. No integrated finite source, endpoint matching, or all-loop identity follows from this alphabet calculation alone.

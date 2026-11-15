# Collinear coefficient relation and longitudinal reflection

The unused third cyclic even coefficient supplies an exact simplification of the remaining source. At leading power in the transverse regulator, the full weight-four symbols satisfy

\[
E_2+E_3+T_1=0.
\tag{1}
\]

Here \(E_i\) is the two-loop parity-even NMHV coefficient in cyclic channel \(i\), and \(T_i\) is the corresponding triangle coefficient, with the conventions of [qbar-source-assembly.md](qbar-source-assembly.md). This relation holds separately for every power of \(\log\epsilon\). It removes the first triangle coefficient as an independent function of the bulk source. It does not determine endpoint-region terms or prove the all-loop duality.

## New cyclic coefficient

[qbar-cyclic-relation.py](qbar-cyclic-relation.py) applies the recorded ambient cyclic map twice to the independently supplied even coefficient tensor, before taking the fixed-edge normal-cone pullback. It does not rotate an already restricted function. The four tensor contractions give intermediate word counts

\[
9794\longrightarrow14907\longrightarrow21036\longrightarrow11831\longrightarrow7794.
\]

The final tensor is \(E_3\). Using the convention

\[
E_i=\sum_{k=0}^2\frac{\log^k\epsilon}{k!}E_{i,k},
\]

its coefficient counts are:

| Coefficient | Weight | Original factor-basis words | Reduced longitudinal-basis words |
| --- | ---: | ---: | ---: |
| \(E_{3,0}\) | 4 | 5984 | 2481 |
| \(E_{3,1}\) | 3 | 400 | 136 |
| \(E_{3,2}\) | 2 | 35 | 6 |

All 7794 words cancel in (1) against the existing \(E_2\) and \(T_1\) tensors. The relation has zero residual at each logarithmic order as well. The reduced single-logarithm tensor retains 54 words involving complementary conic letters, so replacing \(T_1\) by \(-E_2-E_3\) reduces the number of independent functions without itself removing the conic dependence.

The highest-logarithm coefficient has the simple representative

\[
E_{3,2}\simeq-j(u\tau),\qquad
j(z)=-\log^2z-4\operatorname{Li}_2(-z),
\]

where \(\simeq\) denotes equality of maximal symbols. The exact normalized tensors, including the full single-logarithm coefficient, are in [qbar-cyclic-relation.json](qbar-cyclic-relation.json).

## Regulator-corrected reflection

Define the involution

\[
\iota:(u,v,w,x)\longmapsto(u,w,v,u/x).
\]

The rational parametrization in [collinear-root.md](collinear-root.md) gives \(\tau\mapsto1/\tau\). For the triangle roots it gives \(a\mapsto1-b\), \(b\mapsto1-a\). Every factor in the recorded twenty-letter longitudinal/kinematic basis maps multiplicatively into the same basis.

The transverse regulator must also transform. The ordinary collinear invariant satisfies \(u_3\sim\epsilon^2w\), whereas the reflected convention has \(u_3\sim\epsilon'^2v\). Hence the leading regulator change is

\[
\epsilon'=\epsilon\sqrt{w/v},\qquad
\log\epsilon'=\log\epsilon+L,\qquad
L=\tfrac12\log(w/v).
\]

Let \(\widehat\iota\) denote this extended map. Direct tensor substitution gives the exact full weight-four identities

\[
\widehat\iota(E_2)=E_3,\qquad
\widehat\iota(E_1)=E_4,\qquad
\widehat\iota(T_1)=T_1,\qquad
\widehat\iota(T_2)=T_2.
\tag{2}
\]

The script derives the multiplicative factor map by exact rational factorization and verifies all four identities; each residual is zero. The JSON records the complete logarithmic matrix, including the regulator row. These statements concern the leading normal-cone symbols, not equality of the finite-regulator paths beyond leading power.

For example, (2) implies

\[
E_{3,1}=\iota(E_{2,1})+L\,\iota(E_{2,2}),
\qquad
E_{3,2}=\iota(E_{2,2}),
\]

and

\[
E_{3,0}=\iota(E_{2,0})+L\,\iota(E_{2,1})
+\frac{L^2}{2}\iota(E_{2,2}).
\]

Products here mean the shuffle product at symbol level. Since \(T_{2,2}=0\), the second triangle single-logarithm coefficient is invariant under \(\iota\) without a lower-weight correction.

## Source regrouping

Put \(s=1-u=v+w\), \(\alpha=1/(sv)\), \(\beta=1/(sw)\), and

\[
R(x)=\frac{(x+1)(x+u)}{(vx-uw)(vx-w)}.
\]

Using (1), the five-kernel source one-form becomes

\[
\begin{aligned}
\Omega={}&\alpha\left[
E_1\{-d\log\tau+2d\log(\tau+u)\}-E_2d\log\tau\right]\\
&+\beta\left[
E_4\{-d\log\tau+2d\log(1+u\tau)\}+E_3d\log\tau\right]\\
&+(\alpha+\beta)T_2d\log R(x).
\end{aligned}
\tag{3}
\]

The identity \(\alpha+\beta=1/(vw)\) fixes the last coefficient. Formula (3) applies separately to the regulator-logarithm coefficients. It leaves one independent conic even coefficient and its reflected image, together with the second triangle coefficient. The first triangle no longer needs an independent integration.

Under \(\widehat\iota\), the first two brackets exchange, \(\alpha\) and \(\beta\) exchange, and \(R(x)\) is invariant. Thus the bulk source one-form in (3) is invariant under the combined reflection. This is a statement about the differential form, including its orientation, rather than equality of its scalar density under \(\tau\mapsto1/\tau\).

## Integral covariance and a diagonal benchmark

Let \(\mathcal J_k(u,v,w;\delta)\) be the integral of the coefficient of \(\log^k\epsilon/k!\) in (3) over the common reciprocal interval \(\delta<\tau<1/\delta\). The interval is reversed by \(\tau\mapsto1/\tau\), so (2)–(3) imply the maximal-symbol relation

\[
\mathcal J_k(u,v,w;\delta)=
-\sum_{j=k}^2\frac{L^{j-k}}{(j-k)!}
\mathcal J_j(u,w,v;\delta).
\tag{4}
\]

In particular, at \(v=w\) one has \(L=0\), and every coefficient integral has zero maximal symbol for any such finite cutoff. For the single-logarithm source this is a zero weight-four symbol, before taking the cutoff to zero. It supplies an exact symmetric-line benchmark for the conic integration, without evaluating \(\mathcal Q_3\) separately.

For generic \(v,w\), (4) is a covariance constraint rather than a cancellation theorem. Once the known maximal-symbol endpoint limit of \(\mathcal J_2\) is used, the leading endpoint expansion of \(\mathcal J_1\) is antisymmetric under \(v\leftrightarrow w\), including any remaining cutoff logarithms. A moving \(x\) cutoff must be transformed consistently before applying (4); equal numerical \(x\)-cutoffs are not automatically mapped into equal numerical cutoffs by \(x\mapsto u/x\).

The omitted nonlinear BDS term, nonuniform transverse endpoint regions, function-level constants, and physical contour matching remain outside this result. A vanishing bulk symbol on \(v=w\) does not establish the two-variable physical identity.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/qbar-cyclic-relation.py
```

The script uses the existing exact source tensors and cyclic map, computes only the previously unused third cyclic coefficient, derives the reflection factor matrix, and writes the new relation data. SymPy 1.14.0 is declared in its `uv` metadata. No shared source tensor or previous result is overwritten.

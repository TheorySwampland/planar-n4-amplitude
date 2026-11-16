# All first-moment combinations

Research date: 2026-11-15. **For the fixed reference rung orientation, every nonzero constant linear combination \(\alpha h_{10}+\beta h_{01}\) fails the necessary complete physical hexagon-space equations, already at maximal-symbol level.** Here \(h_{pq}=[s^pt^q]\mathcal J_W(s,t;u,v,w)\) retains the same orientation throughout. In particular, the centered direction \(h_{10}-\tfrac12h_{01}\) does not survive. This conclusion uses the saved full-function and maximal-symbol matrices; no differential construction or function evaluation is repeated.

## Why the joint test is needed

Separate inconsistencies of \(Ac=b_{10}\) and \(Ac=b_{01}\) do not exclude \(Ac=\alpha b_{10}+\beta b_{01}\). Indeed, the first retained full-function witness has source image \((-25/18,-25/9)\), which vanishes on the centered direction. That one witness therefore does not answer the combination question.

The relevant map is

\[
T:\mathbb Q^2\longrightarrow\operatorname{coker}A,
\qquad T(\alpha,\beta)=[\alpha b_{10}+\beta b_{01}].
\]

Its rank equals

\[
\operatorname{rank}[A,b_{10},b_{01}]-\operatorname{rank}A.
\]

The same characterization applies over any constant-field extension: the rational certificates below force both coefficients individually to vanish.

## Exact result

| Saved system | Matrix size | \(\operatorname{rank}A\) | Joint augmented rank | \(\operatorname{rank}T\) |
| --- | --- | --- | --- | --- |
| Full function | \(264\times122\) | 121 | 123 | 2 |
| Maximal symbol | \(232\times122\) | 115 | 117 | 2 |

For each system, exact row elimination gives two rational left witnesses. Collecting them into \(\Lambda\) gives the stronger normalized certificate

\[
\boxed{\Lambda A=0_{2\times122},\qquad
\Lambda[b_{10},b_{01}]=I_2.}
\tag{1}
\]

Consequently, any proposed solution of \(Ac=\alpha b_{10}+\beta b_{01}\) would imply

\[
0=\Lambda Ac=\begin{pmatrix}\alpha\\\beta\end{pmatrix},
\]

so

\[
\ker T=\{(0,0)\}.
\]

For the centered direction, the two obstruction values in (1) are exactly \((1,-1/2)\). Neither a homogeneous physical function nor a homogeneous primitive can change them.

The full-function witnesses are each supported on 117 saved rows. Their exact coefficients, zero left images, and identity source images are in [full-basis-combination.json](full-basis-combination.json). The corresponding maximal-symbol witnesses are in [full-basis-combination-symbol.json](full-basis-combination-symbol.json). Both constructors contract their witnesses directly against the saved matrices and verify (1) with exact rational arithmetic. The calculations took approximately nine and seven seconds, respectively.

## Scope

The earlier [individual symbol obstruction](full-basis-symbol-fit.md) is strengthened here to a two-dimensional source-space obstruction. There is no surviving line of first moments whose candidate physical primitive could be extracted from these equations. The only homogeneous coefficient directions of the symbol ansatz are the seven zero-symbol period products, which do not affect (1).

This continues to exclude the complete **physical first-entry** hexagon symbol space and its lower products. It does not establish a new alphabet letter: a larger symbol algebra with nonphysical first entries could still be relevant. Nor does this calculation evaluate the weighted degree-two integral or infer its classification solely from these first-moment failures.

The source plane in this test contains only the two first moments of one fixed rung orientation. It does not include combinations across cyclic orientations, higher-degree moments, or kinematics-dependent coefficient functions. Such combinations can have additional cancellations. The positive weighted family as a whole is therefore not excluded by this result.

There is also no nonzero Mellin tangent direction of this fixed rung that preserves the physical first-entry symbols. Multiplying the family by a kinematics-independent analytic normalization \(a(s,t)\), with \(a(0,0)=1\), changes a first moment only by a constant multiple of \(h_{00}\). Under the intended weight grading, that term has zero length-six maximal symbol: it is a positive-weight period times a weight-five function, or a lower-weight contribution if its coefficient has weight zero. It cannot repair (1). Thus changing only the Mellin ray and such an overall normalization cannot turn this fixed-rung tangent into a physical hexagon deformation. This statement does not address quadratic or cross-orientation cancellations.

## Reproduction

```sh
uv run python research/six-point-complete-monotonicity/work/physical-log-moment/full-basis-combination.py
uv run python research/six-point-complete-monotonicity/work/physical-log-moment/full-basis-combination-symbol.py
```

The only mathematical inputs to these calculations are the two saved coefficient matrices, whose hashes are retained with the certificates. The source coaction, algebraic differential coefficients, and physical seed are not rebuilt.

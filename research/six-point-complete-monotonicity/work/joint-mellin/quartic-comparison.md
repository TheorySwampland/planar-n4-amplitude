# Quartic joint family and the amplitude

Date: 2026-11-15. The complete quartic joint Mellin family does **not** span the four-loop amplitude's required odd weight-seven sector, even after all cyclic double-pentaladders and all lower-weight products are added. The existing fixed primitive witnesses establish this obstruction exactly. The function-level conclusion uses the [homogeneous branch classification](branch-class.md), so it applies to the actual joint integral and is not just a statement about one convenient PDE candidate. It is a failure of this candidate representation, not a monotonicity counterexample. The new derivation awaits independent review.

## Verified input

Let

\[
\mathcal J(s,t)=\sum_{p,q\ge0}J_{pq}s^pt^q,
\qquad T_{pq}=rJ_{pq},\qquad r=\sqrt\Delta.
\]

The five pure degree-four candidates have \((p,q)=(0,4),(1,3),(2,2),(3,1),(4,0)\), and are stored in the corresponding `coefficient-p-q.m` files. Each scalar candidate satisfies all three Horn equations exactly; [identification.json](identification.json) records three zero residuals for each pair. The comparison program requires all five completed verification records before running.

The branch-class theorem proves that the difference between an actual quartic coefficient and its verified pure candidate, after multiplication by \(r\), consists of period constants times proper lower-weight functions. This includes the propagated degree-three corrections. Every length-seven primitive coproduct commutator therefore has the same image on the actual coefficient and its candidate. This statement does not identify their entire normalized basis vectors.

Let \(\Omega^{\rm odd}_{\rm cyc,7}\) be the true nine-dimensional cyclic ladder space from [the source-normalized construction](../four-loop-kernel/ladder-span.md), and let

\[
F_u=C_{y_u}\mathcal E^{(4)},\quad
F_v=C_{y_v}\mathcal E^{(4)},\quad
F_w=C_{y_w}\mathcal E^{(4)},
\qquad \mathcal E^{(4)}=\texttt{euvw[4]}/16.
\]

The amplitude normalization is unchanged.

## Exact primitive comparison

Use the fixed functional

\[
\Lambda_0=[C_u,[C_{1-u},[C_{1-v},[C_{1-u},[C_v,[C_v,C_{y_w}]]]]]],
\]

and its two cyclic rotations \(\Lambda_1,\Lambda_2\), as defined in [odd-structure.md](../four-loop-kernel/odd-structure.md). Each annihilates every cyclic ladder and every product of lower positive weights totaling seven. The all-products statement follows because a length-seven Lie commutator of the coproduct derivations is itself a derivation of degree \(-7\).

The entire candidate image matrix is exactly zero:

\[
\boxed{
\left(\Lambda_aT_{pq}^{\rm cand}\right)_
{a=0,1,2;\ (p,q)=(0,4),(1,3),(2,2),(3,1),(4,0)}
=0_{3\times5}.
}
\]

By the branch-class theorem, the same matrix vanishes for the actual normalized joint coefficients \(T_{pq}\). In contrast,

\[
\boxed{
\left(\Lambda_aF_b\right)_{a=0,1,2;\ b=u,v,w}
=\frac1{256}
\begin{pmatrix}
-1&1&0\\
0&-1&1\\
1&0&-1
\end{pmatrix}.
}
\]

This rank-two difference proves

\[
\boxed{
F_u,F_v,F_w\notin
\Omega^{\rm odd}_{\rm cyc,7}
+\operatorname{span}\{T_{04},T_{13},T_{22},T_{31},T_{40}\}
+\mathcal P_7,
}
\]

where \(\mathcal P_7\) is the span of all lower-weight products of total weight seven. Each target is excluded individually, and their classes require at least two independent further directions in the quotient. All spans here use constant scalar coefficients in the graded pure-function algebra.

There is no need to search for a new functional: the previously established amplitude witness already annihilates the proposed enlargement.

## Full-vector ranks

The finite rational comparison before quotienting by lower products gives:

| Space of supplied pure vectors | Rank |
| --- | --- |
| Nine cyclic ladders | 9 |
| Five quartic joint candidates | 5 |
| Ladders and joint candidates together | 12 |
| Previous space plus \(G[7,196]\) | 12 |
| Previous space plus any one of \(F_u,F_v,F_w\) | 13 |
| Ladders, joint candidates, and all three targets | 15 |

The optional \(G[7,196]\) direction therefore does not repair even the bare vector-span failure. The primitive zero/nonzero comparison is stronger than these ranks because it also excludes arbitrary lower products and is unchanged by the physical homogeneous corrections.

The rank twelve of the combined candidate space is not a count of primitive classes. Likewise, vanishing under these three particular witnesses does not assert that every joint quartic coefficient is decomposable; it states that the family has zero image in the amplitude-detecting quotient measured here.

## Positive raw representatives

At total Mellin degree four, replacing the gamma-normalized coefficients by raw logarithmic moments changes them only by positive-weight period constants multiplying lower-degree moments. The branch analysis and uniform grading make those changes lower products after multiplication by \(r\). Consequently all three witnesses also annihilate every homogeneous quartic polynomial in the two odd-parameter log ratios lifted through the common scalar-hexagon measure.

In particular, the positive representatives \(X^2Y^2\), \(Y^2(X+Y)^2\), and \(X^2(X+Y)^2\) from [joint-mellin.md](../joint-mellin.md) cannot supply the missing amplitude classes, even though their raw scalar integrals are CM and their parameter quotient has the same cyclic representation type. Integration and the primitive quotient select a different function subspace. Those positive scalar-kernel results remain valid.

## Ordinary triple derivative

The earlier highest-weight projection remains nonzero after this enlargement. Applying \(\Lambda_0\) to the pure weight-seven factors of the actual \(-\mathcal E^{(4)}_{uvw}\), with algebraic prefactors held fixed, gives

\[
-\frac{(u-v)[\epsilon(1-u-v+2w)+2uvw]}{64r\Delta^2},
\qquad \epsilon=1-u-v-w.
\]

The cyclic witnesses collectively detect every off-diagonal point of \(P\). Thus the same representation obstruction persists in the full-support derivative sector. This is a formal highest-weight projection, not an ordinary differentiation operation preserving signs.

The conclusion excludes this specific joint deformation on the three odd parameters at quartic order. It does not exclude more general parameter insertions, physical rung weights, other integral topologies, or a positive representation of the actual amplitude.

## Reproduction

The fixed cyclic functionals are recorded in [quartic-functional.json](quartic-functional.json). The complete rational matrices, ranks, primitive images, and input hashes are in [quartic-comparison.json](quartic-comparison.json); exact Wolfram matrices are also saved in [quartic-comparison.m](quartic-comparison.m).

```sh
uv run research/six-point-complete-monotonicity/work/joint-mellin/quartic_functional.py
WolframKernel -script research/six-point-complete-monotonicity/work/joint-mellin/quartic_compare.wl
```

The comparison was run after every quartic Horn residual had been recorded as exactly zero. It uses finite rational linear algebra and fixed coproduct functionals, without numerical fitting or a kinematic scan.

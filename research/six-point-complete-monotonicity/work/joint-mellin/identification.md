# Joint Mellin function identification

Research date: 2026-11-15. **The entire quartic joint Mellin family fails to span the required new four-loop amplitude sector, even with cyclic ladders and all lower-weight products admitted.** Exact Horn solutions and the [branch-class theorem](branch-class.md) identify the physical family's primitive images. All three amplitude witnesses vanish on every quartic joint coefficient but are nonzero on the amplitude. The family does generate a new cubic primitive direction, so the failure is not explained by complete collapse into the old one-ratio functions. No numerical function-space fit is used. The derivation awaits independent review.

## Normalized family and coefficient equation

Use exactly [the joint candidate](../joint-mellin.md),

\[
\mathcal J(s,t)=\frac2{\Gamma(1+s)\Gamma(1+t)\Gamma(1-s-t)}
\int d\mu_\alpha\,
\frac{\alpha_1^s\alpha_3^t\alpha_5^{-s-t}}{F^3}.
\]

Let

\[
S_{pq}=[s^pt^q]\mathcal J(s,t),\qquad
T_{pq}=rS_{pq},\qquad r=\sqrt\Delta.
\]

Thus \(S\) is the scalar function and \(T\) its putative pure odd normalization. Negative coefficient indices mean zero. Write \(\theta_u=u\partial_u\), and cyclically. The exact [Horn equations](differential.md) imply

\[
\begin{aligned}
\mathscr L_u S_{pq}&=\theta_u(S_{p-1,q}+S_{p,q-1}),\\
\mathscr L_v S_{pq}&=-\theta_vS_{p,q-1},\\
\mathscr L_w S_{pq}&=-\theta_wS_{p-1,q},
\end{aligned}
\tag{1}
\]

where

\[
\mathscr L_u=\theta_u^2-u(\theta_u+\theta_v+1)(\theta_u+\theta_w+1),
\]

with cyclic definitions of the other operators. The gamma normalization does not alter these kinematic equations, but it does determine their physical solution.

The [Mellin–Barnes representation](mellin-barnes.md) and its [origin coefficients](origin.json) retain that physical branch. The [algebraic hyperlogarithm construction](purity.md) establishes uniform weight \(p+q+3\) in an algebraic MPL algebra. Uniform weight alone is not a basis-membership theorem. For the degrees considered here, the exact pure representatives and branch comparison supply the additional identification modulo lower products; an all-order alphabet claim is not needed.

## Exact low-degree input

The three parameter rays are the established cyclic one-ratio families. Their first and second moments fix all joint coefficients through degree two, including the normalization constants:

\[
T_{00}=G_{3,13},\qquad
T_{10}=-\frac12G_{4,27},\qquad
T_{01}=-\frac12G_{4,26},
\]

\[
T_{20}=\frac14G_{5,51},\qquad
T_{02}=\frac14G_{5,49},\qquad
T_{11}=\frac14(G_{5,49}+G_{5,51}-G_{5,50}).
\tag{2}
\]

The ray orientations are \(\mathcal J(s,0)=J_{-s}(w,u,v)\), \(\mathcal J(0,t)=J_t(u,v,w)\), and \(\mathcal J(s,-s)=J_s(v,w,u)\). [The cubic note](cubic.md) derives these orientations without a new function-basis assumption.

[identify.wl](identify.wl) differentiates (2) using the exact supplied coproducts and the derivative of \(r\). All eighteen coefficient/direction instances of (1) through degree two vanish exactly; [known-ray.json](known-ray.json) records this initial consistency result. These are full rational-function identities, not values sampled at chosen kinematics.

## Finite pure-basis test

At total Mellin degree \(n\), the ansatz is

\[
T^{\rm cand}_{pq}=\sum_{j\in\mathcal I_{n+3}}c_jG_{n+3,j},
\]

with rational constants \(c_j\) and the supplied odd basis indices \(\mathcal I_6=\{100,\ldots,112\}\), \(\mathcal I_7=\{196,\ldots,225\}\). The script computes all three operators on each scalar basis element \(G/r\), clears kinematic denominators, and equates every polynomial coefficient multiplying each lower-weight basis function. It solves the resulting rational linear system and substitutes the solution back into all three full differential expressions.

The cubic operator array is preserved in [horn-operator-6.m](horn-operator-6.m). The quartic calculation uses the more efficient graded reduction below, with [horn-leading-7.m](horn-leading-7.m) and [horn-nullspace-7.m](horn-nullspace-7.m) retaining its two exact operator stages. [identification.json](identification.json) records every solved coefficient, the nullity within the chosen source basis, and the exact full residuals. The `.m` coefficient files store scalar \(S^{\rm cand}_{pq}\), whereas the JSON `T` field stores \(rS^{\rm cand}_{pq}\).

This procedure is an exact solvability test inside a specified function space. A successful solve does not by itself prove equality with the physical integral; an unsuccessful solve would exclude only that supplied basis unless the full relevant function space were separately shown complete.

## Cubic result

All four cubic coefficient equations have solutions in the thirteen-dimensional odd weight-six source basis. Each solve has nullity zero within that basis, and every substituted Horn residual is exactly zero.

Two convenient expressions are

\[
T^{\rm cand}_{03}
=-\frac18\mathcal O^{(1)}_3(u,v,w),
\]

\[
\boxed{
T^{\rm cand}_{12}
=-\frac3{16}\mathcal O^{(1)}_3(u,v,w)
-\frac1{16}\mathcal O^{(1)}_3(v,w,u)
+\frac1{16}\mathcal O^{(1)}_3(w,u,v)
-\frac1{32}G_{6,112}.
}
\tag{3}
\]

[The cubic ladder map](cubic-ladder.md) derives all six cyclic weight-six ladder vectors from the source-normalized weight-seven recursion and proves (3). Its augmented rank is seven, so the extra direction is not in the six-dimensional cyclic ladder span.

The stronger [primitive certificate](cubic-primitive.md) supplies a degree-six Lie derivation \(\Lambda_6\) annihilating that ladder space and every lower-weight product, while

\[
\Lambda_6(G_{6,112})=20,
\qquad
\Lambda_6(T^{\rm cand}_{12})=-\frac58.
\]

The [branch-class theorem](branch-class.md) now transfers this image to the physical coefficient:

\[
\boxed{\Lambda_6\bigl(r[s t^2]\mathcal J\bigr)=-\frac58.}
\]

Thus the joint cubic direction survives integration even modulo the cyclic ladder space and every lower-weight product. This is stronger than the parameter-polynomial dimension count and the large-diagonal nonvanishing test.

## Physical branch and lower products

For example, an addition \(\zeta_3\Phi_6\) to a cubic scalar coefficient solves the homogeneous equations even if that product is absent as a separate direction in the supplied weight-six basis. Such an addition is invisible to \(\Lambda_6\), but its coefficient must be fixed for a full-function identity. The finite matrix's trivial nullspace alone would not control these corrections.

The separate branch argument uses the exact Mellin–Barnes power-log expansion and classifies the common homogeneous system. Its eight solutions are normalized local monodromies of \(\Phi_6\); their leading multiaffine logarithmic polynomials are independent. A zero leading polynomial forces a zero solution by the triangular positive-power recurrence. The cubic discrepancy is therefore a constant combination of lower-weight monodromy functions. Uniform weight makes each term, after multiplication by \(r\), a product of positive weights below six, so every degree-six primitive derivation annihilates it.

At degree four, the same proof first propagates the cubic discrepancy using monodromies of the known first joint coefficients, then removes another homogeneous discrepancy. All resulting corrections are lower-weight products. Consequently an exactly verified quartic Horn candidate has the same degree-seven primitive image as the physical integral. This does not fix its full normalization or assert equality before those products are restored.

## Exact quartic solution

All five degree-four equations have solutions in the thirty-dimensional odd weight-seven source basis. To keep the computation finite and efficient, first use \(\mathscr L_i(1/r)=0\). The highest-weight part of \(\mathscr L_i(T/r)\) then depends only on the first coproducts of \(T\). Clearing denominators gives the exact leading constraints, leaving seven directions. The remaining full differential defects are constant combinations of \(G_{5,52}/r,G_{5,53}/r,G_{5,54}/r\), so a seven-dimensional correction system completes the solve.

Every final candidate satisfies all three complete Horn equations with exact zero residual. The remaining one-dimensional homogeneous source-basis freedom is \(G_{7,196}\). The chosen representatives set that coordinate to zero. This choice does not fix the physical integral's full lower-product normalization, and it has no effect on the primitive comparison.

The files `leading-solution-p-q.m` retain the particular leading solution, its seven-dimensional nullspace, and its exact full defect. [identify-correction.wl](identify-correction.wl) computes the operators on those seven directions, solves the corrections, and records the three zero residuals. The exact thirty-component vectors are also preserved together in [quartic-comparison.json](quartic-comparison.json).

## Decisive amplitude obstruction

Let \(\Lambda_u\) be the fixed seven-step commutator from [the four-loop obstruction](../four-loop-kernel/odd-structure.md),

\[
\Lambda_u=[C_u,[C_{1-u},[C_{1-v},[C_{1-u},[C_v,[C_v,C_{y_w}]]]]]],
\]

and let \(\Lambda_v,\Lambda_w\) be its cyclic rotations. Each annihilates all cyclic odd weight-seven ladders and every product of lower positive weights totaling seven.

[The exact comparison](quartic-comparison.md), with its [rational artifact](quartic-comparison.json), gives the entire matrix

\[
\boxed{
\bigl(\Lambda_iT^{\rm cand}_{pq}\bigr)_
{i=u,v,w;\ (p,q)=(0,4),(1,3),(2,2),(3,1),(4,0)}
=0_{3\times5}.
}
\tag{4}
\]

By the branch-class theorem, the same matrix holds for the actual gamma-normalized Mellin integral:

\[
\boxed{\Lambda_i\bigl(r[s^pt^q]\mathcal J(s,t)\bigr)=0
\qquad(p+q=4,\ i=u,v,w).}
\tag{5}
\]

In contrast, if \(F_i=C_{y_i}\mathcal E^{(4)}\) is the actual amplitude coproduct,

\[
\bigl(\Lambda_iF_j\bigr)_{i,j=u,v,w}
=\frac1{256}
\begin{pmatrix}-1&1&0\\0&-1&1\\1&0&-1\end{pmatrix},
\tag{6}
\]

which has rank two. Consequently

\[
\boxed{
F_u\notin\Omega_{{\rm cyc},7}^{\rm odd}
+\operatorname{span}\{r[s^pt^q]\mathcal J:p+q=4\}
+\operatorname{span}\{\text{all lower-weight products of total weight seven}\}.
}
\tag{7}
\]

The same holds for \(F_v,F_w\). This is the requested function-level obstruction. It is robust under every lower-product normalization ambiguity, including the gamma prefactor and the homogeneous corrections controlled by the branch theorem.

For comparison, the chosen pure representatives have ranks

\[
\operatorname{rank}(\Omega)=9,\quad
\operatorname{rank}(T^{\rm cand}_{p,4-p})=5,\quad
\operatorname{rank}(\Omega+T^{\rm cand})=12,
\]

while adjoining all three \(F_i\) raises the rank to 15. Adjoining \(G_{7,196}\) does not enlarge the rank-12 combined space. These are exact full-function vector-space diagnostics for the chosen representatives. Equations (4)–(7), rather than these bare ranks, prove the stronger conclusion after arbitrary products are allowed.

## Positive representative and scope

The raw positive quartic moments \(K_i\) constructed in [the candidate note](../joint-mellin.md) remain globally CM scalar kernels. Their gamma-normalized counterparts differ only by zeta-valued lower moments. Thus the three witnesses also vanish on \(rK_i\), and these positive representatives cannot supply the missing amplitude classes even after the old ladders and lower products are restored.

This result does not say that all joint quartic moments are products or old ladders. It says their primitive directions do not include the amplitude directions detected by (6). Nor is it a CM counterexample: the four-loop amplitude may admit a different positive integral representation. A subsequent kernel candidate must pass these fixed primitive tests before attempting an amplitude decomposition.

## Reproduction

The completed exact calculation is split into three bounded stages:

```sh
WolframKernel -script research/six-point-complete-monotonicity/work/joint-mellin/identify.wl
WolframKernel -script research/six-point-complete-monotonicity/work/joint-mellin/identify-leading.wl
WolframKernel -script research/six-point-complete-monotonicity/work/joint-mellin/identify-correction.wl
uv run research/six-point-complete-monotonicity/work/joint-mellin/quartic_functional.py
WolframKernel -script research/six-point-complete-monotonicity/work/joint-mellin/quartic_compare.wl
```

[identify-common.wl](identify-common.wl) supplies the shared exact differential algebra. The first stage checks the eighteen known low-degree identities and solves the four cubic coefficients. The next two stages solve and verify the five quartic coefficients. The final stages evaluate the fixed primitive functionals and compare the exact spans. The underlying stages were executed during the derivation; their rational artifacts retain the results without requiring a new numerical evaluation.

# Research status

Updated 2026-11-15. **The all-loop proposition remains unresolved.** The exploration has begun, the entry and authoritative input have been read in full, and the initial research batch has produced a complete two-loop argument addressing the gap disclosed in the input audit. The new derivations have not been independently reviewed.

## Target

Use exactly the BDS-like ratio, coupling $a$, Euclidean branch, and positive-twistor domain $P$ in [the problem statement](input/38-six-point-complete-monotonicity.md). The target is every independent mixed derivative at every loop order, including the zeroth derivative and smoothness. Boundary models, the logarithm, and cosmic normalization are not interchangeable with this target.

## Result

| Scope | Result | Evidence |
| --- | --- | --- |
| One loop | Every derivative sign, including value, on $(0,1)^3$ | [Elementary positive-series proof](work/one-loop.md) |
| Two loops | Every derivative sign, including value, on $u,v,w>0$, $u+v+w<1$, hence on $P$ | [Kernel and boundary proof](work/two-loop.md) |
| Two-loop logarithm | The stronger coefficient $[a^2]\log\mathcal E$ is also CM on the same simplex | [Exact face cancellation and positive kernel](work/two-loop-log.md) |
| Double-scaling model through five loops | Every derivative sign of the leading-power model as $v,w\to0$ at fixed $u$ | [Lower-loop HPL proof](work/higher-loop.md) and [exact four- and five-loop certificate](work/hpl-certificate.md) |
| All-loop origin model | Conditional CM mechanism, exact octagon coefficient signs, and scalar-sign evidence through 25 loops of a conjectural model | [Origin note](work/origin.md) |
| Full amplitude at $L\ge3$ | No general proof or counterexample obtained | Open research target |

## Two-loop mechanism

The proof does not infer complete monotonicity from the difference of two CM functions in the problematic published integral representation.

* The exact decomposition separates three double-pentagon integrals from univariate functions.
* A positive parameter representation of the scalar hexagon, together with the double-pentagon differential equation, proves every derivative involving at least two distinct variables on the unit cube.
* Exact one-variable restrictions and positive HPL series prove all remaining nonzero derivative signs on that cube.
* A finite Taylor lower bound at $(1,1,1)$ proves positivity on the simplex:

\[
\mathcal E^{(2)}(u,v,w)>
\frac{13}{8}+\frac76\zeta_2-\frac52\zeta_4>0,
\qquad u+v+w<1.
\]

The value of $\mathcal E^{(2)}$ at $(1,1,1)$ is negative, so the nonzero derivative theorem on the cube does not assert full complete monotonicity there. The positivity domain in the result table is intentional.

The logarithmic result uses the additional exact identity $\Omega_{uv}^{(2)}(u,v,1)=f'(u)f'(v)$, where $f(u)=-\operatorname{Li}_2(1-1/u)$. It cancels the product subtraction and gives

\[
4\partial_u\partial_v[a^2]\log\mathcal E
=-\Phi_{6,u}-\Phi_{6,v}+\int_w^1\Phi_{6,uv}(u,v,t)\,dt.
\]

Every term has the required signs. This establishes the sufficient logarithmic-coefficient condition at the first two loop orders, but gives no higher-loop induction by itself.

## Computation

[The two-loop scan](work/two-loop-scan.md) evaluated 3,465 scaled Taylor coefficients through total derivative order 20 at 15 point/pair configurations, using 160 decimal digits. All were positive. An additional 546 coefficients of the two-loop logarithm passed analogous checks through order 12. These are exploratory numerical results, not rigorous interval bounds; the two-loop theorem rests on its analytic argument.

[The double-scaling scan](work/higher-loop/series-scan.json) covers the 90 supplied assignments through five loops and Taylor powers 0 through 400, at 80 decimal digits. The source's apparent zero-index typo is documented and treated explicitly in the analytic three-loop argument.

The stronger [finite certificate](work/hpl-certificate/certificate.json) now covers all 61 supplied four- and five-loop coefficient functions with 271 allocations of proved HPL inequalities. Its [verification](work/hpl-certificate/verification.json) checks exact symbolic identities and rigorous rational zeta bounds. This result has no Taylor cutoff and does not rely on the numerical scan.

## Obstacle

At higher loops, positivity of separate finite scalar integrals does not by itself survive the amplitude's linear combinations and infrared normalization. The task requires a positive representation or sign-preserving recursion for the actual normalized amplitude coefficients.

[The three-loop calculation](work/three-loop.md) identifies an exact odd coproduct sector that cannot be expressed as products of the scalar hexagon and weight-two hexagon functions. It does lie in the larger cyclic double-pentaladder function space, and an explicit finite decomposition is available. Proving signs for the required ladder combinations remains a concrete next step; positivity of their algebraic prefactors alone is insufficient.

For the signed three-loop logarithmic coefficient, the corresponding odd coproduct adds $Y\widetilde\Phi_6/8$. This lies outside the constant-coefficient ladder span, but after division by $\sqrt\Delta$ the added term is the already CM product $Y\Phi_6/8$. The failed span reduction therefore does not refute the logarithmic sufficient route.

Boundary limits leave a concrete gap: the two-loop leading-power origin model has identically zero $\partial_u\partial_v\partial_w$, although the full amplitude has a nonzero derivative. Power corrections therefore contain entire derivative sectors. No step in this exploration treats small errors in amplitude values as bounds on arbitrary derivatives.

## Next direction

1. Obtain sign-preserving representations for the exact three-loop ladder combinations identified in the coproduct calculation, including their discriminant factors. Start with a specific derivative sector and preserve the normalization.
2. Seek a recurrence behind the now-proved five-loop double-scaling coefficient pattern. Keep the boundary scope explicit and identify which power-correction sector a proposed extension would control.
3. Seek a coefficientwise strengthening of the tilted-kernel comparison in the origin note. A pointwise positive-coupling or imaginary-coupling operator inequality is insufficient for perturbative coefficient signs.

[The structural note](work/cm-structure.md) supplies the downward-domain geometry, a sufficient formal logarithm-to-amplitude closure criterion, and a certified finite-difference route to counterexamples. It also records why global Laplace and moment-positivity arguments do not follow from CM on this bounded domain.

## Continuation

On resumption, read [ENTRY.md](ENTRY.md) in full, then this file and the relevant route note. The source files used for research are preserved with provenance in the corresponding `work/` subdirectory; they remain reference material. Keep the all-loop goal active until the actual proposition is proved or refuted, or an explicit stopping constraint is reached.

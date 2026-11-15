# Research status

Updated 2026-11-15. **The all-loop amplitude proposition remains unresolved.** The exploration has a complete two-loop argument, new three-loop kernel and boundary results, and an analytic refutation of the stronger logarithmic-CM route. That auxiliary refutation is not a counterexample to the specified amplitude. The new derivations have not been independently reviewed.

## Target

Use exactly the BDS-like ratio, coupling $a$, Euclidean branch, and positive-twistor domain $P$ in [the problem statement](input/38-six-point-complete-monotonicity.md). The target is every independent mixed derivative at every loop order, including the zeroth derivative and smoothness. Boundary models, the logarithm, and cosmic normalization are not interchangeable with this target.

## Result

| Scope | Result | Evidence |
| --- | --- | --- |
| One loop | Every derivative sign, including value, on $(0,1)^3$ | [Elementary positive-series proof](work/one-loop.md) |
| Two loops | Every derivative sign, including value, on $u,v,w>0$, $u+v+w<1$, hence on $P$ | [Kernel and boundary proof](work/two-loop.md) |
| Two-loop logarithm | The stronger coefficient $[a^2]\log\mathcal E$ is also CM on the same simplex | [Exact face cancellation and positive kernel](work/two-loop-log.md) |
| Three-loop logarithm | $h_3=-[a^3]\log\mathcal E$ fails the CM mixed-derivative signs on $P$ | [Analytic origin counterexample](work/three-loop-mixed.md) |
| Three-loop boundary line | Every nonzero pure derivative sign of $-\mathcal E^{(3)}(u,1,1)$ for $0<u<1$ | [Exact HPL restriction and infinite-tail certificate](work/three-loop-line.md) |
| Three-loop enveloping kernel | Each $-P_i/\sqrt\Delta$ is CM on the entire positive octant | [Centered Mellin and positive-density proof](work/ladder-kernel.md) |
| Double-scaling model through five loops | Every derivative sign of the leading-power model as $v,w\to0$ at fixed $u$ | [Lower-loop HPL proof](work/higher-loop.md) and [exact four- and five-loop certificate](work/hpl-certificate.md) |
| All-loop origin model | Conditional CM mechanism, exact octagon coefficient signs, and scalar-sign evidence through 25 loops of a conjectural model | [Origin note](work/origin.md) |
| Full three-loop amplitude | 740 sampled signed Taylor coefficients positive; orders through ten at two points and through six at two origin diagnostics | [Full-function evaluator and run record](work/three-loop-scan.md); numerical evidence only |
| Full four-loop amplitude | All 165 sampled coefficients through total derivative order eight positive at $(0.1,0.1,0.1)$ | [Four-loop run record](work/four-loop-scan.md); numerical evidence only |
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

Every term has the required signs. This establishes the sufficient logarithmic-coefficient condition at the first two loop orders. The next section shows why it cannot extend to all physical logarithmic coefficients.

## Closed logarithmic route

Set $h_3=-[a^3]\log\mathcal E$ and $t=-\log x$. Exact double-scaling coefficients, together with the convergent normal-crossing power-log expansion of the full hexagon functions, give

\[
-\partial_u\partial_v\partial_w h_3(x,x,x)
\sim-\frac{3t^3}{8x^2}<0\qquad(x\to0^+).
\]

Every sufficiently small diagonal point belongs to $P$. Thus the stronger sufficient claim that all signed logarithmic coefficients are CM is false. The proof includes differentiated remainder bounds; it is not inferred from a numerical scan or an uncontrolled differentiation of a boundary approximation.

The actual amplitude has the required leading sign,

\[
\partial_u\partial_v\partial_w\mathcal E^{(3)}(x,x,x)
\sim\frac{t(t^2+3\zeta_2)}{8x^3}>0.
\]

Its product terms dominate the wrong-sign connected logarithmic term near the origin. A successful amplitude proof must preserve such compensation. The [mixed-derivative note](work/three-loop-mixed.md) records the full formulas and a second auxiliary failure at multiindex $(2,2,2)$.

## Computation

[The two-loop scan](work/two-loop-scan.md) evaluated 3,465 scaled Taylor coefficients through total derivative order 20 at 15 point/pair configurations, using 160 decimal digits. All were positive. An additional 546 coefficients of the two-loop logarithm passed analogous checks through order 12. These are exploratory numerical results, not rigorous interval bounds; the two-loop theorem rests on its analytic argument.

[The double-scaling scan](work/higher-loop/series-scan.json) covers the 90 supplied assignments through five loops and Taylor powers 0 through 400, at 80 decimal digits. The source's apparent zero-index typo is documented and treated explicitly in the analytic three-loop argument.

The stronger [finite certificate](work/hpl-certificate/certificate.json) covers all 61 supplied four- and five-loop coefficient functions with 271 allocations of proved HPL inequalities. Its [verification](work/hpl-certificate/verification.json) checks exact symbolic identities and rigorous rational zeta bounds. This result has no Taylor cutoff and does not rely on the numerical scan.

The [three-loop evaluator](work/three-loop-scan.md) transports the exact weight-graded coproduct system from its supplied Euclidean boundary values, then constructs full multivariate Taylor jets. It evaluates the actual amplitude, including power corrections. The negative logarithmic derivative at $(0.1,0.1,0.1)$ was reproduced at higher precision and subsequently explained analytically above. Numerical amplitude signs have not been promoted to a global proof.

The [four-loop extension](work/four-loop-scan.md) uses the genuine multiple-zeta boundary value $\zeta(5,3)$, with a separate certified enclosure. Its 165 sampled coefficients comprise the value and 164 nonzero derivatives. A scientific-number parsing error was isolated to highest-weight constants and corrected by an exact constant-shift repair; the nonzero derivatives were unaffected. The corrected amplitude value is approximately $1359.9212196594201$ at $(0.1,0.1,0.1)$. Neither transport nor derivative arithmetic has a rigorous enclosure, so the amplitude signs remain numerical evidence.

## Obstacle

At higher loops, positivity of separate finite scalar integrals does not by itself survive the amplitude's linear combinations and infrared normalization. The task requires a positive representation or sign-preserving recursion for the actual normalized amplitude coefficients.

[The three-loop calculation](work/three-loop.md) identifies an exact odd coproduct sector that cannot be expressed as products of the scalar hexagon and weight-two hexagon functions. It does lie in the larger cyclic double-pentaladder function space, and an explicit finite decomposition is available. The enveloping kernels $-P_i/\sqrt\Delta$ are now proved CM by a positive Mellin density; the physical odd kernels $-\mathcal O_i^{(2)}/\sqrt\Delta$ remain unresolved.

Even resolving those physical kernels would not immediately prove the amplitude signs term by term. In the [exact triple-derivative reduction](work/three-loop-mixed.md), the even contribution is strictly negative on the whole positive diagonal. The proof must combine it with, or bound it against, the ladder terms. The boundary-line pure derivative theorem supplies a separate part of the two-loop-style strategy, but transporting it into $P$ requires the missing interior mixed inequalities.

[The all-loop representation route](work/all-loop-representation.md) fixes the OPE normalization and gives an explicit standard OPE kernel with a wrong second derivative. It also exhibits a positive-log helicity resummation, while showing that the unresummed tower fails to converge absolutely on part of $P$. A viable OPE or insertion argument needs the full normalized sum and its product terms.

Boundary limits leave a concrete gap: the two-loop leading-power origin model has identically zero $\partial_u\partial_v\partial_w$, although the full amplitude has a nonzero derivative. Power corrections therefore contain entire derivative sectors. No step in this exploration treats small errors in amplitude values as bounds on arbitrary derivatives.

## Next direction

1. Obtain a positive representation for the physical scalar odd ladder $-\mathcal O^{(2)}/\sqrt\Delta$, or directly for its combination with the known negative even contribution. The characteristic integral identity has explicit boundary and source-sign gaps; the new Mellin density resolves only the enveloping part.
2. Use the exact three-loop reduction to seek a derivative-stable domination inequality. The pure boundary derivative signs are available, and the full-function evaluator can test proposed identities or necessary signs at interior points.
3. Use targeted high-order derivative tests to challenge the next analytic hypothesis or next known amplitude coefficient. The full three- and four-loop evaluators are available; preserve the finite normalization and genuine multiple-zeta boundary constants, and keep numerical evidence distinct from proof.
4. For all-loop representations, retain cancellations in the normalized amplitude. A proof requiring CM of every connected logarithmic coefficient is now excluded. Boundary recurrences and the origin model remain useful subsidiary problems, with their limited scope retained.

[The structural note](work/cm-structure.md) supplies the downward-domain geometry, a sufficient formal logarithm-to-amplitude closure criterion, and a certified finite-difference route to counterexamples. It also records why global Laplace and moment-positivity arguments do not follow from CM on this bounded domain.

## Continuation

On resumption, read [ENTRY.md](ENTRY.md) in full, then this file and the relevant route note. The source files used for research are preserved with provenance in the corresponding `work/` subdirectory; they remain reference material. Keep the all-loop goal active until the actual proposition is proved or refuted, or an explicit stopping constraint is reached.

# Research status

Updated 2026-11-15. **The all-loop amplitude proposition remains unresolved. The complete fixed-loop claim is now proved through three loops.** The three-loop result holds on the full positive simplex, with all nonzero derivative signs on the unit cube. The exploration also proves CM of the physical scalar odd-ladder family at every fixed order and excludes several stronger auxiliary strategies. Those auxiliary refutations are not amplitude counterexamples. The new derivations have not been independently reviewed.

## Target

Use exactly the BDS-like ratio, coupling $a$, Euclidean branch, and positive-twistor domain $P$ in [the problem statement](input/38-six-point-complete-monotonicity.md). The target is every independent mixed derivative at every loop order, including the zeroth derivative and smoothness. Boundary models, the logarithm, and cosmic normalization are not interchangeable with this target.

## Result

| Scope | Result | Evidence |
| --- | --- | --- |
| One loop | Every derivative sign, including value, on $(0,1)^3$ | [Elementary positive-series proof](work/one-loop.md) |
| Two loops | Every derivative sign, including value, on $u,v,w>0$, $u+v+w<1$, hence on $P$ | [Kernel and boundary proof](work/two-loop.md) |
| Three loops | Every derivative sign, including value and smoothness, on the same simplex $S$, hence on $P$; all nonzero signs on the cube | [Complete three-loop theorem](work/three-loop-cm.md) |
| Two-loop logarithm | The stronger coefficient $[a^2]\log\mathcal E$ is also CM on the same simplex | [Exact face cancellation and positive kernel](work/two-loop-log.md) |
| Three-loop logarithm | $h_3=-[a^3]\log\mathcal E$ fails the CM mixed-derivative signs on $P$ | [Analytic origin counterexample](work/three-loop-mixed.md) |
| Three-loop boundary line | Every nonzero pure derivative sign of $-\mathcal E^{(3)}(u,1,1)$ for $0<u<1$ | [Exact HPL restriction and infinite-tail certificate](work/three-loop-line.md) |
| Three-loop boundary face | Every mixed derivative sign of $-\mathcal E^{(3)}(u,v,1)$ for $0<u,v<1$ | [Uniform face proof and exhaustive finite remainder](work/three-loop-face/face-uniform.md) |
| Three-loop subtraction | The explicit counterterm $C$ is CM on the simplex $S$ | [Positive cross-log and ordered-parameter proof](work/amplitude-counterterm.md) |
| Three-loop bulk decomposition | Both $\mathcal I_\eta$ and $-C_{\rm eff}$ are CM on the cube, proving CM of $\mathcal E^{(3)}_{uvw}$ | [Kernel proof](work/amplitude-kernel.md) and [effective-counterterm theorem](work/amplitude-kernel/effective-cm.md) |
| Three-loop enveloping kernel | Each $-P_i/\sqrt\Delta$ is CM on the entire positive octant | [Centered Mellin and positive-density proof](work/ladder-kernel.md) |
| Physical odd-ladder family | $-\mathcal O^{(L)}/\sqrt\Delta=-\partial_w\Omega^{(L+1)}$ is CM on the positive octant for every fixed $L\ge1$ | [Full integral recursion and positive Laplace kernel](work/physical-ladder.md) |
| Double-scaling model through five loops | Every derivative sign of the leading-power model as $v,w\to0$ at fixed $u$ | [Lower-loop HPL proof](work/higher-loop.md) and [exact four- and five-loop certificate](work/hpl-certificate.md) |
| All-loop origin model | Conditional CM mechanism, exact octagon coefficient signs, and scalar-sign evidence through 25 loops of a conjectural model | [Origin note](work/origin.md) |
| Three-loop numerical diagnostic | 740 sampled signed Taylor coefficients positive, before the full theorem | [Full-function evaluator and run record](work/three-loop-scan.md); these samples are not the proof |
| Full four-loop amplitude | All 165 sampled coefficients through total derivative order eight positive at $(0.1,0.1,0.1)$ | [Four-loop run record](work/four-loop-scan.md); numerical evidence only |
| Full five-loop amplitude | All 84 sampled coefficients through total derivative order six positive at $(0.1,0.1,0.1)$ | [Five-loop run record](work/five-loop-scan.md); numerical evidence only |
| Asymmetric full-amplitude test | All 84 three-loop coefficients through total derivative order six positive at $(0.8,0.1,0.005)$ | [Coordinatewise continuation](work/asymmetric-scan.md); numerical evidence only |
| Asymmetric five-loop test | All 84 five-loop coefficients through total derivative order six positive at $(0.8,0.1,0.005)$ | [Five-loop coordinate continuation](work/five-loop-asymmetric.md); numerical evidence only |
| Full amplitude at $L\ge4$ | No general proof or counterexample obtained | Open research target |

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

The [five-loop extension](work/five-loop-scan.md) additionally uses a certified genuine $\zeta(7,3)$ boundary value. The amplitude and its sampled derivatives are still numerical, with $\mathcal E^{(5)}(0.1,0.1,0.1)\approx-9489.4371611953352$. The [asymmetric three-loop calculation](work/asymmetric-scan.md) transports the full functions along a coordinatewise path inside $P$ and evaluates the jet at $(0.8,0.1,0.005)$. Its positive signs cannot be inferred from the earlier diagonal samples.

The [asymmetric five-loop continuation](work/five-loop-asymmetric.md) gives $\mathcal E^{(5)}(0.8,0.1,0.005)\approx-14713.222091361915$ and 84 positive signed coefficients. A separate [three-loop extension](work/counterterm-scan.md) added 15 full-support asymmetric derivatives of total amplitude order seven, all positive. These are targeted finite tests, not global sign certificates.

[The simplex-extension diagnostic](work/simplex-extension.md) found 84 positive signed three-loop coefficients through order six at $(0.32,0.32,0.32)$. That point lies in $S$ but outside $P$; the result only tests whether a stronger simplex theorem is plausible and does not enlarge the original target's tested-point count.

## Obstacle

At higher loops, positivity of separate finite scalar integrals does not by itself survive the amplitude's linear combinations and infrared normalization. The task requires a positive representation or sign-preserving recursion for the actual normalized amplitude coefficients.

[The three-loop calculation](work/three-loop.md) identifies an exact odd coproduct sector that cannot be expressed as products of the scalar hexagon and weight-two hexagon functions. It does lie in the larger cyclic double-pentaladder function space, and an explicit finite decomposition is available. Both its enveloping and physical scalar kernels now have full CM proofs. The physical proof uses an exact, convention-controlled Wilson-loop recursion and a positive Laplace representation for $k(XY,w)=\log(XY/w)/(XY-w)$.

Quantitative compensation is essential. In the [exact triple-derivative reduction](work/three-loop-mixed.md), the even contribution is strictly negative on the whole positive diagonal. The [cancellation analysis](work/three-loop-cancellation.md) proves that the enveloping contribution is CM on the simplex, but is too small to absorb that negative term near the origin. The physical contribution cannot simply be replaced by a fixed positive multiple of the enveloping one: every such uniform comparison fails along anisotropic origin paths. The completed three-loop proof instead combines the full derivative and retains its normalized counterterms.

The [ordered rung representation](work/ladder-comparison/proof.md) expresses the physical and enveloping terms with the same two-parameter kinematic kernel and explicit parameter weights. It is the basis of the successful regrouping. The completed bulk and face mixed theorems now permit transport of the boundary-line signs into the cube.

A new exact primitive reconstruction in [the cancellation note](work/three-loop-cancellation.md) simplifies the remaining counterterm: after subtracting a specified cyclic even-ladder combination $\mathcal L$,

\[
\partial_{uvw}(\mathcal E^{(3)}-\mathcal L)
=-\frac1{16uvw}\left[\sum_{\rm cyc}\frac{K_u}{1-u}+(1-u-v-w)\Phi_6\right].
\]

Here $K_u$ is an explicit positive logarithmic polynomial plus univariate HPLs. The complete counterterm, including its $1/(16uvw)$ factor, is now proved CM on $S$. Its cross-ratio logarithms have the positive completion $[\tfrac12\log^2(v/w)+\zeta_2]/(vw)=\tfrac12\int e^{-va-wb}\log^2(a/b)\,da\,db$; the remaining univariate terms have positive ordered HPL integrals. This theorem controls the subtracted function, and does not make the difference CM.

## Completed three-loop mechanism

[The complete theorem](work/three-loop-cm.md) combines the exact identity

\[
\mathcal E^{(3)}_{uvw}=\mathcal I_\eta-C_{\rm eff}
\]

with CM of both summands on the cube, the full mixed-face theorem, and the established line theorem. Boundary integration gives every nonzero derivative sign on the cube. The finite cubic [value bound](work/three-loop-value.md) then gives

\[
-\mathcal E^{(3)}(u,v,w)>0.7793214802\ldots>779/1000
\qquad(u+v+w<1).
\]

The constant at $(1,1,1)$ remains negative for the loop-signed amplitude, so the full value theorem is stated on the simplex rather than the cube. No perturbative-series convergence assumption is used.

The two bulk components require different mechanisms:

* [The combined Mellin proof](work/amplitude-kernel/mellin-log.md) uses exact parameter integrations by parts and a positive inverse Laplace density. Three inequalities for a normalized bilinear moment follow from positive gamma mixtures. Individual auxiliary moments fail CM, so their compensation is essential. Together with the physical-weight kernel this proves CM of $\mathcal I_\eta$.
* [The effective-counterterm theorem](work/amplitude-kernel/effective-cm.md) proves every Taylor coefficient $e_{ijk}$ of $-C_{\rm eff}$ at $(1,1,1)$ is positive. Physical and Mellin pair moments are combined with their variance terms retained; a compact scalar-hexagon measure bounds the remaining three-index term. Uniform harmonic estimates cover all infinite index families. Thirty exact finite certificates cover the remaining 20 positive-index and 10 one-zero-index cases; the entire two-zero-index family has an analytic proof. This is an exhaustive index partition, not a derivative cutoff.

[The full face proof](work/three-loop-face/face-uniform.md) bounds covered iterated-integral tails and reduces all sufficiently large pairs to a positive harmonic polynomial. The first normal family and 7,185 directed-integer enclosures cover its exact finite remainder. The earlier first and second normal families and the 53-term principal tensor result remain useful subsidiary statements.

The [compact counterterm organization](work/amplitude-kernel/effective-kernel.md) additionally proves global CM of $-C_R$ and places physical, Mellin, and cross-log terms on one compact triangle, with finite endpoint fluxes retained. The direct common projective density still has negative parameter regions; its sign was not used as an amplitude sign. A bare positive Laplace-rate measure for the entire effective counterterm is impossible because it becomes negative on the large diagonal outside the cube. Its proved cube CM therefore illustrates why global Bernstein criteria cannot be imposed on this bounded-domain problem.

[The fixed-index analysis](work/effective-index-boundary.md) records exact harmonic recurrences, asymptotics, and sharper physical moment bounds used in the coefficient argument. [The fixed-pair generating formula](work/amplitude-kernel/effective-fixed-pair.md) reduces all fixed-index rows to finite HPL expressions. Neither the prior 120-coefficient separation test nor the earlier full-amplitude scans is promoted to the proof; the theorem rests on the displayed positive representations, uniform inequalities, and exhaustive finite certificates.

## All-loop gap

The new theorem settles the actual amplitude only through three loops. Higher-loop boundary models and finite positive scans do not determine entire derivative sectors: already at two loops the leading-power origin model has zero triple derivative while the full amplitude has a nonzero one. No boundary approximation is treated as a bound on arbitrary derivatives.

[The all-loop representation route](work/all-loop-representation.md) fixes the OPE normalization and exhibits both a standard kernel with a wrong derivative and a positive-log resummation of a restricted sector. The unresummed tower is not absolutely convergent throughout $P$. The [bar-Q route](work/qbar-representation.md) retains the BDS-like transition factor and cusp terms, but generic positive insertion does not preserve CM and its residue kernels have both signs. The signed logarithmic-coefficient strategy is analytically false at three loops. These obstructions remain relevant when seeking an amplitude-preserving recurrence.

## Next direction

1. Advance beyond the completed three-loop case while retaining the all-loop target. Use the exact four-loop coproduct input to identify the full-support derivative sectors and the new integral or counterterm structures required beyond the established odd-ladder family. Keep the prescribed noncosmic normalization and genuine multiple-zeta boundary constants.
2. Seek an all-loop positive representation or sign-preserving recursion for the actual normalized amplitude, with its product and subtraction terms retained. The scalar odd-ladder theorem, combined Mellin variance mechanism, and cyclic coefficient domination are concrete tools; none alone is an all-loop amplitude theorem.
3. Reuse the uniform covered-tail method for actual higher-loop boundary data when it provides a necessary input to a bulk strategy. Do not replace the full amplitude by its logarithm, boundary model, or isolated positive scalar pieces.
4. Use the available four- and five-loop evaluators to challenge specific new hypotheses, especially at asymmetric points. Avoid repeating unchanged positive samples or treating finite scans as derivative-order proofs.

[The structural note](work/cm-structure.md) supplies the downward-domain geometry and a certified finite-difference route to counterexamples. The new fixed-loop proofs remain pending independent review; under ENTRY.md, exploratory progress rather than routine independent rechecking remains the team's task.

## Continuation

On resumption, read [ENTRY.md](ENTRY.md) in full, then this file and the relevant route note. The source files used for research are preserved with provenance in the corresponding `work/` subdirectory; they remain reference material. Keep the all-loop goal active until the actual proposition is proved or refuted, or an explicit stopping constraint is reached.

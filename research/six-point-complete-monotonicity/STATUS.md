# Research status

Updated 2026-11-15. **The all-loop amplitude proposition remains unresolved. The complete fixed-loop claim is proved through three loops, and the full four-loop mixed-face theorem is now proved.** The three-loop result holds on the full positive simplex, with all nonzero derivative signs on the unit cube. At four loops the proved boundary repair leaves a single sufficient premise: CM of the triple-derivative bulk kernel on the cube. An exact primitive comparison excludes the proposed joint quartic Mellin family from representing its missing sector. The exploration also proves CM of the physical scalar odd-ladder family at every fixed order. These representation obstructions and auxiliary refutations are not amplitude counterexamples. The new derivations have not been independently reviewed.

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
| Compensated Mellin family | Every even moment $M_{2r}$ is CM on the positive octant, including all independent derivatives | [Positive Volterra recurrence and Laplace density](work/combined-mellin-family.md); amplitude identification remains separate |
| Double-scaling model through five loops | Every derivative sign of the leading-power model as $v,w\to0$ at fixed $u$ | [Lower-loop HPL proof](work/higher-loop.md) and [exact four- and five-loop certificate](work/hpl-certificate.md) |
| All-loop origin model | Conditional CM mechanism, exact octagon coefficient signs, and scalar-sign evidence through 25 loops of a conjectural model | [Origin note](work/origin.md) |
| Three-loop numerical diagnostic | 740 sampled signed Taylor coefficients positive, before the full theorem | [Full-function evaluator and run record](work/three-loop-scan.md); these samples are not the proof |
| Full four-loop amplitude | All 165 sampled coefficients through total derivative order eight positive at $(0.1,0.1,0.1)$ | [Four-loop run record](work/four-loop-scan.md); numerical evidence only |
| Four-loop pure boundary | Taylor coefficients are negative exactly at degrees 2–8 and positive at every other positive degree | [Exact finite-defect theorem](work/four-loop-line.md); this refutes the stronger pure-derivative cube extension outside $P$ |
| Four-loop mixed boundary | Every mixed derivative sign of $\mathcal E^{(4)}(u,v,1)$ for $0<u,v<1$ | [Uniform face theorem](work/four-loop-face/face-uniform.md); analytic infinite regions and all 41,391 pairs in their finite complement |
| Four-loop bulk boundary family | Every $w$-derivative sign of $-\mathcal E^{(4)}_{uvw}(1,1,w)$ and $-\mathcal E^{(4)}_{uuvvw}(1,1,w)/4$ for all $w>0$ | [Positive $\mathcal W_{11}$ density](work/four-loop-bulk/density-sign.md) and [positive $\mathcal W_{22}$ density](work/four-loop-bulk/density22-sign.md); strict Hausdorff inequalities for both coefficient families |
| Four-loop simplex repair | Positive mixed coefficients absorb every pure-line defect on $S$; bulk cube CM alone would imply full CM and value $>6$ | [Conditional domain repair](work/four-loop-simplex.md); its face premise is proved, its bulk premise remains open |
| Four-loop joint Mellin candidate | Entire quartic family, cyclic ladders, and arbitrary lower-weight products cannot span the required odd sector | [Exact primitive obstruction](work/joint-mellin/quartic-comparison.md); this is a representation failure, not a CM counterexample |
| Fixed-rung Mellin family | Every numerator $\sqrt\Delta[s^pt^q]\mathcal J_W$ is a pure algebraic MPL of weight $5+p+q$ | [Simple-pole integration proof](work/physical-log-moment/purity.md); nine-letter membership remains separate |
| Fixed-rung first moment | No nonzero constant combination of the two first moments for one rung orientation lies in the complete physical first-entry weight-six class, already at maximal-symbol level | [Two-source quotient certificate](work/physical-log-moment/full-basis-combination.md); cross-orientation or higher-degree cancellation is not excluded |
| Single CM random-field ansatz | A fixed positive law with $f_L=\mathbb E[X^L]/L!$ and pathwise CM $X$ cannot match the physical amplitude even through two loops | [Exact separability obstruction](work/all-loop-moment/obstruction.md); graded constructions are not excluded |
| Physical odd-ladder cut family | Every physical ladder has a positive cut density that is CM in both uncut variables, in all three channels and at every fixed loop | [Spectral kernel proof](work/four-loop-bulk/spectral-kernel.md); individual rotated centered Mellin cuts do not share this property |
| Full five-loop amplitude | All 84 sampled coefficients through total derivative order six positive at $(0.1,0.1,0.1)$ | [Five-loop run record](work/five-loop-scan.md); numerical evidence only |
| Asymmetric full-amplitude test | All 84 three-loop coefficients through total derivative order six positive at $(0.8,0.1,0.005)$ | [Coordinatewise continuation](work/asymmetric-scan.md); numerical evidence only |
| Asymmetric four-loop bulk test | All 20 signed coefficients of $-\mathcal E^{(4)}_{uvw}$ through three additional derivatives positive at $(0.8,0.1,0.005)$ | [Exact reuse of transported lower-weight states](work/four-loop-asymmetric.md); numerical evidence only |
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

The [asymmetric four-loop bulk calculation](work/four-loop-asymmetric.md) reuses the already transported lower-weight states after exact identification of their coproduct matrices and boundary definitions. It gives $-\mathcal E^{(4)}_{uvw}(0.8,0.1,0.005)\approx563927.97095516866$ and 20 positive signed Taylor coefficients through three additional derivatives. This required no repeat of the continuation and remains a finite numerical test without interval error bounds.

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

The new [moment route](work/all-loop-moment.md) distinguishes a common CM random field from a graded interaction. The former is rigorously excluded already at two loops: one-loop separability forces every nonnegative sample mixed second difference to vanish, so the sample field is additive and its second moment has zero triple derivative. The actual second-loop triple derivative is strictly negative. This finite-difference argument does not exchange derivatives and expectations. A simple positive resolvent representation in the coupling also fails the exact origin asymptotics. Pointwise coupling-moment tests therefore cannot establish the missing kinematic representation.

A graded Gaussian construction with a positive matrix-valued CM kernel at each loop would still imply every amplitude coefficient sign by positive Bell polynomials. Its connected trace terms need not be CM, as an exact noncommuting example demonstrates. Matching the physical amplitude would require a genuine three-variable term already at second order and unbounded effective rank near the origin; fixed finite-rank models are excluded. A sharp necessary three-loop inequality couples the wrong-sign logarithmic mixed derivative to the three positive two-loop pair derivatives. Sixty tests using existing jets pass numerically, but no physical graded operator or all-loop recurrence has been constructed.

The [all-loop spectral assessment](work/all-loop-spectral.md) retains the exact BDS-like denominator in the cut identity and derives the coupled real-part/discontinuity recursion. A nonforward unitarity cut is an overlap, not a positive norm; a direct forward six-particle shortcut also lies on $\Delta=0$, unlike the cut used here. More sharply, exponentiating the actual CM one-loop coefficient gives a CM toy at every loop but a negative four-loop mixed density, $\mathcal W^{\rm toy}_{11}(1/2)=-\pi^2\log2/64$. Its first Hausdorff difference is $-1/32$. Therefore positive spectral density is a genuinely stronger target and does not follow from the positive product mechanism for CM. These are auxiliary representation obstructions, not an amplitude counterexample.

## Four-loop frontier

The [exact bulk extraction](work/four-loop-kernel.md) retains the actual $-\mathcal E^{(4)}_{uvw}$ and its rational prefactors. It contains a genuinely new odd weight-seven sector. A degree-seven primitive coproduct commutator annihilates every cyclic physical/enveloping ladder and every product of lower positive-weight functions, but has a nonzero value on the amplitude's odd first coproduct. Its cyclic images detect at least two independent new classes. Applied to the highest-weight sector of the ordinary triple derivative, the witness remains nonzero throughout $P$ when $u\ne v$. This is a representation obstruction, not a negative amplitude derivative; increasing the old ladder's Mellin index cannot by itself resolve it.

The [four-loop line theorem](work/four-loop-line.md) identifies a separate domain obstruction. For $\mathcal E^{(4)}(1-x,1,1)$, the coefficients of $x^2,\ldots,x^8$ are negative, while $x^1$ and every degree at least nine are positive. Curvature is rigorously negative at $u=0.99,v=w=1$, outside $P$. Thus the three-loop theorem that all nonzero derivative signs hold on the whole cube does not extend unchanged.

The [simplex repair](work/four-loop-simplex.md) removes that pure-sector obstruction conditionally. Each negative pure monomial can be combined with available positive first-normal monomials into a positive multiple of $(1-u)^n(1-v-w)$, which is CM on $S$. An exact finite value bound then exceeds 6, even after dropping the positive $\zeta(5,3)$ contribution. With the mixed-face theorem now proved, CM of $-\mathcal E^{(4)}_{uvw}$ on the cube is the only remaining premise of this sufficient route to the actual four-loop CM claim on $S$.

The [full mixed-face theorem](work/four-loop-face/face-uniform.md) proves strict positivity of every coefficient $[x^iy^j]\mathcal E^{(4)}(1-x,1-y,1)$ with $i,j\ge1$. A bound on the complete 422-term principal tensor, with correlated harmonic terms retained, absorbs the residual and proves positivity for $i,j\ge90$. Exact directional bounds handle all remaining infinite strips. Together with the first two normal families, these leave precisely 41,391 unordered pairs. A streamed 128-bit Arb certificate encloses every one positively, with at least 107 relative accuracy bits. Its input, domain, and output manifests bind the complete finite complement and exclude omitted or duplicate pairs. This exhaustive analytic-and-finite argument establishes all mixed derivative orders; the known negative pure coefficients remain outside its claim.

The [targeted cube test](work/four-loop-cube.md) found ten positive signed coefficients through two additional derivatives of $-\mathcal E^{(4)}_{uvw}$ at $(0.9,0.9,0.9)$. That point is outside $P$ and $S$ and tests only the proposed bulk cube property. It does not contradict the pure-line obstruction or establish the mixed theorem.

The [bulk boundary-line theorem](work/four-loop-bulk-line.md) now proves all derivative orders on the auxiliary line $(1,1,w)$. A transverse radial expansion reduces the exact function to 193 polynomial-times-HPL terms. A uniform harmonic inequality proves positivity of every Taylor coefficient $c_{1,1,n}$ for $n\ge100000$; a 128-bit Arb recurrence encloses all remaining 99,999 coefficients strictly positively, with at least 107 relative accuracy bits. Thus $-\mathcal E^{(4)}_{uvw}(1,1,w)$ is CM in $w\in(0,1)$. This entire line lies outside $P$ and tests a boundary of the stronger bulk cube premise; it does not prove the three-variable bulk statement.

The [direct three-index route](work/four-loop-bulk/route.md) now retains the complete amplitude in a 442-state coefficient recurrence without division by the vanishing Gram determinant. A full radial rationalization gives eight poles with constant coproduct residues. The exact degree-eight and zeta-two degree-six logarithmic tensors yield a positive thirteen-term three-variable principal sector, but do not bound the full remainder or small-index slabs. A separate exact dispersion formula writes $c_{ijk}=\int_0^1 r^{k-1}\mathcal W_{ij}(r)\,dr$ for all $i,j,k\ge1$, so positivity of a grouped two-index density would suffice. Its sign remains open. A bounded test of the resulting Hausdorff inequalities, reusing existing $c_{11n}$ intervals, has 984 positive and 40 unresolved differences, with none negative; no density theorem is inferred.

The [exact discontinuity transform](work/four-loop-bulk/density/transform.md) now converts every one of the 128 fixed-pair HPL slots to real HPLs of $r$, retaining all monodromy constants. It gives 261 terms for $\mathcal W_{11}$ and 451 for $\mathcal W_{22}$, each of total transcendental weight at most six. [The first density proof](work/four-loop-bulk/density-sign.md) combines analytic endpoint inequalities with 29 rigorous continuous interval enclosures. [The second](work/four-loop-bulk/density22-sign.md) uses 81 such enclosures and an additional endpoint log-power absorption bound. Both densities are strictly positive on the entire interval, so every Hausdorff difference in the two moment families is strictly positive. The resulting boundary kernels are CM for every positive $w$, extending beyond the earlier cube line. This is a global density proof for two index pairs, not a proof for arbitrary $i,j$.

The [spectral kernel analysis](work/four-loop-bulk/spectral-kernel.md) supplies positive transverse cut measures for all physical odd ladders and all even centered Mellin moments in their distinguished cut channel. It also proves a wrong-sign asymptotic for rotated Mellin cuts. Boundary integration, the $1/(1-t)$ HPL kernel, and signed normal differentiation require their exact subtraction terms or endpoint atoms; positivity does not pass through them automatically. The [Jacobi integration-by-parts analysis](work/four-loop-bulk/jacobi-ibp.md) proves positivity for absolutely monotone sources but finds a negative moment already for the positive source $-\log r$, persisting on an unbounded balanced-index family. The full amplitude must be grouped before any sign claim.

As a less restrictive alternative, [positive upper primitives](work/four-loop-bulk/upper-density.md) of a signed density suffice for all sufficiently high third indices. An explicit endpoint-mass versus negative-mass budget gives a finite primitive order. A uniform application would leave finitely many genuine bulk slabs; neither their positivity nor a uniform budget is yet established.

Two bounded uniform extractions now retain the actual amplitude's leading density. The [large-negative-$w$ endpoint theorem](work/four-loop-bulk/density-endpoint-tensor.md) gives $\mathcal W_{ij}(r)\sim13\log^5(1/r)/(640ij)$ for every fixed positive pair as $r\to0$, without an index-independent threshold. The [joint-corner polynomial](work/four-loop-bulk/density-leading.md) has thirteen positive mixed monomials and controls fixed positive logarithmic rays. Independently, the [complete mixed double-scaling extraction](work/four-loop-bulk/density-principal.md) retains fifteen nonzero ordered logarithmic coefficients as exact HPLs of $r$. Its highest-degree sector is positive for every $0<r<1$ and has explicit positive harmonic coefficients. Lower logarithmic terms, power corrections, and uniform remainder bounds remain open; none of these leading-sector results substitutes for the full density theorem.

The complementary [threshold theorem](work/four-loop-bulk/density-threshold.md) now proves a positive leading $r\to1$ coefficient for every fixed pair. If $a_{mn}>0$ are the Taylor moments of the scalar-hexagon cut at zero cut parameter, then

\[
\mathcal W_{ij}(r)=\kappa_{ij}\log^4\frac r{1-r}+O_{ij}(\log^3\tfrac r{1-r}),
\qquad \kappa_{ij}=\frac5{128ij}(i a_{i,j-1}+j a_{i-1,j})>0.
\]

Consequently $c_{ijk}=\kappa_{ij}\log^4k/k+O_{ij}(\log^3k/k)$ at fixed $i,j$, so every such coefficient family has an eventual positive tail. Every fixed-pair density is positive near both endpoints. The endpoint neighborhoods and remainder constants are not uniform in the transverse indices; the middle density and arbitrary initial moments remain unproved.

[The compensated Mellin family](work/combined-mellin-family.md) has a proof at every even order, using a positive Volterra recurrence for the normalized bilinear moment; its even generating function is CM for real $|s|<1$. It remains a useful positive family, but does not resolve the new amplitude sector.

The [joint two-parameter Mellin candidate](work/joint-mellin.md) is now excluded for that purpose. Exact Horn equations identify all cubic and quartic pure-function candidates. A [kinematic Mellin transform and eight-branch origin expansion](work/joint-mellin/mellin-barnes.md), followed by [homogeneous branch classification](work/joint-mellin/branch-class.md), show that physical normalization ambiguities change only lower-weight products at the primitive level. The cubic family detects a new weight-six class, but all three amplitude-detecting degree-seven witnesses vanish on every quartic joint coefficient. They remain nonzero on the actual amplitude. Thus adding the entire quartic family, cyclic ladders, and all lower products still cannot represent the required sector. The same obstruction applies to raw positive quartic logarithmic moments; full finite-constant function identities are not asserted.

The next [physical logarithmic-moment candidate](work/physical-log-moment.md) instead inserts quadratic odd-parameter logarithms into the two-loop ladder's positive rung measure. Its nine cyclic raw scalar kernels are globally CM. [Uniform algebraic purity](work/physical-log-moment/purity.md) is now proved at every Mellin degree by three simple-pole integrations; the rung adds one linear intermediate letter but changes neither the quadratic denominator nor the final conic. The actual nine-letter alphabet, function-space membership, and overlap with the required amplitude classes remain unknown. The weighted kinematic Mellin transform fixes the physical branch. A [Dirichlet reduction](work/physical-log-moment/dirichlet-source.md) evaluates both rung-derivative source transforms in rational-polygamma form. A [finite source elimination](work/physical-log-moment/elimination.md) gives a closed third-order equation driven by unweighted moments through cubic degree, retaining gamma-normalization terms and controlling the canceled Euler kernel.

The [bounded identification test](work/physical-log-moment/identification.md) verifies the physical zero moment exactly and detects the new cubic primitive class in its source system, but does not transfer that image to the weighted kernel. Both first moments fail the supplied thirteen-dimensional odd weight-six ansatz even after its minimal period extension. This excludes only those restricted ansätze: general kinematic products and possible additional pure classes remain available. An independent [line-density obstruction](work/physical-log-moment/ray.md) proves that keeping the rung fixed and inserting a final log ratio is not the old indexed physical-ladder deformation. Matching the highest origin logarithms would miss this full-function distinction.

The [67-product extension](work/physical-log-moment/product-space.md), together with the 13 supplied odd weight-six functions, was excluded by an exact necessary differential certificate. The subsequent [complete published-space test](work/physical-log-moment/full-basis-fit.md) includes all 122 physical odd weight-six directions, with products and periods. Its matrix has rank 121 and either augmented source has rank 122. A rational left certificate annihilates every column and evaluates the sources to $-25/18$ and $-25/9$; it is separately blind to both weight-five period directions, so no independence assumption about $\zeta_5$ and $\zeta_2\zeta_3$ enters.

More decisively, [maximal-symbol projection](work/physical-log-moment/full-basis-symbol-fit.md) gives rank 115 and augmented rank 116 for each first moment. Every homogeneous direction is a zero-symbol period product. Thus the mismatch is not repaired by period-valued lower-weight additions within the physical first-entry class. The weighted moments remain pure algebraic MPLs and their raw square moments remain CM. These results do not prove a new alphabet letter, exclude a nine-letter extension with nonphysical first entries, or exclude cancellations among higher moments or other kernels. No quadratic weighted primitive match is claimed.

The [joint two-source test](work/physical-log-moment/full-basis-combination.md) excludes every nonzero constant combination of the two first moments for the fixed rung orientation, including the centered direction. The joint augmented ranks are 123 for the full-function matrix and 117 for the maximal-symbol matrix; two exact left witnesses map the two sources to the identity matrix. Thus changing the Mellin tangent direction or a kinematics-independent normalization does not repair this first-order symbol obstruction. This does not exclude an even-moment cancellation or a combination across different rung orientations.

The complete-space adapter also exposed an [apparent period inconsistency](work/physical-log-moment/full-basis-period.md) in the printed lower $Q_{\rm ep}$ coproduct. The uniquely determined correction restores its finite boundary condition and all 858 imported weight-six integrability equations. Byte-exact source files are preserved. This source correction requires review, but is proportional to $\zeta_4$ and therefore invisible to the maximal-symbol exclusion.

The [weighted branch theorem](work/physical-log-moment/branch-source.md) classifies the homogeneous full coupled source block using eight scalar-hexagon monodromies and eight logarithmically weighted lifts, of base kinematic weight at most four. It controls primitive ambiguities only after the full source block is verified, not from the two eliminated necessary equations alone. [Complete aligned first-moment origin data](work/physical-log-moment/branch-origin.md) retain the physical zeta terms. The logarithmic lift itself fails a complete first-entry weight-four basis test by a nonconstant leading-power discrepancy, despite its algebraic purity and soft-limit vanishing; its additional alphabet or branch content remains to be diagnosed.

## Next direction

1. Prioritize CM of the actual four-loop bulk kernel $-\mathcal E^{(4)}_{uvw}$ through its exact coefficient recurrence and two-index spectral density. Both endpoint leading coefficients are now positive for every fixed pair; make their estimates quantitative in the transverse indices and control the middle density or its negative-mass budget. Use the completed $\mathcal W_{11},\mathcal W_{22}$ proofs and the exact double-scaling tensor as inputs. Lower logarithms, power corrections, and every small-index slab still require control. Positive principal sectors alone are insufficient. The full face theorem and pure-sector repair would then complete the four-loop simplex proof.
2. Keep the weighted-kernel route at its established scope: the first moments fail the complete physical first-entry symbol class. Before any higher-degree basis solve, identify a mechanism that removes the nonphysical symbol content, or use a different physically controlled positive integral family. A broader algebraic alphabet or nonphysical first entries must not be silently identified with the amplitude's functions. The full coupled-source branch theorem remains available for a future valid representation.
3. Seek an amplitude-preserving all-loop construction with graded positive kernels, retaining products, cusp terms, and finite normalization. The simple single-field moment ansatz and fixed finite-rank graded Gaussian model are excluded. The remaining operator mechanism has explicit necessary conditions but no physical realization. The physical ladder and all-even compensated Mellin theorems remain constructive positive families, without exhausting the amplitude.
4. Use the available four- and five-loop evaluators to challenge specific new hypotheses at independent-variable and asymmetric points. The primitive obstruction vanishes on the diagonal, so diagonal data alone would miss it. Avoid repeating unchanged positive samples or treating finite scans as derivative-order proofs.

[The structural note](work/cm-structure.md) supplies the downward-domain geometry and a certified finite-difference route to counterexamples. The new fixed-loop proofs remain pending independent review; under ENTRY.md, exploratory progress rather than routine independent rechecking remains the team's task.

## Continuation

On resumption, read [ENTRY.md](ENTRY.md) in full, then this file and the relevant route note. The source files used for research are preserved with provenance in the corresponding `work/` subdirectory; they remain reference material. Keep the all-loop goal active until the actual proposition is proved or refuted, or an explicit stopping constraint is reached.

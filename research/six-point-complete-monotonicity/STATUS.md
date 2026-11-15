# Research status

Updated 2026-11-15. **The all-loop amplitude proposition remains unresolved.** The exploration has a complete two-loop argument, complete monotonicity of the physical scalar odd-ladder family at every fixed order, three-loop boundary and component results, and analytic obstructions to stronger logarithmic and uniform-comparison strategies. Those auxiliary refutations are not counterexamples to the specified amplitude. The new derivations have not been independently reviewed.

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
| Three-loop boundary family | Every signed derivative with index $(i,1,0)$ or $(i,2,0)$ of $-\mathcal E^{(3)}$ at $(u,1,1)$, for $i\ge0$ | [First normal proof and second normal certificate](work/three-loop-face.md); the full bivariate face remains open |
| Three-loop subtraction | The explicit counterterm $C$ is CM on the simplex $S$ | [Positive cross-log and ordered-parameter proof](work/amplitude-counterterm.md) |
| Three-loop regrouped integral | The entire $\mathcal I_\eta$ is CM on the unit cube; its combined Mellin part is CM on the positive octant | [Positive physical weight and combined Mellin Laplace density](work/amplitude-kernel.md); the effective counterterm remains open |
| Three-loop enveloping kernel | Each $-P_i/\sqrt\Delta$ is CM on the entire positive octant | [Centered Mellin and positive-density proof](work/ladder-kernel.md) |
| Physical odd-ladder family | $-\mathcal O^{(L)}/\sqrt\Delta=-\partial_w\Omega^{(L+1)}$ is CM on the positive octant for every fixed $L\ge1$ | [Full integral recursion and positive Laplace kernel](work/physical-ladder.md) |
| Double-scaling model through five loops | Every derivative sign of the leading-power model as $v,w\to0$ at fixed $u$ | [Lower-loop HPL proof](work/higher-loop.md) and [exact four- and five-loop certificate](work/hpl-certificate.md) |
| All-loop origin model | Conditional CM mechanism, exact octagon coefficient signs, and scalar-sign evidence through 25 loops of a conjectural model | [Origin note](work/origin.md) |
| Full three-loop amplitude | 740 sampled signed Taylor coefficients positive; orders through ten at two points and through six at two origin diagnostics | [Full-function evaluator and run record](work/three-loop-scan.md); numerical evidence only |
| Full four-loop amplitude | All 165 sampled coefficients through total derivative order eight positive at $(0.1,0.1,0.1)$ | [Four-loop run record](work/four-loop-scan.md); numerical evidence only |
| Full five-loop amplitude | All 84 sampled coefficients through total derivative order six positive at $(0.1,0.1,0.1)$ | [Five-loop run record](work/five-loop-scan.md); numerical evidence only |
| Asymmetric full-amplitude test | All 84 three-loop coefficients through total derivative order six positive at $(0.8,0.1,0.005)$ | [Coordinatewise continuation](work/asymmetric-scan.md); numerical evidence only |
| Asymmetric five-loop test | All 84 five-loop coefficients through total derivative order six positive at $(0.8,0.1,0.005)$ | [Five-loop coordinate continuation](work/five-loop-asymmetric.md); numerical evidence only |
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

The [five-loop extension](work/five-loop-scan.md) additionally uses a certified genuine $\zeta(7,3)$ boundary value. The amplitude and its sampled derivatives are still numerical, with $\mathcal E^{(5)}(0.1,0.1,0.1)\approx-9489.4371611953352$. The [asymmetric three-loop calculation](work/asymmetric-scan.md) transports the full functions along a coordinatewise path inside $P$ and evaluates the jet at $(0.8,0.1,0.005)$. Its positive signs cannot be inferred from the earlier diagonal samples.

The [asymmetric five-loop continuation](work/five-loop-asymmetric.md) gives $\mathcal E^{(5)}(0.8,0.1,0.005)\approx-14713.222091361915$ and 84 positive signed coefficients. A separate [three-loop extension](work/counterterm-scan.md) added 15 full-support asymmetric derivatives of total amplitude order seven, all positive. These are targeted finite tests, not global sign certificates.

[The simplex-extension diagnostic](work/simplex-extension.md) found 84 positive signed three-loop coefficients through order six at $(0.32,0.32,0.32)$. That point lies in $S$ but outside $P$; the result only tests whether a stronger simplex theorem is plausible and does not enlarge the original target's tested-point count.

## Obstacle

At higher loops, positivity of separate finite scalar integrals does not by itself survive the amplitude's linear combinations and infrared normalization. The task requires a positive representation or sign-preserving recursion for the actual normalized amplitude coefficients.

[The three-loop calculation](work/three-loop.md) identifies an exact odd coproduct sector that cannot be expressed as products of the scalar hexagon and weight-two hexagon functions. It does lie in the larger cyclic double-pentaladder function space, and an explicit finite decomposition is available. Both its enveloping and physical scalar kernels now have full CM proofs. The physical proof uses an exact, convention-controlled Wilson-loop recursion and a positive Laplace representation for $k(XY,w)=\log(XY/w)/(XY-w)$.

The remaining issue is quantitative compensation. In the [exact triple-derivative reduction](work/three-loop-mixed.md), the even contribution is strictly negative on the whole positive diagonal. The [cancellation analysis](work/three-loop-cancellation.md) proves that the enveloping contribution is CM on the simplex, but is too small to absorb that negative term near the origin. The physical contribution cannot simply be replaced by a fixed positive multiple of the enveloping one: every such uniform comparison fails along anisotropic origin paths. The full amplitude's independent-variable derivatives must be combined before asserting their signs.

The [ordered rung representation](work/ladder-comparison/proof.md) expresses the physical and enveloping terms with the same two-parameter kinematic kernel and explicit parameter weights. It is a concrete basis for a more faithful regrouping. The boundary-line pure derivative theorem supplies another part of the two-loop-style strategy, but transporting it into $P$ still requires the missing full-amplitude mixed inequalities.

A new exact primitive reconstruction in [the cancellation note](work/three-loop-cancellation.md) simplifies the remaining counterterm: after subtracting a specified cyclic even-ladder combination $\mathcal L$,

\[
\partial_{uvw}(\mathcal E^{(3)}-\mathcal L)
=-\frac1{16uvw}\left[\sum_{\rm cyc}\frac{K_u}{1-u}+(1-u-v-w)\Phi_6\right].
\]

Here $K_u$ is an explicit positive logarithmic polynomial plus univariate HPLs. The complete counterterm, including its $1/(16uvw)$ factor, is now proved CM on $S$. Its cross-ratio logarithms have the positive completion $[\tfrac12\log^2(v/w)+\zeta_2]/(vw)=\tfrac12\int e^{-va-wb}\log^2(a/b)\,da\,db$; the remaining univariate terms have positive ordered HPL integrals. This theorem controls the subtracted function, and does not make the difference CM.

## Current combined representation

[The full-amplitude kernel calculation](work/amplitude-kernel.md) now expresses $\partial_{uvw}\mathcal E^{(3)}$ using only the common physical and Mellin rung weights, with every finite counterterm retained. Its initial raw density is negative near a parameter corner, so it is not a pointwise positivity certificate.

Integrating the rational part exactly gives the sharper identity

\[
\partial_{uvw}\mathcal E^{(3)}=\mathcal I_\eta-C_{\rm eff},
\qquad C_{\rm eff}=C+C_{\rm b}+C_{\rm R}.
\]

The explicit formulas are in the kernel note. The entire $\mathcal I_\eta$ is now CM on the cube. The physical-weight part has a pointwise CM kernel, and the combined Mellin part has a new positive Laplace density on the full positive octant. Separately, $-C_{\rm R}$ and $C_{\rm b}$ are CM on the cube, while $C$ is CM on $S$. These separate counterterm results do not establish CM of $-C_{\rm eff}$; subtraction does not preserve the property.

The entire leading-power origin expression cancels from $\mathcal I_\eta$, including zeta-valued lower logarithms. Its first-power highest-logarithmic term is positive on every fixed positive anisotropic origin ray. Meanwhile $-C_{\rm eff}$ supplies the amplitude's leading-power behavior. These controlled asymptotics support the regrouping without proving its global signs.

[The targeted separation test](work/amplitude-separation-scan.md) found 120 positive signed coefficients of $\mathcal I_\eta$ and $-C_{\rm eff}$ through additional derivative order three at $(0.1,0.1,0.1)$, $(0.24,0.24,0.24)$, and $(0.8,0.1,0.005)$. It reused the existing amplitude jets and evaluated new bivariate moments; quadrature errors are not certified. The proposed separate-CM theorem survives these finite tests but remains unproved.

[The combined Mellin proof](work/amplitude-kernel/mellin-log.md) retains the external weighted derivatives before taking the second Mellin moment. Two parameter integrations by parts and an inverse Laplace transformation reduce its sign to three inequalities for a normalized bilinear moment. Positive mixtures of gamma distributions prove those inequalities, giving CM of the required combined moment on the entire positive octant. Individual auxiliary $U_2,V_2$ fail CM; their compensation is essential. This establishes the integral half of the proposed separation, not the amplitude theorem.

[The complementary Mellin line calculation](work/amplitude-kernel/mellin-line.md) gives an exact formula for every Taylor coefficient on $u=v=1$. Every even Mellin coefficient $[s^{2r}]M_s(1,1,w)$ is CM for $0<w<1$, with no derivative-order cutoff. The global proof covers the physical case $r=1$; a bulk extension to higher Mellin moments is not claimed or required for the present three-loop integral.

[The effective-counterterm analysis](work/amplitude-kernel/effective-counterterm.md) establishes a positive exact reference value, controlled CM leading coefficients in small-variable limits, and an explicit global Taylor criterion. Every coefficient of $-C_{\rm eff}$ at $(1,1,1)$ is a rational combination of $\zeta_4,\zeta_2,1$, with exact finite harmonic and moment formulas. The unresolved inequality retains the whole subtraction. CM of the stronger numerator $-16uvwC_{\rm eff}$ is analytically false at $(1/5,1/5,1/5)$, so the prefactor cannot be discarded. The effective counterterm itself becomes negative on the large diagonal outside the cube, excluding a bare positive Laplace-rate measure by analytic continuation. Its Taylor coefficients also fail coordinatewise monotonicity. Neither obstruction refutes their nonnegativity or CM on the target domain; both exclude overly strong proof shortcuts.

[The common projective hexagon measure](work/hexagon-weight.md) places all three cyclic physical and enveloping weights over the same Feynman polynomial, affine in $u,v,w$. The direct cyclic density is now explicitly negative at the interior parameter point $\alpha_i=1$ for every diagonal $0<u=v=w<1/3$, including points in $P$. Thus merely combining the cycles in this measure does not supply pointwise positivity. Further parameter integration or rearrangement, with all boundary terms retained, is required; this is not an amplitude counterexample.

[The second normal family](work/three-loop-face/normal-family.md) extends the exact face information to every tangential derivative of the second normal derivative. Its all-normal-order recurrence reduces the principal generating function to 53 tensor products of ordinary HPLs. Positivity of that finite tensor expression and uniform control of the remaining polynomial terms are still missing.

[The conditional value reduction](work/three-loop-value.md) shows that the stronger cube theorem for all nonzero three-loop derivative signs would automatically give $-\mathcal E^{(3)}>779/1000$ throughout $S$. It uses a finite cubic Taylor bound with rigorously enclosed constants. Together, the missing bulk cube theorem for $\mathcal E^{(3)}_{uvw}$ and the full face mixed theorem would imply that hypothesis by boundary transport. The conditional reduction does not treat either missing statement as established.

[The all-loop representation route](work/all-loop-representation.md) fixes the OPE normalization and gives an explicit standard OPE kernel with a wrong second derivative. It also exhibits a positive-log helicity resummation, while showing that the unresummed tower fails to converge absolutely on part of $P$. A viable OPE or insertion argument needs the full normalized sum and its product terms.

[The $\bar Q$ route](work/qbar-representation.md) gives an exact amplitude-preserving recurrence with the BDS-like transition factor and cusp terms retained. A positive twistor insertion does not generically preserve CM after the cross-ratio substitution, and the fermionic residue has kernels of both signs. Equal-weight parity pairing produces a positive Stieltjes kernel in one coordinate, but the actual subtracted heptagon combination and all mixed derivatives remain uncontrolled.

Boundary limits leave a concrete gap: the two-loop leading-power origin model has identically zero $\partial_u\partial_v\partial_w$, although the full amplitude has a nonzero derivative. Power corrections therefore contain entire derivative sectors. No step in this exploration treats small errors in amplitude values as bounds on arbitrary derivatives.

## Next direction

1. Continue from the exact $\mathcal I_\eta-C_{\rm eff}$ representation. The integral $\mathcal I_\eta$ is now proved CM on the cube, including its previously signed Mellin contribution. The remaining sufficient bulk theorem is CM of $-C_{\rm eff}$; if it fails, seek a direct compensation inequality with $\mathcal I_\eta$ rather than treating the auxiliary failure as an amplitude counterexample.
2. For $-C_{\rm eff}$, address the explicit full cyclic moment inequality in [the coefficient reduction](work/amplitude-kernel/effective-series.md), or derive a representation with explicit bounded-domain factors and the entire $(uvw)^{-1}$ prefactor. A bare positive Laplace measure and monotone-index induction are excluded. The successful gamma-mixture mechanism for the combined Mellin term may inform the moment comparison, but does not by itself prove the counterterm inequality.
3. Complete the bivariate face mixed-derivative theorem if the cube transport strategy is retained. The first two normal families and the 53-term tensor principal part are available. Uniform harmonic tails and lower-polynomial terms require control; finite positive coefficients do not settle the face. The conditional cubic bound then handles the value sign on $S$.
4. Use the full-function evaluators to challenge specific amplitude or kernel hypotheses at interior asymmetric points. Results through five loops and the coordinatewise transport are available; preserve the normalization, genuine multiple-zeta constants, and numerical/proof distinction.
5. In the exact $\bar Q$, OPE, or insertion representations, retain the normalized subtracted combination and product terms. A proof requiring CM of every connected logarithmic coefficient, or generic preservation under the insertion map, is excluded. Boundary recurrences and the origin model remain subsidiary problems with limited scope.

[The structural note](work/cm-structure.md) supplies the downward-domain geometry, a sufficient formal logarithm-to-amplitude closure criterion, and a certified finite-difference route to counterexamples. It also records why global Laplace and moment-positivity arguments do not follow from CM on this bounded domain.

## Continuation

On resumption, read [ENTRY.md](ENTRY.md) in full, then this file and the relevant route note. The source files used for research are preserved with provenance in the corresponding `work/` subdirectory; they remain reference material. Keep the all-loop goal active until the actual proposition is proved or refuted, or an explicit stopping constraint is reached.

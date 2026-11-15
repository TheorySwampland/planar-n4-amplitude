# Endpoint region and the nonlinear source

The finite-regulator source has longitudinal regions that are lost by the fixed-\(\tau\) pullback. Their exact rational prefactors distinguish the nonlinear BDS term from the other NMHV source terms: the tree combination suppresses the right endpoint by an extra power of the regulator, while the left endpoint has an unsuppressed measure and two distinct moving prefactor poles. This identifies a concrete regional remainder calculation needed to decide the omitted BDS term. It does not establish that term's complete integrated contribution.

## Prescription and source boundary

The [periodic equation, arXiv:2610.30633v1, section 2.3 and appendix A](https://arxiv.org/html/2610.30633v1) prescribes the transverse residue of the combined longitudinal integral, with common source/subtraction cutoffs and analytic continuation. Its section 5.2 leaves finite Ward–kink endpoint matching unresolved. The derivations below use the finite twistor path already recorded in [qbar-source.md](qbar-source.md), rather than treating the fixed-parameter expansion as uniform.

Write \(e=\epsilon\), \(s=1-u=v+w\), \(D=1-e+e^2\), and \(E=1-e+\tau\). Two exact adjacent invariants and one three-particle invariant are

\[
u_2=\frac{\tau v-e(u+v)}{E},\qquad
u_3=\frac{e^2w}{D},\qquad
v_4=\frac{1+\tau u}{E}.
\]

Thus the physical channel \(u_2=0\) lies at

\[
\tau_* = e\frac{u+v}{v}.
\tag{1}
\]

For real positive \(e\), this pole approaches the endpoint from within the positive integration interval. A finite-regulator implementation must carry the original contour continuation; replacing it silently by an undeformed real integral or an unspecified principal value changes the prescription.

## Soft scaling and nested alignment

The generic soft regions are \(\tau=eT\), where the third momentum is \(O(e)\), and \(\tau=T/e\), where the fourth momentum is \(O(e)\). Exact spinors in the recorded patch are, up to the consistent spinor-index convention,

\[
\lambda_3=(1,1),\qquad
\widetilde\lambda_3=\frac{(-\tau w,\tau v-e)}{E},
\]

\[
\lambda_4=(1+e\tau,D),\qquad
\widetilde\lambda_4=
\frac{(-(1-e)w,(1-e)v+e)}{ED}.
\tag{2}
\]

They show the soft scaling directly; it is not inferred from just one small invariant.

There are also nested adjacent-channel balances:

\[
\tau=\tau_*+e^2T:
\quad u_2=e^2vT+O(e^3),\quad u_3=e^2w+O(e^3),
\]

\[
\tau=T/e^2:
\quad u_3=e^2w+O(e^3),\quad u_4=e^2w/T+O(e^3).
\tag{3}
\]

These are directional soft-collinear regions. They are not uniform momentum scaling by \(e^2\): in the first, \(1-v_4=euw/v+O(e^2)\), and in the second, \(1-v_1=ev+O(e^2)\). The soft momentum itself is still \(O(e)\), with an additional alignment suppressing adjacent dot products.

The exact rational prefactors have Newton balances \(\tau=e^aT\) at \(a=-1,0,1\). The \(a=\pm2\) balances in (3) are additional balances of invariant ratios, not new rational-prefactor Newton vertices. This does not claim an exhaustive expansion-by-regions theorem for all MPL letters: their moving branch points must also be followed.

## Two left prefactor poles

Besides (1), the four-bracket \(\langle2,3,4,0\rangle\) contains the factor

\[
\mathcal D=e-s\tau+ew\tau+e^2(u+v)\tau-ev\tau^2.
\]

Its positive root is

\[
\tau_{\mathrm{aux}}=\frac e s+\frac{e^2w}{s^2}+O(e^3),
\qquad
\frac{u+v}{v}-\frac1s=\frac{uw}{vs}>0.
\tag{4}
\]

It is therefore distinct from the physical channel pole at order \(e\). The exact tree combination cancels the \(\mathcal D\) denominator, while individual projected prefactors retain it. The displayed NMHV supplement's particular spurious bracket \(\langle3,4,1^+,3^+\rangle=-e(s+eu)\) is a different expression; no identification of (4) with that representative is assumed.

## Exact tree enhancement

Let \(O_i(e,\tau)\) and \(B_i(e,\tau)\) be the finite-regulator projected five-brackets in the common ordering used by the source calculation. Define

\[
H_T(e,\tau)=\frac{e^2}{2}\sum_{i=1}^4(O_i-B_i).
\]

For fixed \(\tau\), its limit is the recorded bare tree kernel \(k_T(\tau)\). The exact regional calculation gives

\[
H_T(e,eT)\,e\,dT
=\frac{dT}{w(u+v-vT)}+O(e),
\tag{5}
\]

and in the nested physical-channel patch,

\[
H_T(e,\tau_*+e^2T)e^2dT
=-\frac{dT}{vwT}+O(e).
\tag{6}
\]

At the right endpoint,

\[
H_T(e,T/e)\frac{dT}{e}
=e\,\frac{T(uv+u+v^2)-(u^2+uv+v)}{T^2uvw}\,dT+O(e^2),
\tag{7}
\]

\[
H_T(e,T/e^2)\frac{dT}{e^2}
=e\,\frac{uv+u+v^2}{Tuvw}\,dT+O(e^2).
\tag{8}
\]

Equations (5)–(8) include the Jacobian. The right suppression is a cancellation in the tree sum: individual even, odd, and triangle-prefactor measures can remain \(O(1)\). It cannot be applied to the entire NMHV ratio source.

These results and the exact rational tree expression are in [qbar-endpoint-geometry.json](qbar-endpoint-geometry.json), produced by [qbar-endpoint-geometry.py](qbar-endpoint-geometry.py). The triangle fields named `triangle1_trace` and `triangle2_trace` retain the algebraic-root normalization separately; they are not by themselves the full triangle kernels.

## Consequence for the omitted BDS term

Put

\[
\Delta R(e,\tau)=R_4^{(2)}(e,\tau)-R_3^{(2)}(u,v,w).
\]

Its omitted contribution is \(\int H_T(e,\tau)\Delta R(e,\tau)d\tau\). The fixed-\(\tau\) limit is zero, but (5) and (6) show exactly why that does not settle the integral. The regional quantities to compute are

\[
\Delta R_L(T)=\lim_{e\to0}\Delta R(e,eT),\qquad
\Delta R_{LC}(T)=\lim_{e\to0}\Delta R(e,\tau_*+e^2T),
\tag{9}
\]

with their logarithmic expansions if a simple limit does not exist. A nonzero leading weight-four symbol in either regional remainder can contribute a weight-five symbol through the unsuppressed logarithmic measures in (5) and (6). This is not removed merely by the absence of a stronger fixed-parameter transverse pole.

Ordinary soft and collinear factorization predicts the vanishing of \(\Delta R_L\) away from the moving singular directions. It does not by itself prove a uniform estimate in the nested patch. For example, a pure MPL may vanish when either of two small parameters is taken to zero first while retaining a ratio-dependent value when they vanish together. That logical issue applies to the exchange of limits, without asserting that the physical remainder has such a term.

A sufficient local bound is \(\Delta R=O(e^\alpha\log^m e)\), \(\alpha>0\), uniformly on each compact regional contour after the common pole deformation. Under that bound the left regional contributions vanish. The right contribution is additionally suppressed by (7) and (8) if the remainder has at most logarithmic growth there. Matching overlaps and removing the common endpoint cutoff must still be done on the combined source; a power of \(e\) multiplying a separately divergent endpoint integral is not by itself a finite answer.

Thus the exact prefactor calculation narrows the possible BDS correction to a left soft-collinear matching problem. It does not yet justify dropping the nonlinear term globally. The available independent four-point remainder coproduct is the appropriate input for evaluating (9).

## Highest-logarithm compatibility

The periodic paper's section 5.2 gives a one-loop Mellin multiplier \(h_\psi(\nu)\) and tree transform \(I_0(\nu)\). A useful conditional prediction follows if the highest collinear logarithms are generated by multiplicative propagation of that same bulk mode, without endpoint mixing:

\[
I(\nu,\ell;g)=I_0(\nu)
\left[1+g^2h_\psi(\nu)\ell+
\frac{g^4}{2}h_\psi(\nu)^2\ell^2+\cdots\right],
\qquad\ell=\log e.
\]

In the convention \(F=\sum_k\ell^kF_k/k!\), this predicts

\[
\int_0^\infty d\tau\,\tau^\nu K_{2,2}(\tau)
=h_\psi(\nu)^2I_0(\nu).
\tag{10}
\]

Here \(K_{2,2}\) is the fully completed highest-logarithm coefficient, not just the five fixed-region symbols. Since

\[
h_\psi(\nu)=-4\zeta_3\nu^2+O(\nu^4),\qquad
I_0(\nu)=-\frac1{vw\nu}+O(1),
\]

the right side begins at \(-16\zeta_3^2\nu^3/(vw)\). Under these hypotheses its zeroth, first, and second \(\log\tau\) moments vanish, and its third moment is \(-96\zeta_3^2/(vw)\).

Equation (10) is a mechanism test, not a consequence established for the physical two-loop source. Weight-two constants missing from the coefficient symbols and finite endpoint/terminal matching can affect its function-level version. The separate bulk highest-logarithm integration is consistent with cancellation at maximal-symbol level, but leaves \(\zeta_2\log\) terms for the chosen representatives; those terms cannot be diagnosed from the symbols alone.

## Status

The moving channel, regional scales, finite tree enhancement, and suppression statements above are derived from exact rational kinematics and prefactors. The regional four-point remainder limits in (9), their matched endpoint integral, and the physical Mellin identity (10) remain to be calculated. These are specific missing inputs; no endpoint cancellation or counterexample to the all-loop antipodal proposition is claimed.

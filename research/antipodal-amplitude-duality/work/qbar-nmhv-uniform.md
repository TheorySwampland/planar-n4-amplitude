# Uniform NMHV endpoint estimate

Date: 2026-11-15. The actual two-loop NMHV source admits a finite-order matched endpoint estimate in the negative transverse sector and in the ordinary continued positive-sector prescription. The full alphabet has been resolved at the endpoint corners, rather than importing the smaller MHV divisor calculation. Subject to the stated regular-singular MPL and common-cutoff interpretation, its leading maximal-length integral is the integral of its fixed-longitudinal leading source. This is a statement about exchanging the endpoint and transverse limits in the displayed source, not a proof of the periodic Ward equation or antipodal duality. The argument is provisional and has not received an independent review.

The positive sector required two additional calculations: logarithmic divisors approach the unsuppressed spurious prefactor pole at widths \(h^3\) and \(h^4\). Their complete leading source tensors now vanish exactly, with all regulator logarithms retained. The divisor calculation also proves that this hierarchy terminates. Thus no leading endpoint maximal symbol is supplied by these deeper strata.

## Statement

Let \(\omega(e,\tau)\) be the complete projected two-loop NMHV coefficient one-form, with the finite-regulator rational even/odd prefactors, both root-normalized triangle prefactors, and the established common sign convention. Let \(\omega_0(e,\tau)\) be its complete fixed-\(\tau\) order-\(e^0\) expansion, including the polynomial in \(\log e\). It is the bulk source assembled in [qbar-source-assembly.md](qbar-source-assembly.md). The nonlinear BDS conversion is handled separately in [qbar-endpoint-global.md](qbar-endpoint-global.md).

On a compact generic external neighborhood in the open simplex, first take \(e=-h\), \(h>0\), and continue the finite source with its inherited branches. In the maximal iterated-length quotient, the result is

\[
\operatorname{Lead}_{h\to0}\operatorname{FP}_{\rm common}
\int_{\gamma_{-h}}\bigl(\omega(-h,\tau)-\omega_0(-h,\tau)\bigr)=0.
\tag{1}
\]

Here the equality concerns length five after the one additional longitudinal integration. The common finite-part notation is coefficientwise bookkeeping for the same algebraic endpoint cutoff in both terms. It does not impose a new subtraction on the physical source. The endpoint-cutoff coefficients and the constant term of the difference carry a positive power of \(h\), possibly multiplied by logarithms. Thus ordinary algebraic cutoff transport cannot produce a missing order-zero maximal symbol from the difference.

The same statement holds for \(e=+h\) with the common physical contour prescription, by the direct positive-sector analysis below. The finite-order hypotheses are that the supplied weight-four coefficient symbols are represented by their regular-singular pure MPL systems, and that the combined source uses the common endpoint limit and analytic contour continuation already specified. No all-loop MPL hypothesis is made. Positive-weight periods multiplying shorter functions are retained in the full observable but vanish in this maximal-length quotient; one rational or algebraic longitudinal integration cannot restore the missing iterated length.

## Complete endpoint geometry

[qbar-nmhv-divisor.wl](qbar-nmhv-divisor.wl) takes exact rational norms of all 124 logarithmic arguments in the 88 retained letters and includes all five root squares. The union has 65 irreducible rational factors; the actual 78-letter input uses 52 norm factors, and including all five root squares gives 56 factors. Keeping all 65 gives a conservative clearance test. The exact Newton and corner records are [qbar-nmhv-divisor-balance.json](qbar-nmhv-divisor-balance.json).

The only generic balances \(\tau=h^aT\) are

\[
a=2,\quad1,\quad0,\quad-1.
\]

In particular, the \(h^2\) left scale is real and active: one norm contains \(e^2-2e\tau+\tau^2+u\tau\), which becomes \(h^2(1+uT)+O(h^3)\). It is harmless for the source measure, but must not be omitted from the alphabet geometry. The previously calculated right \(h^{-2}\) chart lies beyond the last generic Newton balance and controls the terminal right asymptotic region.

Every one of the 65 divisors is a monomial times a nonzero analytic unit at each of the following corner charts:

| Corner | Coordinate substitution |
| --- | --- |
| Deep left | \(e=-x,\ \tau=x^2y\) |
| Left \(2\leftrightarrow1\) overlap | \(e=-xy,\ \tau=xy^2\) |
| Left \(1\leftrightarrow0\) overlap | \(e=-xy,\ \tau=y\) |
| Right \(0\leftrightarrow-1\) overlap | \(e=-xy,\ \tau=1/x\) |
| Deep right | \(e=-x,\ \tau=1/(xy)\) |

The units at \(x=y=0\) factor only into nonzero simplex factors and \(1+u\). This is the exact information that prevents a hidden ratio-dependent boundary layer in an endpoint overlap. Square-root covers are unramified after extracting their displayed monomial powers, or become so after a finite ramified cover.

The negative left \(a=1\) front has possible longitudinal factors

\[
T,\quad T+\frac{w}{1-v},\quad T+\frac{u+v}{v},\quad
T+1,\quad T+1+u,\quad T+\frac1{1-u},
\]

none of which vanishes for \(T>0\). The \(a=2\) front adds only \(T+1/u\), also clear. On the right \(a=-1\) front, the finite positive collision locations are ordered exactly as

\[
\frac{u}{1-v}<u+v<1<\frac1{u+v}<\frac{1-u}{v}.
\tag{2}
\]

The four successive gaps are \(vw/(1-v)\), \(w\), \(w/(u+v)\), and \(uw/[v(u+v)]\). Hence they stay separated on every compact external neighborhood. The two outer locations are the only rational prefactor poles; the three inner locations are algebraic-letter collisions with a regular rational measure.

## Measure order

[qbar-nmhv-kernel-bound.py](qbar-nmhv-kernel-bound.py) enumerates the exact finite-regulator denominators and computes the new deep-left order. There are six longitudinal denominator factors, one quadratic and five linear. In the negative sector, four linear roots and the small root of the quadratic are negative. The only positive rational poles lie near the two outer points of (2). Their residues have an explicit factor \(h\), as already calculated in [qbar-nmhv-regional-prefactor.md](qbar-nmhv-regional-prefactor.md).

Both triangle denominator roots remain uniformly nonzero. To see this, compactify the ray with \(z=\tau/(1+\tau)\). At \(e=0\), \(r_2^2=(1-u)^2\), and \(r_1^2\) is the strictly positive conic polynomial on \(0\le z\le1\) proved in [collinear-root.md](collinear-root.md). The exact roots squared are continuous rational functions of \((e,z)\), with nonvanishing kinematic denominators near this compact set. Their positive lower bounds therefore persist for sufficiently small \(e\). Thus the triangle normalization cannot undo a positive measure power.

The relevant orders are:

* At \(\tau=hT\), the generic source measures are of order one, but the complete leading regional weight-four tensor is exactly zero.
* At \(\tau=h^2T\), every nonzero source measure is of order \(h\). No extra coefficient identity is needed for this front or its deeper left continuation.
* At \(\tau=T/h\), the generic measures are of order one, and the complete leading regional tensor is exactly zero. The \(\tau=T/h^2\) calculation independently gives zero in the terminal right regime.
* At a right rational pole, the local form is a bounded regular measure plus \(h\) times a simple logarithmic pole. Further blowups retain the factor \(h\), including when logarithmic letter zeros approach that pole.
* At any other finite front collision, the measure is regular. A further shrinking neighborhood contributes a positive Jacobian power; pure MPL coefficients grow only logarithmically after resolution.

The tensor cancellations are the existing exact results in [qbar-nmhv-endpoint.md](qbar-nmhv-endpoint.md). They include every regulator logarithm and are not inferred from a soft theorem.

## Matched pushforward

A finite triangular MPL connection with algebraic logarithmic letters becomes a logarithmic unipotent connection after resolving its divisors. In a corner chart, each coefficient has a convergent expansion in nonnegative rational powers of its local coordinates, multiplied by finite logarithmic polynomials. A vanishing full leading tensor means positive order in the corresponding face variable in the maximal-length quotient. Rational prefactors are then included through the measure orders just listed.

On each endpoint face, either the leading combined tensor vanishes or the entire measure has positive transverse order. At an endpoint overlap, the monomial-unit calculation makes the two boundary normal operators compatible. On the face meeting the bulk, subtracting \(\omega_0\) removes its normal operator; on the other face, the regional cancellation or measure suppression removes the endpoint normal operator. Thus the difference has positive total order on both faces. This is stronger than pointwise convergence at fixed scaled coordinate.

The remaining estimate is elementary on each chart. If \(h=x^a y^b\), integrate its power-log monomials against the local logarithmic fiber measure. A monomial of positive order on every relevant \(h=0\) face gives \(O(h^\alpha\log^N h)\) for some \(\alpha>0\). A zero fiber exponent adds logarithms or cutoff poles; it does not remove the positive transverse order. The finite number of charts gives a common positive exponent after taking the minimum. At an ordinary collision point the regular measure supplies the missing positive order; at a right rational pole its explicit \(h\) residue supplies it.

This establishes (1) in the negative sector, within the finite-order MPL and common-cutoff hypotheses. It also shows why the extra \(h^2\) alphabet scale does not require a new unsuppressed source symbol. No assumption that each individual even or triangle coefficient vanishes at an endpoint is used.

## Positive sector

Changing from \(e=-h\) to \(e=+h\) negates the scaled longitudinal variable on the odd-power fronts. Thus every positive collision of the negative right front moves off the positive right ray. The positive left front has the strictly ordered collision locations

\[
\frac{w}{1-v}<1<1+u<\frac1s<\frac{u+v}{v},\qquad s=1-u.
\]

The successive gaps are \(u/(1-v)\), \(u\), \(u^2/s\), and \(uw/(vs)\). The first three locations have regular rational measure, so their refinements have a positive Jacobian order. The last two are the spurious and physical prefactor poles. The front tensor identities already computed are algebraic identities in the scaled variable and continue with the inherited root branches; their vanishing is unaffected by the constant logarithmic signs. The \(h^2\) deep-left front remains clear and power suppressed.

The physical channel \(\tau=h(u+v)/v\) is fully clear: all 65 divisors are monomials times units in \(h,Y\) after \(\tau=h[(u+v)/v+Y]\). The previously computed physical-pole tensor therefore controls every deeper refinement there.

The spurious left pole needs more care. Its small root has the expansion

\[
\tau_p=\frac h s+\frac{h^2w}{s^2}
+\frac{h^3w(1-v)}{s^3}+O(h^4).
\]

Two active logarithmic norm divisors approach it:

\[
\tau_{52,81}-\tau_p=-\frac{uw}{s^3}h^3+O(h^4),
\qquad
\tau_{39}-\tau_p=-\frac{uw^2}{s^4}h^4+O(h^5).
\tag{3}
\]

No root-square discriminant vanishes there, so all five algebraic roots are locally analytic. A simple pole with an order-one residue could integrate a logarithmic transition at either scale in (3) to an order-one term; this is why the earlier \(h^2\) calculation was insufficient. The exact geometry is retained in [qbar-nmhv-pole-clearance.json](qbar-nmhv-pole-clearance.json).

The new [nested source calculation](qbar-nmhv-spurious-deep.md) evaluates both missing charts from the full downloaded coefficient tensors:

\[
\begin{aligned}
\tau&=h/s+h^2w/s^2+h^3T,\\
\tau&=h/s+h^2w/s^2+h^3w(1-v)/s^3+h^4T.
\end{aligned}
\]

In both, the only unsuppressed source is

\[
\frac{E_1+G_1-E_4-S_1}{sw(T-a_j)}\,dT,
\qquad
a_3=\frac{w(1-v)}{s^3},\quad
a_4=\frac{w(1-3v+v^2-u^2)}{s^4}.
\]

Its numerator is exactly zero as a full weight-four tensor, including every \(\log h\) term. The other nonzero measures start at orders \(h^2\) and \(h^3\), respectively. The four individual coefficient limits entering the numerator have no \(T\) letter and are each exactly identical to their earlier \(h^2\)-chart tensors; the result is not a cancellation obtained by discarding a regional logarithm. Root series through order six suffice: the maximal logarithmic-argument valuations are four and five in the two charts.

The terminal clearance test proves there is no further unresolved scale: after centering on the pole through order \(h^4\), all other 64 divisors have nonzero leading factors independent of the \(h^5\) local coordinate. With the exact pole itself as local coordinate, the final chart is normal crossing. The zero leading numerator consequently has positive transverse order there. The simple logarithmic measure adds logarithms but cannot remove that order. At the separated nearby logarithmic zeros the measure is regular, so any further shrinking refinement is power suppressed.

The same matched monomial argument therefore applies directly in the positive sector. It does not infer positive-sector uniformity solely from a negative-sector calculation or from monodromy. The inherited root orientations, common cutoff and local contour prescription still matter. A local side change around a simple pole gives a positive-weight \(2\pi i\) factor times at most four remaining iterated slots, so it cannot produce a length-five ambiguity. An independently reset root sign or an independently chosen finite endpoint subtraction is outside this statement.

## Reproduction

```text
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-nmhv-divisor.wl
uv run research/antipodal-amplitude-duality/work/qbar-nmhv-divisor.py
uv run research/antipodal-amplitude-duality/work/qbar-nmhv-pole-clearance.py
uv run research/antipodal-amplitude-duality/work/qbar-nmhv-kernel-bound.py
```

The new nested-chart reproduction commands are in [qbar-nmhv-spurious-deep.md](qbar-nmhv-spurious-deep.md); the five earlier regional tensors are reused without recomputation. The result concerns the finite two-loop source of a three-loop differential test. It does not fix a finite Ward–kink term outside that source and does not determine an all-loop physical recursion.

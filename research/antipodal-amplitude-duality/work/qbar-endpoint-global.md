# Global maximal-symbol control of the BDS term

The omitted nonlinear BDS term has zero leading length-five contribution for the ordinary common-cutoff realization of the source, provided the combined source is defined by the endpoint limit stated in the periodic equation. The argument uses the known finite pure-MPL remainder system, the computed regional symbols, and a negative transverse-regulator sector in which the approaching tree pole lies off the integration ray. It does not assume that pointwise vanishing alone permits exchanging limits.

This is a finite-order statement about the specified BDS conversion inside the proposed source integral. It does not establish the all-loop Ward equation, its finite terminal matching, the finite bulk source, or antipodal duality. The argument below has not received independent review.

## Statement and prescription

Write

\[
\Delta R(e,\tau)=R_4^{(2)}(e,\tau)-R_3^{(2)}(u,v,w),
\qquad
I_B(e)=\int_{\gamma_e}H_T(e,\tau)\Delta R(e,\tau)\,d\tau,
\]

with the exact normalized tree kernel and exact insertion path already recorded. First work on a compact external neighborhood \(K\) in a generic algebraic chart of the open simplex. This is enough to establish an identity of maximal symbols. The resulting zero identity extends to other ordinary Euclidean germs by analytic continuation; a uniform estimate over an external root-collision locus is not being substituted for that continuation.

The [periodic paper's prescription](qbar-contour-prescription.md) takes the transverse residue after the **combined** longitudinal integral and uses common coordinates, cutoffs, and analytic continuation for its source and subtraction. It does not prescribe a standalone Mellin or Hadamard finite part for \(I_B\). Accordingly, the finite-part notation below is auxiliary linear bookkeeping: expand both pieces with the same endpoint cutoff, and select the constant term in that expansion. If the combined endpoint limit exists, its value is the sum of the two constant terms, since its divergent cutoff coefficients cancel.

The allowed cutoff changes are the algebraic coordinate transports used by the source: finite algebraic factors, and their power or logarithmic asymptotics as \(e\to0\). No exponentially correlated artificial cutoff such as \(\exp(-1/e)\) is introduced. Analytic regularization with regulator independent of \(e\) gives the same bookkeeping statement when it realizes that common-cutoff limit; it is not asserted to be an extra prescription in the paper.

The result is

\[
\boxed{
\mathcal S_5\!\left(
\operatorname{Lead}_{e\to0}\operatorname{FP}_{\rm common\ cutoff} I_B(e)
\right)=0.
}
\tag{1}
\]

Here `Lead` includes the complete order-\(e^0\) polynomial in \(\log e\). The statement also holds for every divergent cutoff coefficient before it is canceled against the other source term. It therefore permits omission of this BDS term in a maximal-symbol computation of the leading transverse residue, within this common-cutoff class. Finite Ward–kink counterterms outside the displayed integral are a different issue.

## Inputs already established

The argument uses four properties of the actual finite-order data.

* The four-point remainder and its lower coproducts form a finite pure weight-lowering MPL system with algebraic logarithmic letters. Their local differential system is strictly triangular in weight. There is no kinematic rational prefactor multiplying the scalar remainder.
* The ordinary fixed-\(\tau\) collinear limit is \(R_4^{(2)}\to R_3^{(2)}\). The exact [left-region calculation](qbar-left-remainder.md) additionally proves that the leading length-four symbol of \(\Delta R\) is zero for \(\tau=eT\), and in every fixed deeper scaling around \(\tau=e(u+v)/v\).
* The exact tree kernel has one approaching left pole, the simple physical channel \(v\tau-e(u+v)=0\). The auxiliary prefactor pole cancels from the tree sum.
* The rational norms and root discriminants of all active remainder letters are explicitly known. These are the 26 divisors retained in `qbar-left-remainder-balance.json`.

Positive-weight constants multiplying shorter functions are ignored only when taking the maximal symbol. Integration against one rational logarithmic kernel adds at most one iterated-integral slot, so such terms cannot become a length-five contribution. This is the same symbol filtration used in the earlier regional calculation, not a claim of full function-level vanishing.

## Negative transverse sector

Take \(e=-h\), \(h>0\), and retain \(\tau>0\). The channel pole is then at negative \(\tau\). The exact tree denominator factors, apart from harmless signs, as

\[
(h^2+v)\,w\,[u+h(u+v)]\,[v\tau+h(u+v)]\,(1+u\tau)\,Q(h,\tau),
\]

where the final factor is

\[
Q(h,\tau)=[1+h(v+1)+h^2v]\tau
+u+h(2u+v+1)+2h^2(u+v)+h^3(u+v).
\]

Equivalently, the denominator is the product of the six displayed positive factors. Thus no tree pole lies on the positive integration ray for sufficiently small \(h\), uniformly on \(K\).

The numerator is quadratic in \(\tau\). Its \(\tau^2\) coefficient is exactly

\[
huv(h+1)(hv+uv+u+v^2),
\]

and the other coefficients are bounded as \(h\to0\) on \(K\). It follows directly that

\[
|H_T(-h,\tau)|\leq C_K
\left\{\frac1{(\tau+h)(1+\tau)}+\frac h{1+\tau}\right\}.
\tag{2}
\]

For \(\tau\leq1\), this is a logarithmic left-endpoint kernel regularized at scale \(h\). For \(\tau\geq1\), it is bounded by \(C_K(\tau^{-2}+h\tau^{-1})\). The explicit factor \(h\) in the second right-endpoint term is essential.

## Left divisor clearance

In the chart \(\tau=hT\), the only \(T\)-dependent factors of the 26 leading rational norms and root discriminants are, up to parameter-only factors and constant signs,

\[
T,\quad T+1,\quad T+1+u,\quad 1+(1-u)T,\quad vT+u+v.
\tag{3}
\]

There is no zero for \(T>0\). At the corner \((h,T)=(0,0)\), factoring the common monomials leaves units whose values are products of nonzero simplex factors. The complementary overlap chart

\[
\rho=h/\tau,\qquad h=\rho\tau
\]

has the same property at \((\rho,\tau)=(0,0)\). These statements are checked exactly by [qbar-negative-transverse.py](qbar-negative-transverse.py), with results in [qbar-negative-transverse.json](qbar-negative-transverse.json).

Consequently a finite algebraic cover makes every active letter a monomial times a nonzero analytic unit throughout a neighborhood of the compactified positive left ray. In this particular left sector the recorded root limits are already analytic units times integer powers, so no additional real branch collision occurs. The vanishing regional tensor computed initially at positive \(e,T\) continues to this germ: branch changes add positive-weight periods and do not alter its maximal length-four symbol.

## Uniform logarithmic estimate

A finite triangular weight-lowering logarithmic connection has a controlled local form after its letters become normal crossings. In local coordinates \(z_1,z_2\), write each letter as

\[
\ell=z_1^{m_1}z_2^{m_2}a(z_1,z_2),\qquad a(0,0)\ne0.
\]

Its connection is the sum of nilpotent logarithmic residues and an analytic triangular part. Flatness makes the corner residues commute. Solving the analytic gauge recursively gives convergent power series with nonnegative powers, multiplied by polynomials in \(\log z_1,\log z_2\) of degree at most the weight. A finite ramified cover permits positive rational rather than integer powers in the original coordinates. There are no negative powers introduced by a pure scalar MPL solution. This proves the local polyhomogeneous statement needed here directly from the supplied finite coproduct system.

Apply this statement in the symbol filtration, so lower-length positive-period terms are set aside. On the front face \(h=0\), \(T\) finite, the complete leading symbol of \(\Delta R\) is zero. Hence the top-length expansion has positive \(h\) order, uniformly on compact \(T\) intervals, including \(T=0\) after extracting its logarithms.

In the overlap coordinates \((\rho,\tau)\), the leading top-length coefficient vanishes on both faces: \(\rho=0\) is the ordinary collinear limit, and \(\tau=0\) is the left regional limit. Every surviving monomial therefore has positive order in both variables. Since \(h=\rho\tau\), its magnitude is bounded by a positive power of \(h\) times a fixed power of logarithms. Compactness of the resolved left ray gives some \(\alpha>0\) such that its length-four representative obeys

\[
|\Delta R_{[4]}(-h,\tau)|
\leq C_K h^\alpha[1+|\log h|+|\log\tau|]^M,
\quad 0<\tau\leq\tau_0,
\tag{4}
\]

for a fixed finite \(M\). The subscript denotes a representative of the maximal-length quotient, not a bound on the full numerical remainder. Such a representative is obtained locally by subtracting the positive-weight-period times shorter-MPL boundary data and propagating that data through the same triangular system. That lower-length ideal is preserved by the differential recursion and by one additional logarithmic integration. Thus the subtraction cannot change a length-five symbol, even if it changes function values. A finite algebraic sector partition suffices for the estimates; no arbitrary smooth cutoff function is inserted into the integrand.

This is not inferred from pointwise convergence: (3), the corner-unit checks, and vanishing on both resolved boundary faces supply the uniformity.

Combining (2) and (4), the left integral is \(O(h^\alpha|\log h|^{M+1})\) in length five. The logarithms at \(T=0\) are integrable against the regular left measure; the overlap contributes only the extra logarithm from \(d\tau/\tau\). Thus the full left region has no leading length-five contribution in this sector.

## Right and interior pushforward

On any compact interior interval, the ordinary collinear expansion has zero leading maximal symbol. Any algebraic letter collision within that interval can be resolved by finitely many further local blowups. The scalar MPL still has only logarithmic growth there, while the tree measure is regular. A shrinking collision neighborhood therefore carries a positive measure power and cannot supply a leading contribution.

At the right endpoint, put \(s_\tau=1/\tau\). The two terms in (2) become a regular measure bounded by \(C_Kds_\tau\), and a logarithmic measure with an explicit factor \(h\), bounded by \(C_Kh\,ds_\tau/s_\tau\). Pure MPLs have only power-log expansions with nonnegative powers on a resolution of their algebraic divisors. A new face with \(s_\tau\to0\) contributes a positive measure order in the first term; the second retains the explicit positive \(h\) order. Faces with \(h=0\) and \(s_\tau\ne0\) instead use the ordinary collinear zero.

This pushforward claim can be checked locally by integrating monomials. On a resolved chart, impose \(h=x^a y^b\) and integrate a term \(x^p y^q\log^m x\log^n y\) with the logarithmic fiber measure. If both \(h\)-boundary faces have positive total order, the endpoint contribution has a positive power of \(h\), possibly times additional logarithms. Zero fiber exponents produce logarithms or regulator poles, not negative powers of \(h\). The just-described kernel orders and collinear zero provide those positive total orders on every interior/right face. This also covers nested root collisions without assuming an elementary soft factorization theorem.

The conclusion applies coefficientwise to the endpoint-cutoff polynomial and its finite part. In particular, the separately divergent right-endpoint terms have coefficients \(O(h^\beta\log^N h)\), \(\beta>0\), at maximal length. Their finite parts have the same positive transverse order. This proves (1) in the negative sector.

## Return to the common physical prescription

The positive-sector left front has additional collision points at \(T=1\), \(1+u\), and \(1/(1-u)\), besides the physical pole \(c=(u+v)/v\). These are separated from \(c\) on compact subsets of the simplex:

\[
c-1=\frac uv>0,\quad c-(1+u)=\frac{u(1-v)}v>0,\quad
c-\frac1{1-u}=\frac{uw}{v(1-u)}>0.
\]

At the non-tree-pole collisions, the tree measure is regular in the regional variable. Any further shrinking branch-point resolution then supplies a positive measure power, while the pure MPL has only logarithmic growth. These strata are therefore power suppressed, even if their individual limiting MPL functions are nonzero.

At the tree pole, use the exact chart \(e=h\), \(\tau=h(c+Y)\). The script checks that every active norm and root divisor is a monomial in \(h,Y\) times a nonzero unit at \((0,0)\). There is no second approaching divisor hidden at the pole. The leading regional top symbol vanishes on \(h=0\), so the local normal-crossing expansion again has a positive \(h\) power, with only logarithms in \(Y\). The logarithmic tree measure \(dY/Y\) can add logarithms or cutoff poles but cannot remove that positive transverse power. This directly controls a common indentation finite part in the physical sector.

The choice of local side also does not introduce a length-five ambiguity. The pole is simple, and at fixed small nonzero \(e\) its algebraic cover is locally unramified. The [contour calculation](qbar-contour-prescription.md) gives an explicit \(2\pi i\) times an iterated expression of length at most four for a local side change. Its length-five symbol is zero. Thus the physical-sector conclusion follows from the resolved strata and the local pole calculation; it does not require assuming a global path-independent value for the separately divergent BDS integral.

The auxiliary finite part also does not impose a new observable definition. When source and subtraction use the same cutoff and their combined endpoint limit exists, that limit equals the sum of their cutoff constant terms. Every divergent cutoff coefficient of the BDS term has positive transverse order in the maximal-symbol quotient. Transporting the common cutoff through an algebraic coordinate change can add products of these coefficients with powers of logarithms of algebraic transport factors; those retain positive transverse order. Hence the BDS term cannot leave a leading maximal symbol through the cutoff transport term that is important for the other source pieces.

This is the bridge from the auxiliary negative-sector calculation to the paper's combined-source prescription. It does not assert that an arbitrary independently chosen finite subtraction would be equivalent. It also does not remove the separate finite Ward–kink matching freedom discussed in the periodic paper.

## Scope and reproduction

The global argument uses the known pure, finite-weight MPL differential system of the two-loop remainder and the exact common tree kernel. It does not establish an all-loop version of either input. Function-level zeta terms are not determined, and the finite NMHV source still requires integration. The result is a provisional proof of maximal-symbol negligibility of this particular nonlinear BDS contribution within the stated common-cutoff realization, rather than an unconditional proof of the proposed periodic Ward identity.

```sh
uv run research/antipodal-amplitude-duality/work/qbar-negative-transverse.py
```

This checks the new negative-sector divisor and kernel inputs. The regional tensors and exact positive-sector geometry are reused from the existing calculations rather than re-evaluated.

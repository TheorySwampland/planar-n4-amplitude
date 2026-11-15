# Contour prescription and maximal symbol

A choice of side around the approaching simple physical pole is not, by itself, an obstruction to the length-five symbol calculation. Local indentation changes introduce a positive-weight \(2\pi i\) factor and therefore disappear from that maximal symbol. Transporting an endpoint cutoff is different: it can change the maximal symbol and must be treated in a common coordinate. The remaining global issue is the controlled endpoint pushforward, rather than a missing sign choice for an isolated pole.

## What the source fixes

[The periodic equation, arXiv:2610.30633v1, section 2.3, equation (2.12), and appendix A](https://arxiv.org/html/2610.30633v1) place the transverse residue after the combined longitudinal integral. Source and subtraction share their coordinate, cutoff, scalar continuation, and collinear parametrization. The real transverse side depends on \(c_i'\); no separate literal \(+i0\) rule is printed for this unit's moving \(u_2=0\) pole.

The paper does not define an isolated BDS-piece Hadamard finite part or prescribe a Mellin regulator for the insertion. Mellin continuation in section 5.2 and appendix D concerns the kernel transforms. Appendix B, equations (B.29)–(B.37), instead integrates collinear coefficients with a common cutoff and retains the finite correction from changing coordinates. Finite Ward–kink matching remains open in section 5.2.

Consequently, a separately chosen finite-part or Mellin scheme can be a sufficient mathematical realization, but identifying it with the physical combined-source prescription requires an additional comparison. A contour-side ambiguity cannot justify discarding arbitrary finite endpoint terms.

## Local indentation lemma

The following is a derivation for the present maximal-symbol question. Fix nonzero transverse regulator \(e\) and external variables in a compact subset of the open simplex. Let

\[
\eta=\tau-\tau_*(e),\qquad \tau_*(e)=e(u+v)/v.
\]

Near the approaching physical pole, assume the selected algebraic branches are unramified and the pure weight-four remainder difference has its ordinary logarithmic expansion

\[
\Delta R(e,\tau)=\sum_{k=0}^{4}f_k(e;u,v)\log^k\eta
+O(\eta\log^m\eta),
\]

where \(f_k\) has maximal iterated-integral length at most \(4-k\). This is the local regular-singular form of a finite-weight MPL at an unramified logarithmic divisor. The exact tree kernel has

\[
H_T(e,\tau)=\frac{h_{-1}(e;u,v)}\eta+O(1).
\]

Two local indentations with the same endpoints and local cutoff differ by a closed winding around \(\eta=0\). For one positive winding at radius \(\rho\), the singular contribution is

\[
h_{-1}\sum_{k=0}^{4}\frac{f_k}{k+1}
\left[(\log\rho+2\pi i)^{k+1}-\log^{k+1}\rho\right].
\tag{1}
\]

Terms from the regular part of the kernel vanish with \(\rho\), up to logarithms. Every term in (1) contains \((2\pi i)^j\) for some \(j\geq1\). Its remaining iterated-integral length is bounded by

\[
(4-k)+(k+1-j)=5-j\leq4.
\]

Consequently its maximal length-five symbol is zero. Half-winding differences, and finite combinations of windings, have the same property. Kinematic dependence of \(\rho\) only replaces \(\log\rho\) by a sum of logarithmic letters and does not alter the length bound. The rational coefficient \(h_{-1}\) also does not restore a missing tensor slot.

If continuing around the pole also changes the sheet on the subsequent contour segment, the local MPL monodromy changes \(\Delta R\) by \(2\pi i\) times an expression of length at most three. A subsequent logarithmic integration adds at most one slot in the same iterated-integral treatment. This continuation term is therefore also below length five; it is not an omitted top-symbol contribution of the small arc.

This statement does not assert equality of complete functions or numerical principal values. A principal-value implementation is equivalent for this local maximal-symbol purpose only if it preserves the same local coordinate and matched radii; changing the radii is a cutoff transport, treated separately below.

## Applicability at the moving channel

The [regional remainder analysis](qbar-left-remainder.md) supplies the relevant local facts. The tree pole is simple, its residue tends to \(-1/(vw)\), and its auxiliary prefactor pole cancels. At \(\tau=\tau_*\), the five square-root branches have nonzero leading coefficients for fixed sufficiently small \(e\): three have nonzero finite limits, and the two vanishing roots are \(e\) times nonzero functions of \(u,v,w\). Thus a sufficiently small local contour around the channel pole does not encircle an algebraic ramification point. The local lemma applies to this indentation.

In particular, the absence of a separately printed \(+i0\) instruction in the periodic paper need not be promoted to an unresolved *maximal-symbol* correction at this simple pole. It remains necessary to use a consistent analytic germ for the full source and subtraction. A deformation that crosses other root divisors, changes endpoints, or changes the periodic matching is outside the local lemma.

A potentially useful evaluation sector is \(e<0\): then \(\tau_*<0\), outside the positive longitudinal contour. The source does not impose \(e>0\) as an independent rule; its residue is defined with consistent continuation. This observation offers a convenient contour for a uniform estimate, but is not by itself a proof that every other divisor stays clear of that contour or that its complete integral has the required limit. Those geometric bounds still have to be supplied.

## Endpoint transport

For comparison, consider a local logarithmic density

\[
\frac{d\tau}{\tau}\sum_{k=0}^{m}c_k(q)\log^k\tau.
\]

Replacing a lower cutoff \(\delta\) by \(a(q)\delta\) changes its cutoff-independent part by

\[
-\sum_{k=0}^{m}\frac{c_k(q)}{k+1}\log^{k+1}a(q),
\tag{2}
\]

after the common cutoff logarithms are handled consistently. There is no mandatory \(i\pi\) in (2). If \(c_k\) has maximal length \(4-k\), this can have length five. It is the mathematical distinction behind the finite endpoint correction retained in the source paper.

For the particular BDS difference, the recorded leading regional length-four symbol is zero, including its full polynomial in \(\log e\). Therefore a finite change of a cutoff *inside one of those already controlled regional germs* cannot regenerate a length-five contribution from its zero leading symbol. This does not yet control an omitted transition region or an exchange of endpoint and transverse limits.

## Consequence for the global estimate

The pole-side issue can be removed from the maximal-symbol obstruction list, provided the local logarithmic and unramified conditions above are maintained. The substantive remaining task is to show that a common finite blowup covers the whole regulated contour, that the remainder difference has a positive transverse order there modulo lower-length terms, and that the resulting logarithmic bounds permit the regulated pushforward. Alternatively, one must compute any nonzero boundary contribution of a stratum not covered by the existing regional zeros.

An unknown finite Ward–kink contact or terminal counterterm is a separate issue: it is not generally a contour monodromy and need not carry \(i\pi\). Nothing in the local argument removes such a term or establishes the proposed all-loop equation.

This note makes no new numerical or tensor check of the existing regional zeros. It supplies the local contour-length argument needed to interpret them.

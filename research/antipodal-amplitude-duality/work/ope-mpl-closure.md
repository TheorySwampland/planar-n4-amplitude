# OPE resummation and MPL closure

The weak-coupling OPE has a finite number of effective particles at each loop order, but not a finite number of elementary excitations or twists. Infinite bound-state and small-fermion descendant sums remain. Known leading-twist and one-effective-particle results therefore supply genuine all-order MPL subsectors, without yet proving the full restricted amplitude or form factor is an MPL.

The concrete closure criterion below separates the required resummation statement from the already available counting information. A simple normally convergent counterexample shows why coefficientwise MPL results cannot replace that statement.

## Effective-particle bound

For the MHV hexagon, the POPE power counting of [Basso et al., arXiv:1508.02987v2, equations (58)–(60)](https://arxiv.org/html/1508.02987v2) gives the leading coupling power

\[
g^{M^2+K^2},
\]

where \(M\) counts effective excitations and excludes small fermions, while \(K\) is the helicity-violation count defined in that reference. Consequently, a contribution to \(g^{2L}\) must satisfy

\[
M^2+K^2\leq2L,
\qquad M\leq\lfloor\sqrt{2L}\rfloor.
\tag{1}
\]

The formula counts a gluon bound state as one effective excitation regardless of its constituent charge. Adding a small-fermion–antifermion pair does not change \(M\) or \(K\). Thus (1) does not bound either the bound-state charge or the descendant level. This is the distinction needed in applying fixed-loop power counting.

There is an explicit MHV example at the first nontrivial loop. [Lam and von Hippel, arXiv:1608.08116v2, equations (8)–(10)](https://arxiv.org/html/1608.08116v2) have measures of order \(g^2\) for every descendant level \(n\geq0\), with twist \(|a|+2n\) in the gluonic chain. Their one-loop answer sums over all \(a\ne0\) and all \(n\geq0\). The summation over descendants can be converted to a hypergeometric integral, and the complete one-loop calculation gives polylogarithms. It is therefore incorrect to truncate the *elementary* excitation number at fixed loop order.

For the all-positive gluon subsector, the leading measure and transition scale as \(\mu_a=O(g^2)\) and \(P_{a|b}=O(g^{-2})\). For \(N\) effective gluon bound states, the product of measures and ordered pair transitions starts at \(g^{2N^2}\), giving the stronger subsector bound \(N\leq\lfloor\sqrt L\rfloor\). Arbitrarily large individual charges \(a_i\) remain. This follows directly from the summand and leading factors in [Drummond and Papathanasiou, arXiv:1507.08982v1, equations (13), (73), and (74)](https://arxiv.org/html/1507.08982v1). The stronger bound must not be applied to all MHV states.

## Proven subsector and missing summation

[Papathanasiou, arXiv:1310.5735v2, section 3](https://arxiv.org/html/1310.5735v2) proves HPL closure for the leading-twist Fourier integrals at every weak-coupling order. Residues reduce to harmonic sums and then to nested \(Z\)-sums. This is a theorem about the leading \(e^{-\tau}\) coefficient, not all twists.

The single-positive-helicity-bound-state sum can also be resummed at arbitrary perturbative order into two-variable MPLs using the binomial nested-sum algorithm in section 2.3 of [arXiv:1507.08982v1](https://arxiv.org/html/1507.08982v1). The same paper's appendix B explicitly leaves the complete two-bound-state resummation open. Its rapidity couplings include gamma functions with arguments involving both particles. Thus the one-dimensional residue proof does not automatically iterate through the multiparticle sum.

For the three-point form factor, the shared propagation spectrum is supplemented by the operator-dependent terminal transition; see the [existing OPE note](obstruction-route.md). The amplitude counting formula (1) is not by itself a proof of the corresponding form-factor bound or residue closure, because that terminal factor changes the summand. An OPE proof for both observables must include it.

## Sufficient fixed-loop closure criterion

The following is a sufficient mathematical criterion, derived here rather than asserted as an established physical property. At each fixed loop order \(L\), require:

1. After extracting the coefficient of \(g^{2L}\) and evaluating the small-fermion contours, the physical OPE is a finite sum of effective-particle sectors. All unbounded charges, descendant indices, and rapidity residue indices remain explicit summation variables.
2. The complete contribution, or each sector separately, can be reduced by a finite sequence of valid identities to a finite linear combination of nested sums

    \[
    \sum_{n_1>\cdots>n_r>0}
    \frac{z_1^{n_1}\cdots z_r^{n_r}}
    {n_1^{m_1}\cdots n_r^{m_r}},\qquad m_i\geq1,
    \tag{2}
    \]

    with rational or algebraic kinematic arguments \(z_i\), MPL constants, and ordinary logarithms. Rational prefactors may be retained. The reduction must cover the coupled residue denominators and any binomial or gamma-ratio factors, rather than merely identifying their presence.
3. The residue and summation manipulations define the actual perturbative observable on a nonempty open OPE patch: contour residues at infinity or pinched boundaries are accounted for, and exchanges of expansions, integrals, and sums are justified there. Normal convergence on compact subsets is one sufficient analytic condition once the exact nested-sum reduction exists.
4. The resulting terms, including the fixed normalization conversion, have the required total transcendental weight \(2L\). A statement only of membership in a mixed-weight MPL algebra is weaker than the proposition.

The sum (2) is the series definition of a multiple polylogarithm. Thus these conditions give an MPL expression for the physical coefficient on the open patch. The formal BDS/BDS-like conversion at a fixed loop order uses finitely many products and sums, so it preserves MPL membership if its specified coefficients do. Analytic continuation of the identified Euclidean germ then gives the representation on the connected positive domain, using the established [regularity argument](euclidean-regularity.md) to exclude an interior singular obstruction. It does not prove the antipodal identity.

No full fixed-loop proof of item 2 for arbitrary effective-particle number, nor the form-factor terminal transition, was obtained here. The known one-particle results show how the criterion can be met in a nontrivial subsector. They do not supply the missing multiparticle step.

## Why coefficientwise MPLs and convergence are insufficient

Consider the purely mathematical generating series

\[
B(T)=\sum_{n=0}^{\infty}\frac{\binom{2n}{n}^2}{16^n}T^n.
\tag{3}
\]

Every coefficient is rational and the series converges normally on compact subsets of \(|T|<1\). Yet expanding \((1-Tx)^{-1/2}\) and integrating its terms gives

\[
B(T)=\frac1\pi\int_0^1
\frac{dx}{\sqrt{x(1-x)(1-Tx)}}
=\frac2\pi K(T),
\tag{4}
\]

where \(K(T)\) uses the parameter convention for the complete elliptic integral. The first equality follows from

\[
\frac1\pi\int_0^1x^{n-1/2}(1-x)^{-1/2}\,dx
=\frac{\binom{2n}{n}}{4^n}.
\]

For generic \(T\), the cubic under the square root defines a non-isotrivial genus-one curve. Thus (3) is an elliptic period, despite its rational coefficients and strong convergence. Multiplying each coefficient by a fixed weight-\(2L\) HPL of a second variable gives a normally convergent two-variable series in which every twist coefficient is an MPL of the same fixed weight, while the resummed function retains elliptic dependence on \(T\).

This is not a proposed physical contribution or counterexample to the amplitude duality. It shows precisely why a general gamma-ratio residue sum cannot be declared an MPL without a closure argument. Ordinary binomial nested-sum reductions succeed in the cited single-particle problem; a balanced squared-binomial series already lies outside that conclusion. Testing convergence alone cannot distinguish the two.

## Research target

The next all-loop OPE step is to prove a summation closure theorem for the coupled effective-particle residue families, including the terminal transition in the form factor. A useful finite test is the first mixed two-effective-particle MHV sector, for which \(M=2,K=0\) allows contributions at two loops, summed over all charges and descendants. The known final two-loop MPL answer does not determine whether individual sectors close: cancellations may require summing several particle species. The appropriate closure object is therefore the physical combined sector unless a stronger termwise theorem is established.

The present result is a precise sufficient criterion and a concrete obstruction to an overly short OPE-to-MPL inference. It does not establish the criterion for all physical sectors.

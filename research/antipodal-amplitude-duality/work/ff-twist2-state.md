# Twist-two state at next-to-leading logarithm

The three Born channels are complete for the first-power NLL calculation **conditional on the finite-coupling delta-support ansatz for the fermion terminal**. Born-level vanishing of the two effective singlets does not by itself establish that assertion. The distinction matters because their first possible correction would start at \(g^4\), exactly where an additional NLL source could enter.

## Source

* Sever, Tumanov and Wilhelm, [arXiv:2009.11297v2](https://arxiv.org/abs/2009.11297v2), section III, local [source](source/arxiv-2009.11297v2/main.tex). The paragraph beginning at source line 407 evaluates the effective-singlet terminal at Born level.
* Sever, Tumanov and Wilhelm, [arXiv:2105.13367v2](https://arxiv.org/abs/2105.13367v2), section 1, local [source](source/arxiv-2105.13367v2/paperII.tex), source lines 406–407. This distinguishes the three two-particle singlets from the two effective one-particle singlets.
* Sever, Tumanov and Wilhelm, [arXiv:2112.10569v2](https://arxiv.org/abs/2112.10569v2), section 3.1, equations (7)–(8), local [source](source/arxiv-2112.10569v2/paperIII.tex), source lines 449–478. The step from the square-limit singularity to a terminal supported solely on that limit is explicitly an assumption, supported by Born data and a factorized ansatz.
* Basso, Sever and Vieira, [arXiv:1402.3307v1](https://arxiv.org/abs/1402.3307v1), section 7 and appendix C, local [source](source/arxiv-1402.3307v1/2pt.tex). The effective-state residue, sheet geometry, and small-fermion analytic properties are given at source lines 714–825 and 1733–1778, 1944–1949.

## Classification

At bare twist two, neutrality under \(SU(4)_R\times U(1)_\phi\) permits

| State | Finite-coupling description | Born FF contribution |
| --- | --- | --- |
| \(\phi\bar\phi\) | Two scalar particles | Nonzero |
| \(F\bar F\) | Two fundamental gluons | Nonzero |
| \(\psi_L\bar\psi_L\) | Two large fermions | Nonzero |
| \(\mathcal F_{12}=F_{+-}+F_{z\bar z}\) | One large fermion and one small antifermion | Zero |
| \(\mathcal F_{\dot1\dot2}=F_{+-}-F_{z\bar z}\) | One large antifermion and one small fermion | Zero |

The last two rows are regions of the same two-fermion spectral integral, not new fundamental particles. Both constituents still have bare energy one; small momentum is not zero twist. A conjugate gluon bound-state pair with bound-state charge \(a\) has bare twist \(2|a|\), so only \(|a|=1\) occurs here. Three or more fundamental particles have bare twist at least three. The small-small pair is a possible contour region of the two-fermion integral, discussed below, but it supplies no additional finite-momentum effective singlet.

The Born vanishing of \(\mathcal F_{12}\) and \(\mathcal F_{\dot1\dot2}\) is a direct perturbative result. The cubic-vertex diagram cancels after summing the species in its periodic loop, and the two periodic commutator contractions cancel. This argument, as given in 2009.11297, is restricted to Born order. The states are neutral, so the singlet selection rule alone cannot remove their loop corrections.

## Sheet support

Write \(\mathcal C=\mathcal C_L\cup\mathcal C_S\) for the physical fermion contour on the two-sheeted Zhukowsky surface. A checked argument \(\check u\) denotes the small sheet. At weak coupling,

\[
p_\psi(u)=2u+O(g^2),\qquad p_\psi(\check u)=O(g^2).
\]

Equality of the projected complex coordinates \(u=v\) does not mean equality of the physical one-particle states when the points lie on different sheets. The square-limit delta kernel must therefore be understood as a delta on the full spectral contour, or equivalently as the identity kernel in physical momentum with its appropriate measure:

\[
F_{\psi_A\bar\psi^B}(q,q')
=\frac{2\pi\delta_A^{B}}{\mu_\psi(q)}\,\delta_{\mathcal C}(q-q').
\tag{1}
\]

Here \(q\) includes its sheet. The two sheet regions can be separated away from their shared endpoints before taking the weak-coupling limit. Equation (1) has no \(LS\) or \(SL\) support. Treating its delta as \(\delta(u-v)\) on the projected plane, independently of sheets, would spuriously identify a finite-momentum fermion with a small-momentum one.

This gives a concrete reason why the effective states disappear under the delta-support ansatz. In the amplitude OPE, where the second endpoint is another pentagon, the mixed-sheet small-fermion integral localizes at

\[
v=u-2i,
\]

and produces the \(\mathcal F_{12}\) or \(\mathcal F_{\dot1\dot2}\) residue. The FF terminal (1) does not support this off-diagonal pair. Consequently neither effective state has a \(g^4\) FF source under this ansatz, or a source at any higher coupling order. This conclusion uses the terminal ansatz in addition to the independently established flux-tube spectrum and contour.

## Small-sheet contact

The diagonal small-small region should not be discarded by an unqualified claim that every small contour vanishes. The small sheet contains the zero-momentum point at \(u=\infty\), and the physical contour has a prescribed bypass there. This is the origin of the familiar fermion zero-mode contact.

The BES source formula in 1402.3307 gives

\[
\kappa^S_j(u)=\frac{(-1)^{j/2}\delta^{(+)}_j}{2j}
\left(\frac g{x(u)}\right)^j,
\qquad
\widetilde\kappa^S_j(u)=-\frac{(-1)^{(j-1)/2}\delta^{(-)}_j}{2j}
\left(\frac g{x(u)}\right)^j.
\]

In particular, \(\kappa^S_1=0\), \(\kappa^S_2=O(g^2/u^2)\), and \(\widetilde\kappa^S_1=-g/(2u)+O(u^{-3})\). With \(M=(1+K)^{-1}\), \(K_{ij}=O(g^{i+j})\), one obtains

\[
E_\psi(\check u)=1+O(g^6/u^2),
\qquad
p_\psi(\check u)=\frac{2g^2(1-2\zeta_2g^2)}u+O(u^{-3},g^6/u).
\tag{2}
\]

More generally \(E_\psi(\check u)-1=O(u^{-2})\), whereas
\(p_\psi(\check u)=\Gamma_{\rm cusp}(g)/(2u)+O(u^{-3})\).
The diagonal product of measure and creation pentagon approaches a constant with corrections \(O(u^{-2})\). Thus its only possible \(u^{-1}\) residue at infinity comes from the momentum exponential, and is proportional to \(\Gamma_{\rm cusp}(g)\sigma\). Multiplication by any anomalous-energy insertion removes that residue. The remaining small-sheet measure and inverse pentagon are regular away from the central cut, as established in appendix C of 1402.3307; the finite-momentum attachment pole has already been removed by (1).

Accordingly the small-small region contributes at most the zero-momentum prescription contact and has no polynomial \(\tau\)-dependence. Keeping the physical prescription used by [the Born transform](born-lla-transform.md), whose one-loop contact relative to the symmetric finite part is \(4g^2\sigma\), continues that contact as

\[
\Delta\mathcal W_{3,\psi}
=e^{-2\tau}\Gamma_{\rm cusp}(g)\sigma,
\qquad
\Gamma_{\rm cusp}(g)=4g^2-8\zeta_2g^4+O(g^6).
\tag{3}
\]

Equation (3) fixes the sign by the already chosen Born prescription; reversing that prescription reverses the contact. At NLL it matters only for the ordinary constant term at two loops. Its \(-8\zeta_2\sigma\) coefficient has iterated length one, so it drops from the maximal-length-three projection. For \(\log^k v\) with \(k\ge1\), no small-sheet contact enters the NLL coefficient.

## NLL implication

The available input supports two separate statements.

* **Within the published finite-coupling FF transition proposal:** the scalar, localized large-fermion, and localized gluon channels exhaust the propagating twist-two NLL source. Include the inherited fermion prescription if retaining the complete function; it does not affect the maximal iterated-length NLL target.
* **Without that proposal:** direct Born data and the selection rule leave the order-\(g^2\) terminal correction of each effective singlet undetermined. Such a correction multiplies the order-\(g^2\) effective creation/propagation density, yielding a potential order-\(g^4\) source. It must be retained as an unknown in an unconditional physical NLL argument. The same limitation also permits regular off-diagonal corrections to the large-fermion terminal; the square-limit axiom fixes the delta singularity, not the whole transition.

Fitting the scalar CDD correction to the complete two-loop form factor while imposing (1) fixes the scalar correction within that framework. It does not independently rule out an alternative redistribution of the two-loop answer into additional effective-state terminal corrections. A proof of the all-NLL antipodal identity based on this input should therefore state the finite-coupling fermion delta-support assumption alongside the scalar CDD input, rather than treating three-channel completeness as a consequence of the Born calculation alone.

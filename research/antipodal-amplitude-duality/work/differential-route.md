# Differential route

Status: exploration on 2026-11-15. The all-loop proposition is not established by this route. The useful result is an exact symbol-level reduction to a source–discontinuity identity, conditional on the existence and regularity hypotheses stated below. No independent review has been requested or performed.

## Source

The [periodic equation paper, arXiv:2610.30633v1](https://arxiv.org/html/2610.30633v1), equations (2.6), (2.10), and section 5, explicitly proposes rather than proves its all-loop equation. For three-point MHV form factors, its two chiral derivative directions suffice. Its source is a collinear integral of the four-point NMHV form factor. The paper reconstructs the two-loop three-point remainder and identifies an unresolved finite Ward–kink matching, including terminal and endpoint terms. These are source claims, not results of the present exploration.

The amplitude [equation of Caron-Huot and He, arXiv:1112.1060v2](https://arxiv.org/abs/1112.1060v2), similarly relates an amplitude derivative to a higher-multiplicity, higher-helicity source. In particular, the six-point MHV amplitude uses seven-point NMHV data. Equality in form of the two differential equations does not identify their sources.

The alphabet map is given in equations (15)–(21) of the [supplied original paper](../input/arxiv-2112.06243v2/source/letter.tex). The standard amplitude normalization is also displayed in equation (2.26) of [Dixon–Liu, arXiv:2308.08199v1](https://arxiv.org/html/2308.08199v1#S2): the logarithm of the BDS-like ratio is a remainder plus the cusp anomalous dimension times its one-loop BDS-like function. Cosmic constants can be removed for the maximal symbol as specified in the problem.

## Algebraic reduction

Let \(V=\mathbb Q(U)^*/\mathbb Q^*\otimes_{\mathbb Z}\mathbb Q\), and write \([x]\) for the class of a rational letter. All tensor identities below are in the usual integrable-symbol space inside \(V^{\otimes n}\), with multiplicative letter relations imposed. In particular \([xy]=[x]+[y]\). Let \(r\) denote word reversal without the antipode sign.

At a fixed loop order set

\[
A_L=\mathcal S_{2L}(\phi^*\widetilde A_6^{(L)}),
\qquad F_L=\mathcal S_{2L}(\widetilde F_3^{(L)}).
\]

For this reduction, assume these symbols exist and that the restricted amplitude has only the usual physical first entries. This is a conditional hypothesis, not a proof of the proposition's MPL and finite-restriction conclusions. If an ambient symbol is used to obtain the following tails, its pullback must additionally be regular. Alternatively, define the tails directly from the already restricted symbol:

\[
A_L=[\phi^*\hat u]\otimes D_u^{(L)}+
[\phi^*\hat v]\otimes D_v^{(L)}+
[\phi^*\hat w]\otimes D_w^{(L)}.
\]

The \(D_i^{(L)}\) are weight-\(2L-1\) symbols on \(U\), not yet chosen function representatives. They encode first-entry discontinuity data. Calling them physical channel cuts requires a separate analytic continuation and discontinuity prescription; no interchange of singular pullback and discontinuity is assumed here.

With \(d=(1-u)/u\), \(e=(1-v)/v\), and \(f=(1-w)/w\), the map gives directly

\[
\phi^*\hat u=\frac1{ef},\qquad
\phi^*\hat v=\frac1{fd},\qquad
\phi^*\hat w=\frac1{de}.
\]

Consequently the antipodal identity is equivalent to the following three final-entry identities, together with absence of other final entries:

\[
\boxed{
F_L^d=-r(D_v^{(L)}+D_w^{(L)}),\quad
F_L^e=-r(D_w^{(L)}+D_u^{(L)}),\quad
F_L^f=-r(D_u^{(L)}+D_v^{(L)}).
}
\tag{1}
\]

Here \(F_L=F_L^d\otimes[d]+F_L^e\otimes[e]+F_L^f\otimes[f]\). Proof: substitute the three multiplicative identities into \(A_L\), reverse each tensor, and collect its last letter. Conversely, append each displayed last letter and sum. This proves the equivalence without a boundary value because the full symbol has been reconstructed. The three letters \(d,e,f\) are multiplicatively independent over \(\mathbb Q\), despite living on a two-dimensional kinematic space: their divisors on the six distinct lines \(u,v,w,1-u,1-v,1-w=0\) force every exponent in a constant product to vanish.

In the original paper's first-entry basis \(\hat a=\hat u/(\hat v\hat w)\), etc., let \(C_a,C_b,C_c\) be the corresponding pulled-back tails. The equivalent formula is

\[
F_L^d=2r(C_a^{(L)}),\qquad
D_u=C_a-C_b-C_c,
\qquad C_a=-\frac{D_v+D_w}{2},
\tag{2}
\]

with cyclic versions. This records the factor of two from \(\phi^*\hat a=d^2\). The tails have odd weight, so \(r=-S_{\rm Hopf}\) on them. Omitting this minus sign when switching from reversal to the Hopf antipode would give an incorrect differential identity.

The usual differential shorthand for (1) is

\[
dF_L\ \widehat{=}\ -\sum_{\rm cyc}
r(D_v^{(L)}+D_w^{(L)})\,d\log d.
\tag{3}
\]

The hat indicates maximal-symbol data; the right side does not select beyond-symbol constants in the coefficient functions. At the function level, equality of full differentials would leave only a constant on connected \(U\), which the maximal symbol removes. Equality merely of the allowed last-entry alphabets is much weaker than (1).

## Logarithmic simplification

Reversal preserves shuffle products:

\[
r(X\shuffle Y)=r(X)\shuffle r(Y).
\]

Indeed, reversal maps each shuffle interleaving bijectively to a shuffle of the reversed inputs. Thus reversal commutes with the formal shuffle logarithm and exponential. For \(\mathbb A=1+\sum_{L\ge1}g^{2L}A_L\) and \(\mathbb F=1+\sum_{L\ge1}g^{2L}F_L\), the all-order coefficient identity is equivalent to

\[
\log_{\shuffle}\mathbb F=r(\log_{\shuffle}\mathbb A).
\tag{4}
\]

This means the recursive target can be formulated for connected logarithmic quantities instead of ratios with all disconnected shuffle products.

In the fixed standard BDS-to-BDS-like conversion, write schematically

\[
\log\widetilde X=R_X+\frac{\Gamma_{\rm cusp}(g)}4 B_X,
\]

where \(B_X\) is the one-loop weight-two conversion function, with any kinematic constants absorbed consistently. For \(L\ge2\), the higher cusp coefficients carry positive transcendental weight and multiply a function of symbol length at most two. Hence they have zero length-\(2L\) symbol. Subject to this standard normalization and the existence hypotheses, (4) reduces to the one-loop seed together with

\[
\mathcal S_{2L}(R_3^{(L)})=
r\,\mathcal S_{2L}(\phi^*R_6^{(L)}),
\qquad L\ge2.
\tag{5}
\]

This reduction is specific to the fixed BDS-like conversion; an arbitrary kinematic renormalization cannot be discarded.

## Source criterion

Use \(R_3,R_4\) for logarithmic BDS remainders and \(\mathcal R_{4,1}\) for the four-point NMHV/MHV form-factor ratio. If the periodic equation is valid, its maximal-symbol source at loop \(L\ge2\) is obtained from

\[
H_{L-1}=\left[e^{R_4-R_3}\mathcal R_{4,1}\right]_{g^{2L-2}},
\qquad
\bar q R_3^{(L)}\ \widehat{=}\ \sum_{i=1}^{3}\mathcal I_i[H_{L-1}].
\tag{6}
\]

The operation \(\mathcal I_i\) means the paper's regulated Grassmann projection, collinear residue and longitudinal integral. The leading coefficient of \(\Gamma_{\rm cusp}/4\) is one in the chosen coupling. Higher cusp coefficients vanish in the maximal symbol for the same positive-weight-constant reason as above. Products in the exponential remain essential.

For example, the two-loop and three-loop top-symbol sources are respectively

\[
H_1=\mathcal R_{4,1}^{(1)},\qquad
H_2=\mathcal R_{4,1}^{(2)}+
(R_4^{(2)}-R_3^{(2)})\mathcal R_{4,1}^{(0)}.
\tag{7}
\]

The \(-2\zeta_2\mathcal R_{4,1}^{(1)}\) term in the full three-loop equation is required beyond the maximal symbol but vanishes in this projection. This does not license integrating separately divergent pieces of (7): common endpoint cancellation must be maintained before extracting a finite answer.

Define \(Q_d^{(L)},Q_e^{(L)},Q_f^{(L)}\) as the last-entry tails reconstructed from the complete two-direction differential (6), if that reconstruction yields an integrable symbol. Equations (1) and (5) show the exact missing source identity:

\[
Q_d^{(L)}=-r(D_v^{(L)}+D_w^{(L)}),
\qquad\text{and cyclically},
\tag{8}
\]

where the \(D_i\) now refer to the restricted amplitude remainder. Under the stated hypotheses, proving (8) for every loop and checking the one-loop seed proves the requested equality. Conversely, the requested equality implies (8) whenever the periodic equation supplies the actual differential.

The two chiral components determine the differential on the three-point kinematic space; their completeness does not prove (8). Comparing the two \(\bar q/\bar Q\) source integrals directly compares derivatives to derivatives, while reversal exchanges a derivative with a discontinuity. A recursive proof would therefore need a relation between the periodic four-point NMHV collinear source and six-point MHV first-entry discontinuities, or an equivalent relation between the relevant cut representations. The common coupling and local insertion geometry do not provide this equality by themselves.

## Remaining gap

* The all-loop finite Euclidean restriction and restricted MPL representation remain unproved by this calculation. No all-loop ambient MPL hypothesis has been substituted for them.
* Even granting the periodic equation, (8) is not established. Equality of possible letters and of local insertion kernels is insufficient to identify integrated coefficients and regulated boundary contributions.
* The periodic equation itself has an unresolved finite integrated normalization. A correction consisting solely of positive-weight constants multiplying lower-weight sources would disappear in the maximal symbol, which makes this part of the target weaker than the full function-level equation. The source does not establish that every possible terminal or endpoint correction is of this harmless type; kinematic corrections could survive.
* A productive next calculation is the three-loop specialization of (7), retaining common endpoint regulation, and a comparison of its resulting weight-five tails with independently obtained amplitude discontinuity tails. The result could test the source-to-cut mechanism at an order sensitive to the nonlinear BDS conversion. A finite-loop match would guide the mechanism but would not prove all-loop duality.

This route supplies a precise coefficient target and removes irrelevant normalization data. It does not currently decide the original proposition.

## Concrete continuation

Independent two-loop four-point NMHV ratio data and the four-point MHV remainder data have now been located, version-locked, and imported. The rational collinear kernels and all 88 alphabet limits have been calculated with the transverse regulator retained. A prefactor-sign convention mismatch was exposed and a common convention satisfying the tree kernel and odd identity was identified. See [qbar-source.md](qbar-source.md) for the exact formula and source manifest.

Both bulk transverse-regulator logarithms have been integrated and cancel at maximal-symbol level. The [full finite bulk integration](qbar-full-integration.md), including exact algebraic descent, now agrees with the independent pre-duality three-loop remainder differential after the full cyclic projection, with unit normalization. The [uniform NMHV endpoint estimate](qbar-nmhv-uniform.md) resolves the full alphabet and the two deeper spurious-pole charts, supplementing the existing BDS estimate under explicit finite-order MPL and common-cutoff assumptions. These results establish the displayed source test at three loops within those assumptions, without proving the periodic Ward equation or the all-loop source-to-cut identity (8).

The [auxiliary-leg gluing calculation](source-cut-gluing.md) identifies a concrete limitation on a direct geometric bridge: the finite generic unfolding of the physical positive collinear source cannot realize the target hexagon even at the symmetric point. The required helicity-changing anomaly projection and a complex, singular, or dual-period transformation cannot be replaced by ordinary gluing and a standard two-component unitarity cut.

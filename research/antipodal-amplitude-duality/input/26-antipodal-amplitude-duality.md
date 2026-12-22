# 26. All-loop antipodal amplitude–form-factor duality at symbol level

[Main comparison table](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/hep-th-open-problems-significance-2026-09-28.md#problem-26) · [Review record](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/records/a-grade-review-2026-09-29.md)

Current significance reviewed 2026-10-08; [full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/records/full-current-significance-review-2026-10-08.md#problem-26).

Stable problem ID: 26. Reviewed 2026-09-29. **Well-posedness: Pass after clarification. Precision: A. Open status: Supported open.**

**Specified proposition.** Work in formal perturbation theory for planar four-dimensional N=4 SYM, with the coupling and infrared/BDS-like subtractions of Dixon–Gürdoğan–McLeod–Wilhelm, arXiv:2112.06243v2, equations (1)–(5). Define the finite BDS-like ratios \(\widetilde A_6=\mathcal A^{\mathrm{MHV}}_6/\mathcal A^{\mathrm{BDS-like}}_6\) and \(\widetilde F_3=\mathcal F^{\mathrm{MHV}}_3/\mathcal F^{\mathrm{BDS-like}}_3\), for the chiral stress-tensor-multiplet form factor, without dividing by the cosmic factors. Use their coefficients of \(g^{2L}\). On the open simplex \(U=\{u,v,w>0:u+v+w=1\}\), set \(\phi(u,v,w)=(vw/[(1-v)(1-w)],uw/[(1-u)(1-w)],uv/[(1-u)(1-v)])\). At every \(L\ge1\), require the Euclidean finite restriction \(\phi^*\widetilde A_6^{(L)}\) to exist and, together with \(\widetilde F_3^{(L)}\), to admit the standard weight-\(2L\) MPL representation and maximal symbol. The conjectured identity is
\[
\mathcal S_{2L}(\widetilde F_3^{(L)})=\operatorname{rev}\,\mathcal S_{2L}(\phi^*\widetilde A_6^{(L)}).
\]
The equality is one of symbols as functions of the two independent variables on \(U\), with the standard multiplicative-letter identities; it is not equality of every word in an arbitrary unreduced alphabet. Restriction is taken before the symbol. Equivalently, where the ambient MPL symbol has a regular pullback, \(\operatorname{rev}\) reverses each tensor word after that pullback.

**Precision A.** Both sides are independently defined perturbative observables with fixed BDS-like subtractions; MPL representability and the finite restriction at the discriminant surface are included in the conclusion. The maximal length-\(2L\) symbol removes positive-weight kinematic constants, so omitting the source's cosmic factors does not change this symbol-level proposition. At even weight, the Hopf antipode is word reversal with positive sign. No all-loop bootstrap solution or full-amplitude MPL assumption is used as the definition of the observables.

**Scope: subproblem.** A version restricted to the specified planar theory, helicity, and kinematics.

**Existing baseline.** As of **2026-10-08**, finite-loop checks and successful use of antipodal boundary data in the eight-loop amplitude are available. The September 2026 cluster analysis identifies the kinematic map and boundary alphabets, rather than proving equality of all integrated coefficients. New tr(φ³) form-factor data and the square-fishnet theorem concern different observables. The all-order identity for the specified tr(φ²) form factor and restricted six-point amplitude remains the gap; no exact resolution was located. [Original relation and final discussion](https://arxiv.org/html/2112.06243v2); [Dixon–Liu, §2](https://scoap3-prod-backend.s3.cern.ch/media/files/80304/10.1007/JHEP09%282023%29098_a.pdf); [He–Liu, §§4.2 and 5](https://arxiv.org/html/2609.04839v1); [Dixon–Li, abstract](https://arxiv.org/abs/2606.22380); [Dixon–Duhr, square-fishnet theorem](https://scoap3-prod-backend.s3.cern.ch/media/harvested_files/10.1103/PhysRevD.111.L101901/PhysRevD.111.L101901.pdf).

**Pure theoretical physics: Tier 2, lower.** Guarantees transfer of maximal-symbol data between independently defined physical observables at every order on the specified surface. This is substantial structure beyond the checked orders, while the restricted kinematics and symbol-level conclusion favor the lower subdivision.

**Mathematics: Tier 2, lower.** Establishes an all-order identity of specified iterated-integral data, including the restricted MPL representability required by the statement. A general antipodal principle or broader identity is not included.

**Cross-field contribution.** Relates distinct physical observables through the antipode and a map of cluster variables.

**Limits.** Excludes beyond-symbol constants, full functional equality, arbitrary helicity or multiplicity, and nonplanar theory.

**Plausible range and confidence.** Physics: Tier 2 lower–upper, medium. Mathematics: Tier 3 upper–Tier 2 lower, medium.

## Well-posedness and open-status check

**Original audit: REPAIRABLE by explicit clarification; recommended grade A.** The old sentence says that the corresponding restrictions have MPL symbols, but writes the symbol of the ambient amplitude before restriction. This can accidentally assert an all-loop MPL theorem away from the two-dimensional surface, or apply a symbol pullback before its regularity is established. The replacement takes the finite Euclidean restriction first and expressly includes its existence and MPL representability in the conjecture. These are conclusions to prove, not reasons to downgrade a fixed statement. The positive simplex fixes a nonsingular germ and avoids boundary limits and unspecified continuation paths; the algebraic symbol identity then provides the intended generic relation.

Both perturbative coefficients must be defined independently from their QFT observables, not by choosing a common all-loop ansatz. The BDS-like finite ratios in the cited definitions do that. Cosmic normalization is unnecessary for the maximal symbol: its nonconstant perturbative coefficients are positive-transcendental-weight constants, and their products with lower-loop functions have vanishing length-2L symbol. This must not be described as permission for an arbitrary kinematic normalization. There is also no basis for claiming that an all-orders cosmic prescription is unavailable: Dixon–Liu 2308.08199 equation (2.27) gives one, with conversions in (2.30). Omitting it here merely removes irrelevant data.

The map sends the simplex to the parity-preserving discriminant surface. Source equations (15)–(21) show the parity-odd letters restricting to one, and the remaining letters mapping multiplicatively. Thus a tensor factor becoming one vanishes and powers expand by the usual logarithmic identities. Word reversal commutes with a well-defined letterwise pullback, and the antipode sign is positive at weight 2L. No symbol identity implies equality of beyond-symbol constants.

**Status: supported-open, checked 2026-09-29.** Fresh searches used the conjecture's exact name with “proof,” “all-loop,” “counterexample,” and 2026; the original paper's final discussion, the 2023 eight-loop treatment, He–Liu's September 2026 cluster paper, and the 2025 square-fishnet theorem were inspected. The last proves a different all-order relation; the cluster paper proves structure of the map. Neither establishes this amplitude/form-factor identity. No complete resolution was located. This is a documented literature search, not certification against unpublished or unindexed work.

**Current assessment.** The current significance assessment is recorded in the [2026-10-08 full review](https://github.com/CAMELLYA8000/theoretical-physics--problem-atlas--chimingchang/blob/8de03b0e1cfa5d3eea3c967a032385b5aec6e49d/research/records/full-current-significance-review-2026-10-08.md#problem-26). The clarification neither promotes the result to full functional duality nor broadens helicity, multiplicity, or the kinematic domain. It exposes the limited MPL existence content already needed by the proposed symbol statement.

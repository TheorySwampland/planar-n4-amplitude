# Terminal charge criterion

There is a concrete charge that could explain why the FF terminal localizes fermion and gluon pairs while leaving the scalar pair unrestricted: the difference of the fundamental and antifundamental flux-tube transfer matrices. Its Born two-particle eigenvalue is proportional to helicity times the relative rapidity. This produces a precise sufficient Ward identity and a finite-coupling spectral test. It is stronger than the published singlet, reflection, and square-limit axioms and has not been independently derived for the wrapped terminal here.

## Primary input

The relevant flux-tube transfer matrices are constructed in [arXiv:2105.13367v2](https://arxiv.org/abs/2105.13367v2), section 2, source labels `T1`, `T1b`, `Tstates`, `DMi`, and `Fulleq` in [paperII.tex](source/arxiv-2105.13367v2/paperII.tex). Their two-particle singlet eigenvalues are

\[
\mathcal T_2(z)\Psi_{a\bar a}(r,s)
=(z-r-i\xi_a)(z-s+i\xi_a)\Psi_{a\bar a}(r,s),
\]

\[
\overline{\mathcal T}_2(z)\Psi_{a\bar a}(r,s)
=(z-r+i\xi_a)(z-s-i\xi_a)\Psi_{a\bar a}(r,s),
\tag{1}
\]

where \(\xi_F=1\), \(\xi_\psi=1/2\), and \(\xi_\phi=0\). The two transfer families commute. They distinguish helicity-conjugate excitations; they are not merely two copies of the energy charge.

The physical FF paper [arXiv:2112.10569v2](https://arxiv.org/abs/2112.10569v2), section 3.1, proposes the fully localized fermion/gluon terminal from its Born value and consistency with multiparticle factorization. Its concluding discussion mentions the trivial higher integrability charges of the protected operator and suggests twisting the crossing equation for operators with nontrivial charges. Neither statement is a derivation of the Ward identity below.

For comparison, [Frassek–Meidinger–Nandan–Wilhelm, arXiv:1506.08192v2](https://arxiv.org/abs/1506.08192v2), section 4.2, proves a transfer-matrix annihilation equation for tree-level on-shell form factors of the chiral stress-tensor multiplet. The versioned source [form_factors_onshell.tex](source/arxiv-1506.08192v2/form_factors_onshell.tex), labels `eq: trans two hom` and `eq: transfer matrix invariance undeformed`, makes the scope explicit. It also explains that full Yangian invariance is broken. Its on-shell monodromy is not identified there with the flux-tube charge difference in (1), and the result does not give an anomaly-free integrated finite-coupling terminal Ward identity.

## Species-selective Ward identity

Subtracting the two polynomials in (1) gives

\[
\boxed{\Delta_a(z;r,s;0)=2i\xi_a(s-r).}
\tag{2}
\]

It is independent of the auxiliary parameter \(z\). Therefore the additional terminal condition

\[
\boxed{\langle\mathcal F|\,[\mathcal T_2(z)-\overline{\mathcal T}_2(z)]=0}
\tag{3}
\]

would imply

\[
\xi_a(r-s)F_{a\bar a}(r,s)=0.
\tag{4}
\]

For \(a=F,\psi\), equation (4) is a distributional support theorem. In local coordinates \(d=r-s\), every distribution satisfying \(dF=0\) has the form \(A(r)\delta(d)\): derivatives of \(\delta\) do not solve it, since \(d\delta^{(n)}=-n\delta^{(n-1)}\). The square-limit axiom then fixes the coefficient to \(A(r)=2\pi/\mu_a(r)\), with the usual flavor tensor. No assumption that the regular part happens to vanish is needed once (3) is known.

For scalars, \(\xi_\phi=0\), so (3) places no restriction on the two-rapidity scalar terminal. This is why the charge difference is a viable candidate whereas a universal momentum-conservation equation is not. A condition \((p(r)-p(s))F_{\phi\bar\phi}=0\) would contradict the directly computed nonlocal scalar Born transition.

The diagonal Born terminals already satisfy (4), so (3) holds on their physical Born eigenbasis as a consequence of the existing calculation. That observation identifies the right charge but does not furnish an independent derivation of its terminal conservation.

## Finite-coupling sufficient theorem

Let \(q\) label a point on the full physical spectral contour, including the large/small fermion sheet. Suppose the exact flux-tube transfer families admit simultaneous eigenvalues, and let

\[
\Delta_a(z;q,q';g)=\lambda_a(z;q,q';g)-\bar\lambda_a(z;q,q';g).
\]

The following are sufficient, testable physical hypotheses:

1. The renormalized terminal obeys the anomaly-free identity (3) for every auxiliary \(z\), with the exact transfer families and their inherited collision terms.
2. For each charged pair, the common zero locus of \(\Delta_a(z;q,q';g)\) over \(z\) is precisely \(q=q'\) on the full spectral contour. Near that diagonal, some linear combination of the differences has a simple transverse zero.
3. The terminal is a distribution on that contour and has the published square-limit coefficient.

Then the exact charged terminal is

\[
F_{a\bar a}(q,q')=\frac{2\pi}{\mu_a(q)}\delta_{\mathcal C}(q-q').
\tag{5}
\]

The proof is local. On every open set away from the common zero locus, one difference is invertible, so its Ward equation forces the distribution to vanish. Near the diagonal, divide by the nonzero factor in its simple zero and apply the distribution theorem following (4). The square limit fixes its remaining coefficient. Hypothesis 2 rules out large-small or small-large support because equality of projected Bethe rapidities does not identify the two spectral points.

The large-large perturbative part needs less than a global finite-coupling spectral theorem. If

\[
\Delta_a(z;r,s;g)=(s-r)\,[2i\xi_a+O(g^2)]
\tag{6}
\]

holds as a formal series in a neighborhood away from the shrinking cut, the bracket is formally invertible. Equation (3) then excludes regular off-diagonal corrections coefficient by coefficient at every loop. Charge conjugation should ensure the diagonal zero; its nonzero Born slope makes the simple-zero property stable as a formal series. The mixed-sheet sector does not follow from this expansion, because its weak-coupling limit is nonuniform. It requires the full-surface spectral separation in hypothesis 2.

Thus one can formulate a targeted next physical calculation: construct the exact charge-conjugate transfer eigenvalues on the fermion surface, and evaluate the terminal insertion of their difference. Checking only the ordinary scalar S-matrix or the zero-momentum supercharge cannot replace those two tasks.

## Direct-coordinate caution

The condition (3) should not be asserted simply by applying the displayed Born state differential operators to the raw coordinate contraction. The terminal coordinate kernel, source label `1pptr`, is

\[
K=\frac{\Theta_4+\Theta_0}{D^3}
-\frac{2(\Theta_3-\Theta_1)}{D^2}+\frac{3\Theta_2}{D},
\quad D=e^{\sigma_1+\sigma_2}+e^{-\sigma_1-\sigma_2}+2e^{\sigma_1-\sigma_2},
\tag{7}
\]

where \(\Theta_j\) is the normalized antisymmetric monomial with \(j\) Graßmann variables at site one and \(4-j\) at site two. The raw left-differential implementation of the source state operators `Tstates` and its charge conjugate yields

\[
(T_2-\bar T_2)K
=\frac{4e^{2\sigma_1}}{D^3}(\Theta_0-\Theta_4),
\tag{8}
\]

rather than zero. The exact rational calculation is recorded in [terminal-physical-charge.py](terminal-physical-charge.py) and [terminal-physical-charge.json](terminal-physical-charge.json). It uses explicit eight-variable Graßmann masks and the piecewise operators `DMi`, not the already localized final transition.

Equation (8) is a failed shortcut, not a contradiction of the spectral Born observation. The paper distinguishes state and wave-function transfer operators, with collision terms generated by integration by parts on \(\sigma_1<\sigma_2\). A proper bra Ward identity must fix the action convention, transpose, and collision/boundary contribution. This calculation does not establish which extra operation cancels (8), and no direct-coordinate proof is claimed. It prevents silently promoting the terminal's discrete reflection symmetry to the stronger annihilation equation (3).

## Relation to boundary integrability and supersymmetry

The standard integrable-boundary criterion is annihilation by conserved charges odd under spatial reflection; see [Piroli–Pozsgay–Vernier, arXiv:1709.04796](https://arxiv.org/abs/1709.04796) and the reflection-equation construction in [arXiv:1812.11094](https://arxiv.org/abs/1812.11094). Such charges can enforce pairing when their spectral functions separate states. The former paper explicitly notes that odd-charge annihilation need not imply pair structure in every model. The spectral-separation hypothesis above is therefore necessary, rather than an automatic consequence of the word “integrable.”

Here the useful involution is charge conjugation of the auxiliary representation. Ordinary spatial parity would naturally pair opposite physical momenta and would act on the scalar sector as well. No identification between that generic boundary criterion and the wrapped terminal is supplied by the cited FF papers. The explicit eigenvalue (2) is the new bridge to a testable, species-selective charge condition.

Small fermions become supersymmetry generators at zero momentum, as reviewed in [arXiv:1402.3307v1](https://arxiv.org/abs/1402.3307v1), sections 6–7. This constrains a spectral endpoint. It does not by itself kill the finite mixed-sheet attachment at \(s=r-2i\), which creates the effective twist-two singlets. Those regions are removed by (5) only after the full-surface Ward and separation hypotheses are established.

The result of this route is therefore a concrete sufficient mechanism and an explicit convention/boundary obstruction to its naive implementation. It narrows the missing physical statement to a charge-conjugate transfer Ward identity and a sheet-sensitive injectivity test; it does not yet prove the delta terminal independently.

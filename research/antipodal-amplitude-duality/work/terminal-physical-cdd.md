# Physical terminal CDD freedom

The stated form-factor bootstrap axioms do not determine even the period-free scalar terminal. There is an explicit family of deformations which can start arbitrarily late in perturbation theory, preserves the stated two-particle axioms, remains bounded on real rapidities, preserves the Gaussian positivity property of the octagon ansatz, preserves its same-sign and opposite-sign rapidity corner limits, and disappears in the physical strong-coupling limit. Its first correction changes a demonstrably nonzero maximal-length word.

The deformations have extra complex-rapidity singularities. They are therefore **not** counterexamples to the physical duality or candidates claimed to describe the Wilson loop. They demonstrate exactly what is missing from an inference of physical uniqueness from the listed axioms and real-axis tests. A sufficient uniqueness theorem on the actual mirror-quotient rapidity surface is given below; its hypotheses are additional physical conditions, not consequences of the present bootstrap.

## Primary input

The scalar CDD freedom is explicit in [Sever–Tumanov–Wilhelm, arXiv:2112.10569v2](https://arxiv.org/abs/2112.10569v2), equations (23)–(26). The scalar transition contains \(G(r,s)\) multiplicatively, and the proposed solution obeys

\[
G(r,s)=G(s,r),\qquad G(r,r)=1,\qquad
G(-s,-r)=G(r,s),\qquad G(r^{2\gamma},s)=-G(r,s).
\tag{1}
\]

The square of the last equation is the bootstrap constraint; its sign follows for the published finite-coupling solution. The source is pinned locally as [paperIII.tex](source/arxiv-2112.10569v2/paperIII.tex), with the CDD constraints near lines 556–570 and the explicit crossing continuation in appendix C near line 1265.

That appendix emphasizes a necessary distinction: scalar mirror continuation ends at the coordinate \(r^\gamma=r+i\), but crosses the finite-coupling cuts. It cannot be implemented by merely shifting a perturbative coefficient of a general source. The factor constructed below is an **exact single-valued function of the projected coordinate**, so its continuation has no such extra branch monodromy; the argument is made at finite coupling before expansion.

The cut geometry is independently described in [Basso, arXiv:1010.5237v2](https://arxiv.org/abs/1010.5237v2), section 4.3, local [gkpRev.tex](source/arxiv-1010.5237v2/gkpRev.tex), source lines 1060–1083. For scalar dispersion the cuts have endpoints

\[
r=\pm2g+i(n+\tfrac12),\qquad n\in\mathbb Z.
\tag{2}
\]

This geometry helps formulate an analytic hypothesis; the dispersion result alone is not a theorem about the complete terminal's analytic surface.

## Exact deformation

For an integer \(M\ge1\), real \(\lambda\ge0\), and real coupling \(g\), define

\[
t(r)=\tanh(\pi r),\qquad
a_M(g)=\lambda(\pi^2g^2)^{2M}e^{-\pi^2g^2},
\]

\[
\boxed{H_M(g;r,s)=
\exp\left[a_M(g)\bigl(t(r)^{2M}-t(s)^{2M}\bigr)^2\right].}
\tag{3}
\]

If \(G_0\) is the published scalar CDD solution, set \(G_\lambda=G_0H_M\). Then:

* Exchange and reflection are preserved because the squared difference is symmetric, and \(t(-r)^{2M}=t(r)^{2M}\).
* The square limit is preserved exactly: \(H_M(r,r)=1\), with the first variation quadratic in \(r-s\). Thus its multiplication changes neither the kinematical residue nor its normalization.
* \(H_M(r+i,s)=H_M(r,s)\), and hence \(H_M(r^{2\gamma},s)=H_M(r,s)\). Indeed \(t\) is single-valued meromorphic with period \(i\). The exponential has isolated essential singularities but is still single-valued around them. A generic mirror path can be continued with detours around those points and ends at \(r+2i\). Its value is therefore unchanged. The minus sign in the crossing of \(G_0\) remains unchanged.
* \(H_M=1+O(g^{4M})\), preserving Born normalization. The coupling dependence is entire in \(g^2\).

These are finite-coupling statements about the explicit multiplier. They do not use the invalid inference that a periodic weak-coupling expansion of an arbitrary function must have trivial finite-coupling crossing.

The usual factorized scalar multi-particle construction also continues to cancel these factors in each square limit: when a paired rapidity is identified, identical symmetric \(H_M\) factors appear in numerator and denominator, and the remaining diagonal factor is one. This observes the same factorization framework; it does not construct unknown general matrix parts or prove the physical factorized transition.

## Bound and limiting test

On the real rapidity axis, \(0\le t(r)^{2M}\le1\), and hence

\[
1\le H_M(g;r,s)\le e^{a_M(g)}.
\tag{4}
\]

The bound is uniform in \(r,s\). It excludes the large-real-rapidity growth of the older \(\cosh\)-feature deformation in [ope-parity-sewing.md](ope-parity-sewing.md).

Both endpoints of the real line have the same feature value, \(t(\pm\infty)^{2M}=1\). Therefore \(H_M\to1\) when both rapidities tend independently to either real infinity, including the opposite-sign corner which fixes \(G_0(+\infty,-\infty)=\cosh(2\pi g)\). It also tends to one under a common large real shift with fixed difference. These limits preserve the rapidity tests already established for \(G_0\).

Furthermore \(a_M(g)\to0\) as \(g\to\infty\), so (4) gives \(H_M\to1\) uniformly on real rapidities. In particular the strong-coupling \(O(6)\) form-factor limit of 2112.10569 is unchanged. The factor \(e^{-\pi^2g^2}\), rather than \(e^{-g^2}\), also makes the coefficient at each later weak-coupling order obey the usual uniform source-weight count: every extra \(g^2\) brings a \(\pi^2\) period.

The feature-distance positivity is preserved as well. If \(c_i\) are real and \(\sum_i c_i=0\),

\[
\sum_{ij}c_ic_j\log H_M(r_i,r_j)
=-2a_M(g)\left[\sum_i c_i t(r_i)^{2M}\right]^2\le0.
\tag{5}
\]

Thus \(H_M^{-z}\) is a positive semidefinite Gaussian kernel for every \(z>0\). Multiplying \(G_0\) by \(H_M\) preserves the same property of \(G_0^{-z}\) by the Schur product rule. Positivity here is a property of the proposed feature representation, not an independently derived Wilson-loop axiom; the point is that even adding it does not eliminate this family.

There is a precise limit which (3) does **not** preserve: with \(s\) fixed and only \(r\to\pm\infty\),

\[
H_M\longrightarrow
\exp[a_M(g)(1-t(s)^{2M})^2].
\tag{6}
\]

An independently established complete one-leg asymptotic function could therefore constrain this family. The corner limits alone do not. No such complete physical one-leg boundary datum is supplied by the cited bootstrap.

## Period-free effect

Put \(q=g^2\). The leading correction is

\[
\Delta\log G=
\lambda q^{2M}\left[(\pi t(r))^{2M}-(\pi t(s))^{2M}\right]^2
+O(q^{2M+1}).
\tag{7}
\]

Since

\[
\pi t(r)=-i[\psi(\tfrac12+ir)-\psi(\tfrac12-ir)],
\]

the coefficient in (7) is a degree-\(4M\) polynomial in the same one-variable polygamma source algebra at order \(q^{2M}\). It has no independent positive-weight period. Thus it survives the maximal-length filtration of [period-free-bes.md](period-free-bes.md). The higher Taylor coefficients of the damping factor carry explicit \(\pi^2\) periods and do not change this leading period-free correction. Exponentiating (7) also supplies ordinary higher powers of that surviving correction.

The [chiral source map](period-free-dispersion.md) gives

\[
\pi t(r)\longmapsto i\operatorname{left}(X),
\qquad X=B-U.
\]

Spectral products compose commuting source operators, so the leading change of the normalized sewn primitive is

\[
\boxed{\Delta P_M(t)=\lambda\left[
X^{4M}Q(t)+Q(t)X^{4M}-2X^{2M}Q(t)X^{2M}\right].}
\tag{8}
\]

This is a concatenation-word identity. Replacing \(X^n\) by an ordinary logarithm power would miss the \(n!\) of its iterated-integral lift.

At \(t=0\), \(Q(0)=S=X+2U\), so (8) is

\[
2\lambda\left[X^{4M}U+UX^{4M}-2X^{2M}UX^{2M}\right].
\tag{9}
\]

Use the same real-line completion as the conditional first-power sewing theorem,

\[
\mathcal C(w)=\sum_{w=ab}a\shuffle\operatorname{rev}(b).
\]

The coefficient of the word \(UX^{4M}\) is exactly

\[
\boxed{[UX^{4M}]\,\mathcal C(\Delta P_M(0))
=2^{4M+2}\lambda\ne0.}
\tag{10}
\]

For a direct proof, the completion of each outer word \(X^nU\) or \(UX^n\) contributes \(\sum_{j=0}^n\binom nj=2^n\) to \(UX^n\). The middle word has at least one \(X\) preceding its \(U\) in either the prefix or reversed suffix for every cut, so it contributes zero. The factor \(2\lambda\) in (9) gives (10).

This mixed word cannot be canceled by a pure-\(X\) endpoint or local-contact polynomial. The new factor also equals one on both fixed relative poles \(r-s=i,2i\), because the tanh values then agree. It therefore preserves the localized fusion restrictions while changing the unlocalized scalar maximal symbol. Its first physical effect is at loop \(L=2M+1\), ordinary logarithmic degree zero, and iterated length \(4M+1\), with the normalization \(2u(1-u)\) used in [first-power-sewing.md](first-power-sewing.md).

Choosing \(M\) sufficiently large preserves any finite set of perturbative checks. For example, \(M=4\) first changes the nine-loop coefficient and therefore lies beyond the eight-loop data used in the cited 2021 terminal paper. This is a statement about that paper's test range, not a claim about the latest available perturbative data.

A separate [observable-space image test](boundary-cdd-image.md) excludes the whole two-dimensional quartic thermal deformation class, including \(M=1\), with other source data held fixed. Necessary weight-two prefix regularity suffices: the allowed first-jet image has rank 40 and the two deformation tensors raise it to 42. Higher empirical coaction pruning is not used in that result. The [weight-eight certificate](boundary-c8-jet.md) excludes the three-dimensional sextic thermal class within its stated published-space and rational-rank assumptions. These are additional global constraints beyond the terminal axioms and real-axis tests preserved above; they do not establish uniqueness against every deformation or at arbitrary loop order.

## Analytic exclusion

The obstruction in (3) is visible at finite coupling. The function \(t(r)\) has poles at \(r=i(n+\tfrac12)\); its exponential in (3) has essential singularities there for generic \(s\) and nonzero \(g\). These are the centers of the scalar weak-coupling cuts, rather than their finite-coupling branch endpoints in (2). On the lifted rapidity surface a generic cut-interior point is a smooth point. Thus a physical requirement that the terminal have no additional singularity at any such smooth point would exclude this example.

The position of a singularity on a chosen projected cut does not make it harmless: cuts are coordinate conventions, while singularities on the analytic surface are invariant. Conversely, the bootstrap axioms listed in 2112.10569 do not state this no-extra-surface-singularity condition or a complete allowed singularity divisor. Their explicit crossing check establishes the analytic continuation of the proposed solution, not a uniqueness theorem for every solution.

## Conditional uniqueness on the rapidity surface

Here is a precise sufficient replacement for a vague appeal to minimality. Fix generic \(s,g\), and let \(\mathcal R_{s,g}\) be a common analytic continuation surface for two candidate terminal solutions, with their expected singularities resolved. Let \(T=2\gamma\) be the double-mirror deck action and let

\[
\Sigma_{s,g}=\mathcal R_{s,g}/\langle T\rangle.
\]

The ratio \(H=G_1/G_0\) has trivial double-mirror monodromy. Suppose the following additional hypotheses hold:

1. \(H\) is single-valued and holomorphic on the actual connected quotient \(\Sigma_{s,g}\), including all lifted cut-interior and branch points. Matching zero/pole divisors and matching local branch data are sufficient ways to establish this; merely listing projected branch locations is not.
2. \(\Sigma_{s,g}\) admits a compact Riemann-surface completion by finitely many ends, or \(H\) factors through a finite cover with such a completion.
3. \(H\) is bounded at every omitted end on every relevant sheet, so each is removable. Real-axis bounds on one sheet are insufficient.

Then \(H\) extends holomorphically to a connected compact Riemann surface. The maximum principle makes it constant in \(r\). Finally the square limit \(H(s,s)=1\) fixes that constant, proving \(G_1=G_0\).

The proof is independent of the genus of the compactification. It does not assume the scalar rapidity surface is the projected cylinder. A concrete sufficient finite-cover condition is that the residual monodromy after double-mirror identification has finite image and finitely many branch orbits. Under \(w=e^{\pi r}\), the dispersion endpoints (2) project to four points \(w=\pm i e^{\pm2\pi g}\); a finite-sheeted cover with only these and finitely many known \(s\)-dependent branch points compactifies over the \(w\)-sphere. This is a **testable hypothesis**, not a derived statement about the full terminal. The primary dispersion analysis does not prove finite residual monodromy for that terminal or its ratio.

As a stronger elementary corollary, if the ratio actually descends to a holomorphic function on the ordinary \(2i\)-periodic cylinder and is uniformly bounded at both real-rapidity ends throughout a fundamental strip, it is constant. That corollary must not be substituted for the surface theorem without first proving descent across all cuts.

The current source material supplies neither the full relative singularity divisor nor the finite-cover/end-control hypotheses. The deformation (3) specifically violates hypothesis 1 while satisfying the listed bootstrap and real-axis tests. The sufficient theorem therefore isolates concrete physical input to seek, rather than silently upgrading an ansatz to a unique physical solution.

## Record

[terminal-physical-cdd.py](terminal-physical-cdd.py) checks exchange, reflection, diagonal normalization, all real rapidity corner limits, and the nonzero completed-word coefficient for \(M=1,2,3,4\), using exact rational and word algebra. [terminal-physical-cdd.json](terminal-physical-cdd.json) records the result. Equations (3)–(10) and the maximum-principle argument prove the general statements for all \(M\); the finite checks are certificates of their implementation.

# Localized free-source fusion

The normalized fermion and gluon pair densities are the two integer-shift restrictions of the same scalar source after replacing the BES resolvent by the identity. This holds coefficientwise at every perturbative order, including the elementary Zhukowski prefactors. It is stronger than a finite NLL or NNLL check:

\[
\boxed{
\mathcal Z_\psi(g;q)=\mathcal Z_\phi(g;q+i/2,q-i/2),\qquad
\mathcal Z_F(g;q)=\mathcal Z_\phi(g;q+i,q-i).
}
\tag{1}
\]

Here \(\mathcal Z\) is the density divided by its Born value, and all source contractions use \(R=1\). Equation (1) is a formal weak-coupling identity on the inherited large-sheet branch, away from rapidity poles and cuts. It does not equate a meromorphic coordinate finite part with the physical spectral contour. Their moving-pole contacts remain a separate step.

The physical inputs are the same-sheet delta terminal ansatz and the creation pentagons used in [ff-nll-input.md](ff-nll-input.md). The [period-free source argument](period-free-bes.md) explains why setting \(R=1\) suffices for the specified maximal-length first-power symbols. The full finite-coupling functions do not obey (1) merely because their free-resolvent representatives do.

## Primary convention

The scalar sources below use equations (28)–(29) of [arXiv:2112.10569v2](https://arxiv.org/abs/2112.10569v2), stored in [paperIII.tex](source/arxiv-2112.10569v2/paperIII.tex):

\[
K_n(r)=-\int_0^\infty\frac{dt}{t}J_n(2gt)
\frac{e^{t/2}\cos rt-J_0(2gt)}{e^t-1},
\]

\[
T_n(r)=-\int_0^\infty\frac{dt}{t}J_n(2gt)
\frac{e^{t/2}\sin rt}{e^t-1}.
\tag{2}
\]

Write \(Q_{nn}=(-1)^{n+1}n\) and \(\Pi_{nn}=(-1)^n\). The localized sources and transition prefactors use appendix C of [arXiv:1402.3307v1](https://arxiv.org/abs/1402.3307v1), source labels FandExponent, muSummary, and FCPs in [2pt.tex](source/arxiv-1402.3307v1/2pt.tex). Its scalar/gluon source convention differs in signs from (2). The explicit parity maps below retain that difference; no sign is inferred from a generic species label.

Define the elementary scalar measure exponent

\[
I_\phi(r)=\int_0^\infty\frac{dt}{t}(J_0(2gt)-1)
\frac{2e^{t/2}\cos rt-J_0(2gt)-1}{e^t-1}.
\tag{3}
\]

The normalized scalar density exponent at \(R=1\) is

\[
\begin{aligned}
\log\mathcal Z_\phi(r,s)
={}&I_\phi(r)+I_\phi(s)
+(T(r)+T(s))^TQ(T(r)+T(s))\\
&-(K(r)+K(s))^TQ(K(r)+K(s))
+\log G_{\rm free}(r,s).
\end{aligned}
\tag{4}
\]

This follows because the elementary pentagon and terminal exponents cancel in their ratio; the two measures remain. The scalar Born relative-rapidity denominator is not included in \(\mathcal Z_\phi\). In particular, equation (1) does not mean substituting \(r-s=i,2i\) directly into that singular Born denominator.

## Laplace branch

For \(n\ge1\), the elementary Laplace–Bessel transform is

\[
L_n(p)=\int_0^\infty\frac{dt}{t}e^{-pt}J_n(2gt)
=\frac1n\left(\frac{\sqrt{p^2+4g^2}-p}{2g}\right)^n,
\qquad \Re p>0.
\tag{5}
\]

Continue it coefficientwise with \(\sqrt{p^2+4g^2}\sim p\). Then

\[
L_n(-p)=(-1)^nL_n(p).
\tag{6}
\]

This is an identity of formal Laurent series in \(p\); imposing the principal square root independently at both points would be incorrect. With \(x(q)=(q+\sqrt{q^2-4g^2})/2\sim q\), the continued cosine and sine integrals are

\[
C_n(q)=\int_0^\infty\frac{dt}{t}J_n(2gt)\cos qt
=\frac{\cos(n\pi/2)}n\left(\frac g{x(q)}\right)^n,
\]

\[
S_n(q)=\int_0^\infty\frac{dt}{t}J_n(2gt)\sin qt
=\frac{\sin(n\pi/2)}n\left(\frac g{x(q)}\right)^n.
\tag{7}
\]

Equations (5)–(7) can first be proved with a convergent Laplace regulator. They then define the coefficientwise continuation used here. Expressions with a growing exponential below are not asserted to be ordinary convergent real-line integrals.

## Fermion source

At \(r=q+i/2,\ s=q-i/2\), the source means in (2) are

\[
\frac{K_n(r)+K_n(s)}2
=-\int_0^\infty\frac{dt}{t}J_n(2gt)
\frac{\cos qt-J_0(2gt)}{e^t-1}-\frac12C_n(q),
\]

\[
\frac{T_n(r)+T_n(s)}2
=-\int_0^\infty\frac{dt}{t}J_n(2gt)
\frac{\sin qt}{e^t-1}-\frac12S_n(q).
\tag{8}
\]

The first line is exactly the large-fermion \(\kappa_\psi\) in the appendix C convention. In the second line, the rational term occurs only for odd \(n\). Comparing the parity factor in the published \(\widetilde\kappa_\psi\) gives

\[
\boxed{
\tfrac12(K(r)+K(s))=\kappa_\psi(q),\qquad
\tfrac12(T(r)+T(s))=\Pi\widetilde\kappa_\psi(q).
}
\tag{9}
\]

Consequently the quadratic terms in (4) become
\(4(\widetilde\kappa_\psi^TQ\widetilde\kappa_\psi-\kappa_\psi^TQ\kappa_\psi)\), exactly the quadratic exponent of \(\mu_\psi/P_{\psi\bar\psi}\) at \(R=1\).

## Gluon source

At \(r=q+i,\ s=q-i\), the common scalar thermal factor is
\[
e^{t/2}\cosh t=\tfrac12(e^{3t/2}+e^{-t/2}).
\]
The gluon \(\kappa_F\) instead uses \(e^{(-1)^nt/2}\). The difference of the corresponding scalar mean and \(-\kappa_F\) is proportional to

\[
\int_0^\infty\frac{dt}{t}J_n(2gt)\cos qt
\begin{cases}
\sinh(t/2),&n\text{ even},\\
\cosh(t/2),&n\text{ odd}.
\end{cases}
\]

Both expressions vanish by (6). For the tilde source, comparison with \(\Pi\widetilde\kappa_F\) leaves a sine integral with \(\cosh(t/2)\) for even \(n\) and \(\sinh(t/2)\) for odd \(n\); these vanish by the same parity identity. Thus

\[
\boxed{
\tfrac12(K(r)+K(s))=-\kappa_F(q),\qquad
\tfrac12(T(r)+T(s))=\Pi\widetilde\kappa_F(q).
}
\tag{10}
\]

The global sign of \(\kappa_F\) has no effect in (4). Again the quadratic exponent becomes exactly the localized \(4(\widetilde\kappa_F^TQ\widetilde\kappa_F-\kappa_F^TQ\kappa_F)\).

## CDD term

Every fixed-order coefficient of the selected scalar source, \(K_n\) for even \(n\) and \(T_n\) for odd \(n\), is a derivative of \(\tanh\pi r\), up to a rapidity-independent constant. These source differences are \(i\)-periodic. Hence their difference at \(r=q+ij/2,\ s=q-ij/2\) vanishes for either integer \(j=1,2\). The scalar CDD logarithm is quadratic in precisely these differences, so

\[
G_{\rm free}(q+ij/2,q-ij/2)=1,\qquad j=1,2,
\tag{11}
\]

coefficientwise. This does not eliminate a pinch contribution created while continuing from noninteger \(j\); it identifies the source at its fixed-integer physical endpoint.

## Elementary exponent and prefactor

Let \(E_a(q)\) be the elementary exponent in the published conjugate pentagon prefactor. At coincident rapidities, the localized ratio \(\mu_a/P_{a\bar a}\) has elementary exponent \(-2E_a(q)\). Here

\[
E_\psi=\int_0^\infty\frac{dt}{t}(J_0-1)
\frac{J_0+1-2\cos qt}{e^t-1},
\]

\[
E_F=\int_0^\infty\frac{dt}{t}(J_0-1)
\frac{J_0+1-2e^{-t/2}\cos qt}{e^t-1}.
\tag{12}
\]

The scalar means obey

\[
I_\phi(q+i/2)+I_\phi(q-i/2)
=-2E_\psi+2J(q),
\]

\[
I_\phi(q+i)+I_\phi(q-i)
=-2E_F+2J(q+i/2)+2J(q-i/2),
\tag{13}
\]

where the continued elementary transform is

\[
J(z)=\int_0^\infty\frac{dt}{t}(J_0(2gt)-1)\cos zt
=\log\frac z{x(z)}.
\tag{14}
\]

For example, its formal series is
\[
J(z)=\sum_{m\ge1}\frac1{2m}\binom{2m}{m}\frac{g^{2m}}{z^{2m}},
\]
which follows directly by integrating the Bessel Taylor coefficients with the same Laplace prescription.

The square-root prefactors in the direct measure and conjugate pentagon cancel exactly. Dividing their ratio by its Born value gives

\[
\mathcal R_\psi(q)=\left(\frac q{x(q)}\right)^2,\qquad
\mathcal R_F(q)=
\left(\frac{q^2+1/4}{x(q+i/2)x(q-i/2)}\right)^2.
\tag{15}
\]

The additional terms in (13) are precisely \(\log\mathcal R_\psi\) and \(\log\mathcal R_F\). This proves the elementary part of (1), with no leftover rapidity-dependent rational multiplier. In particular, the cancellation found at NLL is the first term of an all-order prefactor identity.

## Scope of fusion

The paired Born family uses \(4\pi^2/[\cosh\pi(q+ij/2)\cosh\pi(q-ij/2)]\). Its fermion coefficient \(1/2\) at \(j=1\) and gluon coefficient \(-1/4\) at \(j=2\) reproduce the normalized physical Born densities. Equation (1) identifies their complete free-resolvent corrections on that same family.

The parity map in (9)–(10) explains why this result must not be promoted to an identity of the full finite-coupling functions. Restoring \(R\) changes the scalar tilde contraction to \(\widetilde\kappa_a^TQ\Pi R\Pi\widetilde\kappa_a\), while the physical localized density uses \(\widetilde\kappa_a^TQR\widetilde\kappa_a\). Their difference carries nontrivial resolvent corrections. It is absent in the free-resolvent representation and falls below the maximal length under the period filtration. The source equality alone does not select or cancel the moving-pole contour terms.

The consequence for all-log sewing is concrete: there is no new independent bulk density or Zhukowski multiplier in the two localized channels at the targeted maximal length. The same scalar source operator can be continued to both channels. A complete intertwiner still needs its boundary primitive, the combined all-order contact prescription, and the stated physical terminal/state-completeness input.

## Reproduction

Run the script with uv run research/antipodal-amplitude-duality/work/localized-free-fusion.py from the repository root.

[localized-free-fusion.json](localized-free-fusion.json) records the elementary thermal identities, exact cancellation of both transition prefactors, the Laplace parity checks, and the elementary logarithm series. The all-order proof is given by the source identities and formal Laplace continuation above; the finite coefficient checks fix conventions.

# Commuting scalar word hierarchy

The physical pure scalar Hamiltonian has a commuting hierarchy whose second member supplies the highest-length two-loop energy insertion. This result extends the [one-loop word Hamiltonian](ope-word-hamiltonian.md); it does not include the rational prefactor, terminal transition, or contour correction.

## Algebra

Work in the free concatenation algebra on \(U=[u]\), \(B=[1-u]\), and set \(S=U+B\), \(X=B-U\). Ordinary multiplication by \(\log[(1-u)/u]=2\sigma\) acts on symbols by shuffle multiplication, denoted \(\mathsf M_X\). Define concatenation derivations and operators, for \(m\ge0\), by

\[
\mathsf D_mU=UBX^m,\qquad \mathsf D_mB=BUX^m,\qquad
\mathsf L_m=\mathsf D_m+\tfrac12\operatorname{left}(SX^m).
\]

Then

\[
[\mathsf M_X,\mathsf L_m]=(m+1)\mathsf L_{m+1},\qquad
\operatorname{ad}_{\mathsf M_X}^m\mathsf L_0=m!\mathsf L_m.
\]

To prove this, write \(\mathsf M_X=\mathsf E_X+\operatorname{left}(X)\), where \(\mathsf E_X(U)=UX\), \(\mathsf E_X(B)=BX\). Applying the commutator to the generators gives \([\mathsf E_X,\mathsf D_m]=(m+1)\mathsf D_{m+1}\). Its remaining left multiplication is

\[
\tfrac12\mathsf E_X(SX^m)+\tfrac12[X,SX^m]-\mathsf D_mX
=\tfrac{m+1}{2}SX^{m+1}.
\]

This proves the identity on every word, without a finite-degree assumption.

The covariant derivations

\[
\nabla_m=\mathsf D_m+\tfrac12\operatorname{ad}_{SX^m}
\]

satisfy

\[
\nabla_mX=0,\qquad
\nabla_mS=\tfrac12(SX^mS-X^{m+2}).
\]

The commutator \([\nabla_m,\nabla_n]\) vanishes on \(X,S\): expanding its action on \(S\) leaves opposite copies of each term. Hence it vanishes on the full algebra. Moreover \(\mathsf L_m=\nabla_m+\tfrac12\operatorname{right}(SX^m)\). The right multiplication commutator cancels the difference of the two covariant derivatives of \(SX^n,SX^m\), proving

\[
[\mathsf L_m,\mathsf L_n]=0.
\]

## Solution

Introduce formal times \(t_m\) and \(\Theta=\sum_m t_mX^{m+1}\). All quotients by \(X\) below mean a formal power series divisible by \(X\); no inverse letter is introduced. Put

\[
F=\cosh(\Theta/2)-S\frac{\sinh(\Theta/2)}X,\qquad
G=S\cosh(\Theta/2)-X\sinh(\Theta/2),\qquad
A=F^{-1},\quad Q=F^{-1}G.
\]

Direct differentiation gives

\[
\partial_{t_m}F=-\tfrac12GX^m,\qquad
\partial_{t_m}G=-\tfrac12FX^{m+2},
\]

and therefore

\[
\partial_{t_m}Q=\tfrac12(QX^mQ-X^{m+2}),\qquad
\partial_{t_m}A=\tfrac12QX^mA.
\]

These are the simultaneous covariant flows \(Q=\exp(\sum_m t_m\nabla_m)S\) and Hamiltonian flows \(A=\exp(\sum_m t_m\mathsf L_m)1\). For the latter statement, observe that \(\nabla_mF=-\tfrac12(SX^mS-X^{m+2})\sinh(\Theta/2)/X\); substituting this into \(\mathsf L_m(F^{-1})\) gives \(\tfrac12QX^mF^{-1}\). Formal initial-value uniqueness completes the proof.

## Physical insertion

The [independent dispersion expansion](flux-nll-dispersion.md) gives

\[
\gamma_{0,s}(r)=2[\psi(s+ir)+\psi(s-ir)-2\psi(1)],
\]

\[
\gamma_{1,s}(r)=-\frac{\pi^2}{3}\gamma_{0,s}(r)
-\psi_2(s+ir)-\psi_2(s-ir)-12\zeta_3.
\]

With \(H_j=\gamma_j/4\), multiplication by \(2\sigma\) becomes \(i\partial_r\) on Fourier coefficients. Thus

\[
\operatorname{ad}_{\mathsf M_X}^2H_0
=-\frac{\gamma_0''(r)}4
=\frac{\psi_2(s+ir)+\psi_2(s-ir)}2.
\]

For the pure scalar word algebra this is \(2\mathsf L_2\). Consequently the energy correction acts, at maximal iterated length, as

\[
H_1^{\rm top}=-\mathsf L_2.
\]

The \(-\pi^2H_0/3\) and \(-3\zeta_3\) terms have smaller iterated length and do not enter this maximal symbol. The one-body energy evolution therefore uses

\[
\Theta=tX-g^2tX^3+O(g^4).
\]

In particular its Riccati variation is

\[
\delta Q=-\frac{g^2t}{2}(QX^2Q-X^4).
\]

This establishes a physical energy deformation of the scalar word mechanism. It does not yet permit differentiating the complete sewn leading-log identity: rational prefactors and the contact prescription also vary, and those variations require their own derivation. The Fourier commutator statement is an operator identity on an admissible test domain; singular physical Born measures require the separately tracked contour terms.

## Thermal insertion

There is also a useful expression for the rapidity-space thermal factors in the [NLL source](ff-nll-input.md). Write \(A=e^{t\mathsf L_0}1\) and \(\mathsf M=\mathsf M_X\). Since \([\mathsf L_0,\mathsf L_1]=0\),

\[
\mathsf M_t=e^{t\mathsf L_0}\mathsf M e^{-t\mathsf L_0}
=\mathsf M-t\mathsf L_1.
\]

For the scalar one-body Fourier transform, after removing the common \(\operatorname{sech}\sigma\) gauge, integration by parts gives

\[
\pi\tanh(\pi r)\longmapsto i\mathsf M_t A,\qquad
\pi^2\tanh^2(\pi r)\longmapsto
-\tfrac12\mathsf M_t^2A+\tfrac{\pi^2}{2}A.
\]

For the second identity, use
\(\partial_r^2\operatorname{sech}(\pi r)=
\pi^2(2\tanh^2(\pi r)-1)\operatorname{sech}(\pi r)\).
The commutator \([\mathsf M,\mathsf L_1]=2\mathsf L_2\) supplies the second-energy-derivative term when squaring \(\mathsf M-t\mathsf L_1\).

In fact \([\mathsf L_0,\operatorname{left}(X)]=0\), because
\(\mathsf D_0X=-[S,X]/2\). Since \(\mathsf M^n1=n!X^n\), this simplifies further to

\[
\mathsf M_tA=XA,\qquad \mathsf M_t^2A=2X^2A.
\]

Thus the highest-length scalar thermal insertions reduce to left concatenations on the same unit propagator. This statement is about the individual one-body transform; the complete rational sewing kernel and its endpoint terms still have to be combined before inferring an NLL duality identity.

## Reproduction

Run the script with uv run research/antipodal-amplitude-duality/work/ope-word-hierarchy.py from the repository root. The [exact record](ope-word-hierarchy.json) checks the commutator on words of length at most three for \(m=0,\ldots,4\), and the commuting operators on a small basis. These checks validate the implementation; the derivation above establishes all degrees.

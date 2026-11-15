# Fermion attachment normalization

Within the published factorized form-factor transition, the Born \(\psi_L\psi_S\bar\psi_S\bar\psi_L\) channel has the normalized density

\[
\boxed{\rho_{\psi f}(r)=\rho_\psi(r)
\left(\frac54r^2-2ir-\frac12\right),\qquad
\rho_\psi(r)=2\pi^2\operatorname{csch}^2\pi r.}
\tag{1}
\]

Its physical Fourier seed, with \(A=e^{2\sigma}\), is

\[
\boxed{D_\psi(A)=
-\frac{(A^4-9A^2-2)\log A+A^4+3A^2-4}{(A^2-1)^3},
\qquad D_\psi(1)=-\frac7{12}.}
\tag{2}
\]

This normalization is derived from the matrix contraction, symmetry/sheet multiplicities, and small-sheet contour. No aggregate one-loop coefficient is fitted. As with the other twist-four channels, the physical result remains conditional on the finite-coupling factorized FF transition used to obtain it.

## Convention

Use the fermion transitions and measures of [arXiv:1402.3307v1](https://arxiv.org/abs/1402.3307v1), with the correctly normalized two-fermion creation amplitude

\[
P_{\psi\bar\psi}(0|r,s)=\frac{i}{(r-s+2i)P_{\psi\bar\psi}(r|s)}.
\tag{3}
\]

This is equation label `fermionCase` in that source and agrees with the matrix part in appendix E of [arXiv:2112.10569v2](https://arxiv.org/abs/2112.10569v2). The displayed formula in the Born FFOPE paper omits the numerator \(i\), but its ancillary notebook contains it; this already documented discrepancy is explained in [born-lla-transform.md](born-lla-transform.md). No transition or measure is replaced by the differently normalized quantities of arXiv:1508.02987 in the calculation below.

The dynamical creation factor is the ordered product of the six inverse one-particle pentagon transitions. Its matrix factor is the explicit four-fermion creation matrix in appendix E of arXiv:2112.10569v2. The factorized creation rule and mirror construction of the matrix factor are also given in section 3 of [Belitsky, arXiv:1607.06555v3](https://arxiv.org/abs/1607.06555v3). The old convention has \(P_{\bar\psi\bar\psi}=P_{\psi\psi}\) and \(\mu_{\bar\psi}=\mu_\psi\); mixing it with the sign-redefined antifermion measure in arXiv:1508.02987 would give an incorrect phase.

At Born level let \(r\) be large-sheet and \(t\) small-sheet. The needed collapsed factors are

\[
\begin{aligned}
\frac{\mu_L(r)}{g^2}&=\frac{\pi}{r\sinh\pi r},&
\mu_S(t)&=-1,\\
\frac1{P_{L\bar L}(r|r)}&=\Gamma(1+ir)\Gamma(1-ir)=\frac{\pi r}{\sinh\pi r},&
P_{S\bar S}(t|t)&=1,\\
P_{L\bar S}(r|t)&=P_{S\bar L}(t|r)=1,&
P_{LS}(r|t)P_{\bar S\bar L}(t|r)&=t^{-2}.
\end{aligned}
\tag{4}
\]

The last product follows from the opposite signs of the ordered same-helicity large/small transitions. Appendix C.1 and its abbreviated expansion C.3 differ in the sign printed for an individual \(LS\) transition; the paired product in (4) is independent of that individual convention. Combining the first line with the large conjugate pentagon gives

\[
g^{-2}\frac{\mu_L(r)}{P_{L\bar L}(r|r)}
=\pi^2\operatorname{csch}^2\pi r=\frac12\rho_\psi(r).
\tag{5}
\]

## Matrix and multiplicity

Write the four-fermion creation matrix as

\[
\Pi^{A_1A_2}_{B_1B_2}
=\delta^{A_1}_{B_1}\delta^{A_2}_{B_2}\pi_1
+\delta^{A_1}_{B_2}\delta^{A_2}_{B_1}\pi_2.
\]

The direct terminal pairing identifies \(v_1=u_2\), \(v_2=u_1\) and contracts the indices with \(\delta_{A_1}^{B_2}\delta_{A_2}^{B_1}\). Thus its matrix coefficient is \(4\pi_1+16\pi_2\), not an additional factor of \(4^2\) multiplying an already contracted answer. Substitution of the primary appendix-E formulas yields exactly

\[
\boxed{M(d)=\frac{4d^2+22}{(d^2+1)(d^2+4)}
=\frac6{d^2+1}-\frac2{d^2+4},\qquad d=r-t.}
\tag{6}
\]

The factor \(1/(2!2!)=1/4\) accounts for the two identical fermions and two identical antifermions before their sheet decomposition. The two terminal pairings give equal integrals after the Watson permutation, as stated below the appendix-E contraction formula. After either pairing localizes the conjugate rapidities, there are two equal choices \((u_1,u_2)=(L,S)\) and \((S,L)\). Consequently,

\[
\frac1{2!2!}\times2_{\rm pairing}\times2_{\rm sheet}=1.
\tag{7}
\]

The \((2\pi)^2\) factors in the two terminal deltas cancel the corresponding two rapidity integrations. The resulting Born contribution, with \(g^2T^4\) stripped, is therefore

\[
\int_{\mathbb R+i0}\frac{dr}{2\pi}\,A^{2ir}
\left[-\frac{\rho_\psi(r)}2
\int_{\mathcal C_S}\frac{dt}{2\pi}\,t^2M(r-t)\right].
\tag{8}
\]

The minus sign is the small-sheet measure in (4). Equation (8) fixes the relative normalization before computing a Fourier transform or comparing with an aggregate form factor.

## Small contour

Section 6 of arXiv:1402.3307v1 defines \(\mathcal C_S\) as the **closed, counterclockwise half-moon contour in the lower half-plane** of the small sheet. Its central Zhukowski cut and the zero-momentum point at infinity are outside the contour. The same source explicitly reduces small-sheet integrations to the enclosed matrix poles; the small-sheet measure and dynamical pentagons introduce no further poles away from the central cut.

For (8), deform this contour to compact circles around \(t=r-i\) and \(t=r-2i\) before expanding at weak coupling. The expansion is then uniform on the contour, which stays away from the shrinking central cut. In particular, the constant behavior of \(t^2M(r-t)\) at large \(t\) does not authorize a separate real-line finite part or an added residue at infinity. Polynomial terms integrate to zero on the closed contour. Adding an infinity contribution would change the prescribed contour.

Using (6),

\[
\begin{aligned}
\int_{\mathcal C_S}\frac{dt}{2\pi}t^2M(r-t)
&=i\sum_{t=r-i,r-2i}\operatorname{Res}[t^2M(r-t)]\\
&=-3(r-i)^2+\frac12(r-2i)^2\\
&=-\frac52r^2+4ir+1.
\end{aligned}
\tag{9}
\]

Combining (9) with \(-\rho_\psi/2\) in (8) proves (1).

## Fourier seed and moment

Let \(D=A\partial_A\). In the localized Fourier convention, \(r\) is represented by \(D/(2i)\). The physical large-fermion contour already fixes

\[
P_{\psi,\mathrm{phys}}(A)=-\frac{4\log A}{A^2-1}.
\]

Equation (1) becomes the finite differential operation

\[
\boxed{D_\psi(A)=
\left(-\frac5{16}D^2-D-\frac12\right)P_{\psi,\mathrm{phys}}(A),}
\tag{10}
\]

which evaluates to (2). The finite-part seed differs from the physical seed by \(2\log A\). Hence the attachment contact is also fixed:

\[
D_{\psi,\mathrm{phys}}-D_{\psi,\mathrm{FP}}=-\log A-2.
\tag{11}
\]

It is not an adjustable attachment normalization. Since \(\mathcal J_1\) annihilates both constants and \(\log A\), the two prescriptions give identical positive energy moments. The complete contribution of this channel at leading logarithmic degree is

\[
\mathcal C_{\psi f,k}(A)=\mathcal J_1^kD_\psi(A),\qquad
\left.\mathcal W_3^{(k+1)}\right|_{\psi f,T^4\tau^k}
=T^4\frac{(-4\tau)^k}{k!}\mathcal C_{\psi f,k}(A).
\tag{12}
\]

The small fermions have \(E_S=1+O(g^6)\), so the one-loop energy in (12) is precisely the large pair's energy \(2\gamma_1(r)\). No extra evolution operator is introduced by the attachment.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/next-twist-fermion-normalization.py
```

The [certificate](next-twist-fermion-normalization.json) checks the matrix contraction, partial fractions, normalized residue, differential Fourier formula, contact term, and regular \(A=1\) limit exactly. Direct Fourier quadrature on the fixed contour \(r\in\mathbb R+0.08i\) agrees with (2) at \(A=1,2,3\) to better than \(10^{-30}\). This quadrature checks the prescribed density-to-seed transform independently of the aggregate one-loop coefficient. The newly pinned Matrix Pentagons source has its own provenance record; the older primary source hashes are stored in the certificate.

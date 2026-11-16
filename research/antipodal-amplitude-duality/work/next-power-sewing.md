# Next-power highest-length sewing

The four-channel Born form-factor OPE at genuine twist four sews into the **same completed word generator** as twist two at every positive energy moment. With \(A=e^{2\sigma}\), define

\[
M(A)=\frac{A^2+A^{-2}+4A+2}{4},\qquad
\Omega_k=\mathcal C(q_k)
=\operatorname{rev}\mathcal S_{k+1}\mathcal I[E^k].
\]

Then

\[
\boxed{\mathcal S_{k+1}\mathcal C_k(A)=-M(A)\,\Omega_k,
\qquad k\ge1.}
\tag{1}
\]

Here \(\mathcal C_k\) is the normalized genuine \(T^4\) moment, whereas \(\mathcal C\) without a subscript is the real-line word completion. After converting to a jet at fixed cross ratio \(u\), with \(b=1-u\), the result becomes

\[
\boxed{\mathcal S_{k+1}[\mathcal C_k+\mathcal B_k-\partial_A\mathcal B_k]_{A=b/u}
=\frac{2u-1}{4u^2b^2}\,\Omega_k.}
\tag{2}
\]

The physical qualification is retained: the scalar mixed-creation sign is the one selected by the independent one-loop aggregate in [next-twist-normalization.md](next-twist-normalization.md). Its source-only dynamical/matrix convention conversion remains unresolved. Equations (1)–(2) are conditional on that sign and the factorized Born attachment representation. They do not resolve the full all-loop two-variable proposition. The zeroth moment is excluded because its framing terms have the same length as the seed.

## Physical input

The independently normalized gluon and fermion attachment moments are differential insertions on their twist-two parents:

\[
\mathcal C_{Ff,k}=-\tfrac12(D+1)^2\mathcal B_{F,k},\qquad
\mathcal C_{\psi f,k}=\left(-\tfrac5{16}D^2-D-\tfrac12\right)\mathcal B_{\psi,k},
\quad D=A\partial_A.
\tag{3}
\]

The selected scalar attachment is

\[
\mathcal C_{\phi f,k}=-(\tfrac12+D)\mathcal B_{\phi,k}
-\tfrac52D^2\mathcal B_{\phi9,k},
\tag{4}
\]

where \(\mathcal B_{\phi9,k}\) is the scalar spectral moment with the extra relative factor \(1/[(r-s)^2+9]\). These are exact coefficientwise relations before taking maximal length: the coordinate derivative is multiplication by total rapidity and commutes with the energy insertion.

Let

\[
F_t(\sigma)=e^{t\mathcal H_{1/2}}\operatorname{sech}\sigma.
\]

Its highest-length coefficient is represented by the scalar unit propagator \(\mathscr A(t)=e^{t\mathsf L}1\), as proved in [ope-word-hamiltonian.md](ope-word-hamiltonian.md). Introduce the common bilocal product

\[
\mathcal U_t(x,A)=a_t(p)a_t(q),\qquad
p=\frac{x}{A+x},\quad q=\frac1{1+Ax},\quad0<x<1,
\tag{5}
\]

where \(a_t\) is the HPL realization of \(\mathscr A\). At order \(t^k/k!\), \(\mathcal U_t\) has maximal length \(k\).

The charge-two bound pair also belongs to this same bilocal representation. Define the continued homogeneous convolution

\[
I_j(t,\sigma)=\int_{\mathbb R}\cosh(jy)
F_t(\sigma+y/2)F_t(\sigma-y/2)\,dy.
\tag{6}
\]

Its spectral density and energy are

\[
\mu_j(r)=\frac{4\pi^2}{\cosh\pi(r+ij/2)\cosh\pi(r-ij/2)},\qquad
e_j(r)=\frac{\gamma_{1/2}(r+ij/2)+\gamma_{1/2}(r-ij/2)}4.
\]

At \(j=3\), \(\mu_3=4\pi^2\operatorname{csch}^2\pi r\) and \(e_3=\gamma_2/2\). The bound-pair density is \(r^2\mu_3/8\), so

\[
\boxed{\mathcal C_{2,k}=-\frac1{32}D^2 I_{3,k}^{\rm physical}.}
\tag{7}
\]

The original bound integral is regular at \(r=0\). Any local extension ambiguity in the unmultiplied double pole of \(I_3^{\rm physical}\) is killed by \(r^2\), or equivalently by \(D^2\). The distinction between coordinate continuation and the physical bound integral is nevertheless nonzero at higher moments and is treated below.

## Highest-length derivative

For a rational prefactor \(R(A)\) and a pure MPL \(H_n(A)\) of length \(n\),

\[
[D(RH_n)]_n=(DR)H_n.
\tag{8}
\]

Differentiating the pure function lowers its length by one. This rule also applies under the bilocal integral: differentiating the pure coefficient in (5) lowers length from \(k\) to \(k-1\), and the ensuing rational integration can restore at most one unit. Such terms cannot contribute to length \(k+1\). Thus the highest-length part of (3)–(7) is obtained by differentiating only the common rational kernel.

Likewise, if a rational integration kernel is a total derivative \(\partial_xK\), integration by parts leaves a boundary term of length at most \(k\) and an integral with a derivative of the pure input, again of length at most \(k\). Endpoint power divergences are combined with the same tangential regulator before taking the finite part. They do not create an additional highest-length term. This is the same associated-graded reduction used in the established twist-two sewing.

## Common rational kernel

Put \(\Delta=(x+A)(x+A^{-1})\). The twist-two kernels and the extra relative-Green kernel are

\[
\begin{aligned}
R_\phi&=\frac{-4x+2x^2}{\Delta},&
R_{\phi9}&=\frac{-x/2+2x^2/5-x^3/10}{\Delta},\\
R_\psi&=\frac{2(x+x^{-1})}{\Delta},&
R_F&=-\frac{x^2+x^{-2}}{\Delta},\qquad
R_{I_3}=\frac{4(x^3+x^{-3})}{\Delta}.
\end{aligned}
\tag{9}
\]

All multiply the same product (5). Therefore the complete genuine twist-four kernel at highest length is

\[
R_4=-(\tfrac12+D)R_\phi-\tfrac52D^2R_{\phi9}
-\tfrac12(D+1)^2R_F
+\left(-\tfrac5{16}D^2-D-\tfrac12\right)R_\psi
-\tfrac1{32}D^2R_{I_3}.
\tag{10}
\]

The [exact rational calculation](next-power-scalar-kernel.md) gives

\[
\boxed{R_4=-2M(A)\left[\frac1x-\frac1{x+A}-\frac1{x+A^{-1}}\right]
+\partial_xK(x,A),}
\tag{11}
\]

with an explicit rational \(K\). The three simple-pole residues are \(-2M,+2M,+2M\), respectively. All remaining terms are polynomial or higher-pole terms. In particular, the asymmetric moving-pole part of the scalar channel cancels against the localized channels; no additional marked word primitive remains at this grade. This identity was derived from the physical kernels, independently of the amplitude-tail prediction.

## Word primitive and endpoint

Use the same noncommutative generator as in [leading-log-sewing.md](leading-log-sewing.md):

\[
Q'=\frac12(Q^2-X^2),\qquad Q(0)=U+B,\qquad
X=B-U,
\quad q_k=\partial_t^kQ(0).
\]

The real-line completion is \(\mathcal C(w)=\sum_{w=rs}r\shuffle\operatorname{rev}(s)\). Its bilocal HPL realization \(\mathscr T(t;p,q)\) satisfies the proved differential identity

\[
\partial_x\mathscr T
=2\mathcal U_t(x,A)
\left[\frac1x-\frac1{x+A}-\frac1{x+A^{-1}}\right].
\tag{12}
\]

At \(x=1\), \(p=q=u=(1+A)^{-1}\), and the length-\(k+1\) symbol is \(\Omega_k=\mathcal C(q_k)\). Let \(T_k(\ell)\), \(\ell=\log A\), denote its common-cutoff finite part at \(x=0\). The [endpoint theorem](bfkl-endpoint-contact.md) gives, for \(k\ge1\),

\[
T_k=-c_k,
\quad c_{2m}=0,
\quad c_{2m+1}=\frac{(-1)^m\ell^{2m+2}}
{4^m(m!)^2(m+1)(2m+1)}.
\tag{13}
\]

Combining (11)–(12) gives the coordinate-continuation moment

\[
[\widetilde{\mathcal C}_k]_{k+1}
=-M(A)[\Omega_k-T_k].
\tag{14}
\]

The endpoint term has maximal length and cannot be discarded. The required cancellation comes from the physical spectral prescriptions.

## Physical pinch cancellation

The old localized sewing contacts are

\[
[\widetilde{\mathcal B}_{\psi,k}-\mathcal B_{\psi,k}]_{k+1}=c_k,
\qquad
[\widetilde{\mathcal B}_{F,k}-\mathcal B_{F,k}]_{k+1}=\cosh\ell\,c_k.
\tag{15}
\]

Apply the derivative rule (8) to the exact insertions (3). The resulting attachment contacts are

\[
\Delta_{\psi f,k}=-\frac12c_k,
\qquad
\Delta_{Ff,k}=-\frac12(D+1)^2(\cosh\ell)\,c_k=-A\,c_k.
\tag{16}
\]

The new [rate-three contour calculation](next-power-bound-kernel.md) tracks the analytic continuation of (6) from \(|\operatorname{Re}j|<1\) to \(j=3\). Its three pinch centers are \(r=-i,0,+i\). At length \(k+1\),

\[
[I_{3,k}^{\rm coord}-I_{3,k}^{\rm physical}]_{k+1}
=2(A^2+1+A^{-2})c_k.
\tag{17}
\]

The central and outer clusters have the same universal singular energy factor as the twist-two pinch, with the phases \(A^2,1,A^{-2}\). Their analytic energy remainders lower the maximum Fourier-logarithm degree and do not affect (17). Tracking the contour orientation fixes the displayed sign. Inserting (7) and again differentiating only the rational coefficient gives

\[
\Delta_{2,k}=-\frac1{32}D^2[2(A^2+1+A^{-2})]\,c_k
=-\frac{A^2+A^{-2}}4c_k.
\tag{18}
\]

The central pinch is removed at this highest length because its coefficient is constant; derivatives of \(c_k\) have lower length. Summing (16) and (18),

\[
\boxed{[\widetilde{\mathcal C}_k-\mathcal C_k]_{k+1}=-M(A)c_k.}
\tag{19}
\]

The scalar real-coordinate Green convolutions require no additional growing-mode prescription. Equations (13)–(14) and (19) now give

\[
[\mathcal C_k]_{k+1}
=-M\Omega_k+M(T_k+c_k)=-M\Omega_k,
\]

which proves (1) at every positive moment. Every step is coefficientwise at fixed \(k\); there is no exchange of an unbounded perturbative sum with an integral.

## Fixed-cross-ratio coefficient

The exact OPE-to-cross-ratio map is

\[
T^2=\frac v{1-v},\qquad
A=\frac{1-u-v}{u(1-v)}=\frac bu-v+O(v^2).
\]

Thus the normalized moment contributing to \(v^2(\log v)^k\) is

\[
\mathcal C_k(A_0)+\mathcal B_k(A_0)-\partial_A\mathcal B_k(A_0),
\quad A_0=b/u.
\tag{20}
\]

The established first-power result is \([\mathcal B_k]_{k+1}=\alpha(A)\Omega_k\), with \(\alpha(A)=(A+1)^2/(2A)\). At length \(k+1\), \(\partial_A\) acts only on \(\alpha\). The exact rational identity

\[
-M+\alpha-\alpha'
=\frac{(1-A)(1+A)^3}{4A^2}
=\frac{2u-1}{4u^2b^2}
\tag{21}
\]

proves (2). Restoring the loop/logarithm normalization gives

\[
\boxed{
\mathcal S_{k+1}\Bigl([v^2(\log v)^k][\log\mathcal W_3]^{(k+1)}\Bigr)
=\frac{2^{k-2}(2u-1)}{k!u^2b^2}\,\Omega_k,
\qquad k\ge1.}
\tag{22}
\]

The subtraction \(-W_2^2/2\) in the logarithmic observable begins one logarithmic degree lower, so it does not alter (22). The same qualification about the specified observable normalization as in the first-power theorem applies.

Because \(\Omega_k\) uses only \(u\) and \(1-u\), the possible \(1-2u\) letter of the separate twist-four scalar MPL representation cancels from this complete highest-length coefficient at every positive moment. Rational prefactors can still have apparent poles before the combined regular limit is taken.

If \(f_{1,k}\) and \(f_{2,k}\) denote the first- and second-power highest-length coefficients at this logarithmic degree, (22) is equivalently

\[
\boxed{f_{2,k}=\frac{2u-1}{2u(1-u)}f_{1,k}.}
\tag{23}
\]

This is precisely the independently derived second-jet amplitude-tail relation, equation (5) of [collinear-power-filtration.md](collinear-power-filtration.md), under the antipodal tail and small-cut hypotheses. The comparison uses the ambient amplitude first-entry tail, not the ordinary scalar collinear power of the amplitude, and does not interchange reversal with a scalar jet.

## Remaining grade

The disappearance of the extra marked primitive is special to maximal length. At the next length, derivatives of the pure factors in (5), the rational total derivative in (11), its endpoint terms, and the regular parts of the three pinch clusters all contribute. Equations (3)–(11) retain these concrete sources, so the calculation supplies a starting point for that next grade rather than an argument that it vanishes. Highest-length positive-power jets alone do not settle the lower-length ambiguity of the full antipodal proposition.

The calibrated scalar sign remains an explicit input to the kernel cancellation. Taking its opposite sign destroys (11) and the aggregate one-loop check. The present all-moment cancellation does not independently fix that source convention; resolving the full mixed-creation normalization is still a separate physical task.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/next-power-sewing.py
```

[next-power-sewing.json](next-power-sewing.json) certifies the exact sum of contact prefactors, endpoint cancellation, and fixed-cross-ratio rational factor. The linked scalar-kernel and bound-kernel notes contain the separate bulk and new contour derivations and certificates. The all-order statement follows from their rational identities, the established word primitive and endpoint theorem, and the displayed universal pinch argument; it is not extrapolated from finite-loop comparisons.

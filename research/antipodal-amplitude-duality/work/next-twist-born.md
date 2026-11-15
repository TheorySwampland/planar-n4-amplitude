# Next-twist Born sector

The actual next collinear power is a finite four-channel Born problem. It consists of the charge-two gluon bound-state pair and three channels obtained by attaching a small fermion–antifermion pair to the twist-two scalar, fermion, or gluon pair. The small fermions have no one-loop anomalous energy, so their highest-logarithm evolution uses the same large-particle Hamiltonians as the already solved twist-two sector. The new scalar attachment introduces only the relative-rapidity poles \(r-s=\pm3i\), which preserve the existing rational-coordinate MPL arrangement.

This note establishes the resulting **seed-class closure** and gives the independently normalized bound-pair contribution. It does not claim a fully normalized four-channel moment or a twist-four antipodal intertwiner: the three attachment seeds below retain their physical residue definitions, and their absolute relative normalization and small-sheet endpoint prescription have not been reduced to an independently checked closed formula. The full all-loop two-variable proposition remains open.

The subsequent [normalization calculation](next-twist-normalization.md) supplies explicit attachment seeds and derives both localized normalizations and the closed small-sheet contour. The scalar candidate is fixed by the independent one-loop aggregate, with its remaining source-convention sign discrepancy kept explicit. That follow-up narrows the missing input without changing the seed-class closure proved here.

## Source and state

The primary input is the discussion section of [the Born FFOPE paper, arXiv:2105.13367v2](https://arxiv.org/abs/2105.13367v2), followed by section 4 and appendix E of [the finite-coupling FFOPE paper, arXiv:2112.10569v2](https://arxiv.org/abs/2112.10569v2). The latter source is essential: the former explicitly calls its twist-four construction a conjecture and warns that its naive finite-coupling factorization fails the mirror axiom. The later paper provides a distributional crossing interpretation and the multi-particle factorized bootstrap, still described as a conjectural physical representation.

Write \(f=\psi_S\) for a small-sheet fermion and \(\psi=\psi_L\) for a large-sheet fermion. The Born channels at \(T^4=e^{-4\tau}\) are

| Channel | Large rapidity after terminal localization | Seed onset | One-loop total energy |
| --- | --- | --- | --- |
| \(F_2\bar F_2\) | one, \(r\) | \(g^2T^4\) | \(2\gamma_2(r)\) |
| \(Ff\bar f\bar F\) | one, \(r\) | \(g^2T^4\) | \(2\gamma_{3/2}(r)\) |
| \(\psi f\bar f\bar\psi\) | one, \(r\) | \(g^2T^4\) | \(2\gamma_1(r)\) |
| \(f\phi\bar\phi\bar f\) | two, \(r,s\) | \(g^2T^4\) | \(\gamma_{1/2}(r)+\gamma_{1/2}(s)\) |

Here \(\gamma_j(r)=2[\psi(j+ir)+\psi(j-ir)-2\psi(1)]\). The first channel is a pair of fundamental bound-state excitations. The remaining rows have four finite-coupling constituents but only two effective weak-coupling excitations. Depending on the residue, the small pair describes a descendant on one large constituent or two effective constituents. Therefore “four particles” does not by itself imply a \(g^4\) or later onset. Conversely, adding a separate conformal-descendant tower to these rows would double count the small-fermion mechanism.

The dispersion formula in appendix C.3, “Perturbative expansions”, of [arXiv:1402.3307v1](https://arxiv.org/abs/1402.3307v1) is particularly useful:

\[
E_f(t)=1+\frac{4\zeta_3g^6}{t^2}+O(g^8),\qquad
p_f(t)=\frac{2g^2}{t}+O(g^4),\qquad
\mu_f(t)=-1+O(g^2).
\tag{1}
\]

Thus a small attachment changes the bare twist and Born density, but contributes neither momentum nor anomalous energy at order \(g^0\) and \(g^2\), respectively. The finite coupling shifts in its momentum matter for lower logarithms. The effective-state/descendant interpretation and the finite residue strings are described in section 2 of [Córdova, arXiv:1606.00423v1](https://arxiv.org/abs/1606.00423v1). Its one-effective-particle hexagon measure must not be copied directly into this two-effective-particle form-factor problem.

At finite coupling the complete twist-four species list in appendix E of the later FFOPE paper is

\[
F_2\bar F_2,\quad FF\bar F\bar F,\quad F\psi\bar\psi\bar F,\quad
F\phi\bar\phi\bar F,\quad \psi\psi\bar\psi\bar\psi,\quad
\psi\phi\bar\phi\bar\psi,\quad\phi\phi\bar\phi\bar\phi,
\tag{2}
\]

with each fermion on either sheet. The nonzero Born cases of (2) are exactly the four rows above within the factorized representation. States containing only small fermions have no external large excitation supporting their attachment and give no additional Born seed. Generic four-particle states with finite momenta start contributing at four loops, not two: section 4.4 reports a complete twist-four match through three loops using only the bound pair and small-fermion states, and displays explicitly

\[
\mathcal W_{3,\phi^4}=g^8T^4[18e^{4\sigma}+O(e^{6\sigma})]+O(g^{10}T^4).
\tag{3}
\]

Consequently these generic states cannot enter the \(\tau^{L-1}\), \(\tau^{L-2}\), or \(\tau^{L-3}\) twist-four logarithmic towers. Their first possible logarithm at loop \(L\) is \(\tau^{L-4}\). The \(g^4T^4\) input for the next logarithmic tower consists of corrections to the existing Born channels and the logarithmic-observable subtraction discussed below; it must not be replaced by a new generic four-scalar Born density.

## Moment and bound pair

Let \(A=e^{2\sigma}\), and let \(d\nu_{4,a}^{(0)}\) denote the coefficient of \(g^2\) in the physical measure-times-creation-pentagon-times-terminal-transition for channel \(a\), including its symmetry factor, contracted indices, and prescribed small-sheet integration. Define

\[
\mathcal C_k(A)=\sum_{a\in\{2,Ff,\psi f,\phi f\}}
\int d\nu_{4,a}^{(0)}\,e^{ip_a^{(0)}\sigma}
\left(\frac{\gamma_a^{(1)}}4\right)^k.
\tag{4}
\]

The phases are \(A^{2ir}\) in the first three channels and \(A^{i(r+s)}\) in the scalar channel. In particular, small fermions do not contribute an extra factor \(A^{it}\). Within the Born FFOPE representation,

\[
\left.\mathcal W_3^{(k+1)}\right|_{T^4\tau^k}
=T^4\frac{(-4\tau)^k}{k!}\mathcal C_k(A).
\tag{5}
\]

The [bound-pair derivation](bound-pair-leading-log.md) supplies the fully normalized first summand:

\[
\rho_2(r)=\frac{\pi^2r^2}{2\sinh^2\pi r},\qquad
P_2(A)=\frac{A^2[(A^2+1)\log A-(A^2-1)]}{(A^2-1)^3},
\tag{6}
\]

\[
\mathcal C_{2,k}=\mathcal J_2^kP_2,\qquad
\mathcal J_jP=4\int_0^1\frac{z\,dz}{1-z^2}
\left[P(A)-\frac{z^{2j-2}}2\{P(Az)+P(A/z)\}\right].
\tag{7}
\]

The density is regular at \(r=0\), and \(P_2(1)=1/12\). The same derivation proves fixed-charge closure for every individual conjugate gluon-bound-state pair. It does not justify interchanging a sum over all bound-state charges with the perturbative expansion.

For the attachment channels, define their seeds \(D_F(A),D_\psi(A),d_\phi(u_1,u_2)\) by the three physical residue integrals in (4), with the scalar gauge and coordinates of [ope-leading-log-closure.md](ope-leading-log-closure.md). Equation (1) implies the exact highest-log evolution

\[
\mathcal C_k=
\mathcal J_2^kP_2+\mathcal J_{3/2}^kD_F+\mathcal J_1^kD_\psi
+4u(1-u)\left[(\mathcal L_1+\mathcal L_2)^kd_\phi\right]_{u_1=u_2=u},
\qquad u=\frac1{1+A}.
\tag{8}
\]

The \(u\) in (8) is the compact boundary coordinate, not the finite-\(T\) cross ratio in the final subsection. Equation (8) identifies the additional physical input precisely: three Born attachment seeds with their shared contour prescription. No new one-loop Hamiltonian is required.

## Rational attachment divisor

The all-species pentagon prefactors in appendix A.2, “Analytic continuation to small fermions”, of [arXiv:1508.02987v2](https://arxiv.org/abs/1508.02987v2), combined with the matrix parts in appendix E of arXiv:2112.10569v2, make the attachment integrals rational after the terminal deltas identify the two small rapidities. Convention changes between these sources alter intermediate phase and normalization factors; the following formulas deliberately strip those overall factors and retain the rational residue structure only.

Call the shared small rapidity \(t\). After dividing out the appropriate twist-two Born density, the three rational factors are proportional to

\[
\begin{aligned}
q_F(r,t)&=\frac{t^2}{(r-t)^2+1/4},\\
q_\psi(r,t)&=\frac{t^2[4(r-t)^2+22]}{[(r-t)^2+1][(r-t)^2+4]},\\
q_\phi(r,s,t)&=
\frac{t^2[-2(t-r)(t-s)-21/2]}{[(t-r)^2+9/4][(t-s)^2+9/4]}.
\end{aligned}
\tag{9}
\]

For example, the four mixed scalar–small-fermion pentagon factors multiply to \(t^{-2}\). The scalar–fermion matrix numerator at equal small rapidities is \(-2(t-r)(t-s)-21/2\), and its mixed denominators supply the two quadratics in the last line. The same-species four-fermion contraction supplies the numerator \(4(r-t)^2+22\). The four mixed gluon–small-fermion factors supply \(((r-t)^2+1/4)/t^2\). This is enough to determine the new divisors without guessing the singlet multiplicities.

The lower small-sheet poles are \(t=r-i/2\), \(t=r-i,r-2i\), and \(t=r-3i/2,s-3i/2\), respectively. The exact finite-residue sums, with an arbitrary common choice of \(i\) times residue, are

\[
\begin{aligned}
i\sum\operatorname{Res}q_F&=-(r-i/2)^2,\\
i\sum\operatorname{Res}q_\psi&=-\frac52r^2+4ir+1,\\
i\sum\operatorname{Res}q_\phi&=
\frac{-i}{2[(r-s)^2+9]}
\big[2r^3-2r^2s-2rs^2+2s^3
+4i(r^2+s^2)+12irs+18(r+s)-9i\big].
\end{aligned}
\tag{10}
\]

These are algebraic residue certificates, **not normalized physical densities**. In particular, (9) has polynomial behavior at large \(t\), so it must not be integrated over an arbitrary real contour with an independently chosen finite part. Its inherited small-sheet prescription and any endpoint/contact terms must accompany the physical integrand. The infinity expansions are \(q_F=1+2r/t+O(t^{-2})\), \(q_\psi=4+8r/t+O(t^{-2})\), and \(q_\phi=-2-2(r+s)/t+O(t^{-2})\). Thus the possible rational-contour infinity contributions have polynomial large-rapidity coefficients and do not enlarge the seed class below. All three integrands are regular at \(t=0\) for real large rapidities. Fixing the endpoint coefficients is part of the remaining normalization task, not a consequence of (10).

Equations (9)–(10) show that the localized attachment seeds are finite differential operators on the old localized seeds. The scalar attachment is a polynomial in \(r,s\), divided at worst by \((r-s)^2+9\), multiplying the old scalar density. Since the latter has relative poles only at \((r-s)^2+1\) and \((r-s)^2+4\), partial fractioning the complete scalar seed introduces the rates \(1,2,3\), with no repeated relative pole.

## Coordinate closure

For any positive integer \(n\), the gauged Fourier transform of

\[
\frac{\pi^2\operatorname{sech}(\pi r)\operatorname{sech}(\pi s)}{(r-s)^2+n^2}
\]

is the rational one-fold integral

\[
h_n(u_1,u_2)=\frac1{8n}\int_0^1 y^n
\left[
\frac1{(1-u_1+u_1y)(u_2+(1-u_2)y)}
+\frac1{(u_1+(1-u_1)y)(1-u_2+u_2y)}
\right]dy.
\tag{11}
\]

This follows directly from \(1/(d^2+n^2)=(2n)^{-1}\int e^{idq-n|q|}dq\) and the elementary sech transform. The old scalar seed is \(-4(h_1-h_2)\). The new rate \(n=3\) changes only the numerator \(y^n\); it leaves both integration poles and their resultant \(1-u_1-u_2\) unchanged.

Polynomial multiplication in \(r,s\) becomes a finite coordinate differential operator. Such differentiation changes rational prefactors but neither introduces a new divisor nor raises iterated length. Hence every seed described by (9)–(10), including polynomial contact terms, belongs to the same rational-prefactor MPL algebra

\[
\{u_1,u_2,1-u_1,1-u_2,1-u_1-u_2\}
\tag{12}
\]

and has length at most one. The two-coordinate operator \(\mathcal L_1+\mathcal L_2\) preserves (12) by the existing hyperlogarithmic integration argument. The two localized attachment channels preserve \(\{A,1-A,1+A\}\) under \(\mathcal J_{3/2}\) and \(\mathcal J_1\), and the bound pair does so under \(\mathcal J_2\).

Therefore every finite \(\mathcal C_k\) constructed from the physical Born attachment seed class has a rational-prefactor HPL representation on \(\{A,1-A,1+A\}\), of length at most \(k+1\). This conclusion is independent of the unknown relative constants in the displayed normalization-stripped residue factors. It remains conditional on the physical factorized Born representation; the finite residues and possible rational-contour infinity terms both lie in the proved class. The analysis does not yet produce the individual physical \(D_F,D_\psi,d_\phi\), a word recursion for their sum, or cancellation of the apparent \(1-A\) letter.

## One-loop benchmark and logarithmic observable

The exact one-loop expression in equation label `RRU1` of arXiv:2105.13367v2 gives an independent aggregate seed. With \(q=T^2\), expand

\[
\mathcal W_3^{(1)}=2\left[\operatorname{Li}_2(-A-q)
+\operatorname{Li}_2\left(-q-\frac{(1+q)^2}{A}\right)
-\operatorname{Li}_2(-q)+\frac12\log^2A+\frac{\pi^2}{6}\right].
\]

The coefficient of \(T^4=q^2\) is

\[
\boxed{\mathcal C_0(A)=
(A^2+4A+2+A^{-2})\log(1+A)
-(A^2+4A+2)\log A-A-\frac72-A^{-1}.}
\tag{13}
\]

At \(A=1\), this is \(8\log2-11/2\). Thus the three attachment seeds together have the definite diagonal value \(\mathcal C_0-P_2\), but this does not determine their separate energy moments: their Hamiltonians differ and the scalar seed has a two-coordinate lift. Using this aggregate function as the input to a single guessed \(\mathcal J\) would lose physical information.

Writing \(\mathcal W=1+T^2W_2+T^4W_4+\cdots\) gives

\[
[T^4]\log\mathcal W=W_4-\frac12W_2^2.
\tag{14}
\]

At loop \(L=k+1\), the product in (14) has at most \(\tau^{L-2}=\tau^{k-1}\). Thus (5) remains the highest-log coefficient of \(\log\mathcal W\). At the next logarithmic degree the subtraction is already fixed by the solved twist-two Born moments \(\mathcal B_j\):

\[
-\frac12T^4(-4\tau)^{k-1}
\sum_{j=0}^{k-1}\frac{\mathcal B_j(A)\mathcal B_{k-1-j}(A)}{j!(k-1-j)!},
\qquad k\ge1.
\tag{15}
\]

This is a \(g^4\) seed effect in the logarithmic observable, not a generic four-particle OPE state. The zeroth moments in (15) must retain their framing/contact prescription.

## Fixed-cross-ratio jet

The physical OPE coordinate \(A\) varies when taking a collinear jet at fixed form-factor cross ratio \(u\). The exact map gives

\[
T^2=\frac{v}{1-v},\qquad
A=\frac{1-u-v}{u(1-v)}=A_0-v+O(v^2),\qquad
A_0=\frac{1-u}{u}.
\tag{16}
\]

Also \(-4\tau=2\log v-2\log(1-v)\). The second term changes only lower logarithmic degrees. Combining the genuine \(T^4\) term with the expansion of the \(T^2\) term gives

\[
\boxed{
[v^2(\log v)^k]\,[\log\mathcal W_3]^{(k+1)}
=\frac{2^k}{k!}
\left[\mathcal C_k(A_0)+\mathcal B_k(A_0)-\partial_A\mathcal B_k(A_0)\right].}
\tag{17}
\]

Equation (17) is in the stated \(\mathcal W\) normalization. Any conversion to the exact BDS-like observable must still use its specified framing. It is already clear that the fixed-\(u\) second-power coefficient is not solely the twist-four moment. The derivative and twist-mixing terms preserve the same HPL closure and length bound. This kinematic conversion does not assert that symbol reversal commutes with the collinear jet.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/next-twist-born.py
uv run research/antipodal-amplitude-duality/work/bound-pair-leading-log.py
```

[next-twist-born.json](next-twist-born.json) records the exact residues, their new divisor, the coordinate resultant, the independent one-loop expansion, and the fixed-cross-ratio jet map. It explicitly identifies the attachment factors as normalization-stripped. The bound-pair certificate additionally checks the Fourier seed and first energy moment against numerical rapidity quadrature. The three newly downloaded primary source sets have individual provenance records under `source/arxiv-1402.3307v1`, `source/arxiv-1508.02987v2`, and `source/arxiv-1606.00423v1`; existing FFOPE source hashes are also recorded in the certificate.

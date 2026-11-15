# Twist-four attachment normalization

The gluon and large-fermion attachment channels now have independently normalized Born seeds. Their prescribed small-sheet contours are closed: retaining the arc fixes the polynomial behavior at infinity, so no adjustable small-sheet contact remains. The scalar attachment reduces to an explicit bilocal differential seed with one overall convention sign still requiring clarification in the published dynamical/matrix split. The independent one-loop aggregate selects the sign displayed below exactly; this check is recorded separately from the source derivation.

Thus there is a concrete four-channel all-moment candidate, with a sharply localized remaining normalization issue rather than an unknown scalar rapidity function. The physical factorized terminal ansatz remains a common assumption throughout, as in the preceding [state and closure analysis](next-twist-born.md).

## Independently normalized localized seed

Let \(A=e^{2\sigma}\), \(D=A\partial_A\), and use the physical Born seeds

\[
P_F=-\frac{2A\log A}{A^2-1},\qquad
P_{\psi,\mathrm{phys}}=-\frac{4\log A}{A^2-1}.
\tag{1}
\]

The parent densities are \(\rho_F=-\pi^2\operatorname{sech}^2\pi r\) and \(\rho_\psi=2\pi^2\operatorname{csch}^2\pi r\), with the latter's prescribed contour retained. The two exact attachment densities are

\[
\boxed{\begin{aligned}
\rho_{Ff}(r)&=2(r-i/2)^2\rho_F(r),\\
\rho_{\psi f}(r)&=\left(\frac54r^2-2ir-\frac12\right)\rho_\psi(r).
\end{aligned}}
\tag{2}
\]

Their Fourier seeds are

\[
\boxed{\begin{aligned}
D_F(A)&=-\frac12(D+1)^2P_F(A)
=\frac{4A[(A^2+1)\log A-(A^2-1)]}{(A^2-1)^3},\\
D_\psi(A)&=\left(-\frac5{16}D^2-D-\frac12\right)P_{\psi,\mathrm{phys}}(A)\\
&=-\frac{(A^4-9A^2-2)\log A+A^4+3A^2-4}{(A^2-1)^3}.
\end{aligned}}
\tag{3}
\]

In particular \(D_F(1)=1/3\) and \(D_\psi(1)=-7/12\). The [gluon derivation](next-twist-gluon-normalization.md) fixes the factor \(-2\) multiplying its small-rapidity integrand from flavor trace \(4\), creation matrix \(1/2\), and \(\mu_f/P_{f\bar f}=-1\). It also proves cancellation of the mixed pentagon convention factors between the convenient all-species formulas and the original FFOPE convention. The [fermion derivation](next-twist-fermion-normalization.md) fixes its multiplicity from

\[
\frac1{2!2!}\times2_{\rm terminal\ pairing}\times2_{\rm sheet\ assignment}=1.
\]

Neither derivation uses the aggregate one-loop coefficient. They give respectively

\[
\frac{\rho_{Ff}}{\rho_F}
=-2\oint_{\mathcal C_S}\frac{dt}{2\pi}\frac{t^2}{(r-t)^2+1/4},
\]

\[
\frac{\rho_{\psi f}}{\rho_\psi}
=-\frac12\oint_{\mathcal C_S}\frac{dt}{2\pi}
\frac{t^2[4(r-t)^2+22]}{[(r-t)^2+1][(r-t)^2+4]}.
\tag{4}
\]

The contour \(\mathcal C_S\) is the counterclockwise lower half-moon prescribed in [arXiv:1402.3307v1](https://arxiv.org/abs/1402.3307v1). Deform it to finite circles around the enclosed poles before taking the Born limit. Then \(\oint dt/(2\pi)=i\sum\operatorname{Res}\). Polynomial pieces integrate to zero around the complete closed contour; discarding the arc and adding a real-line finite part would define a different integral. This resolves the small-sheet endpoint uncertainty left in the earlier seed-class note.

The physical large-fermion contact is separate. Replacing \(P_{\psi,\mathrm{phys}}\) by its symmetric finite part changes \(D_\psi\) by \(-\log A-2\). The operator \(\mathcal J_1\) annihilates both terms, so they affect only the zeroth attachment moment. They must nevertheless be retained in the one-loop aggregate.

The bound-pair seed is already fixed independently:

\[
P_2(A)=\frac{A^2[(A^2+1)\log A-(A^2-1)]}{(A^2-1)^3}.
\tag{5}
\]

An additional exact relation is \(D_F=4P_2/A\). This does not identify their positive energy moments: the two channels evolve with \(\mathcal J_{3/2}\) and \(\mathcal J_2\), respectively.

## Scalar residue and convention

Write \(d=r-s\), \(m=r+s\),

\[
N=-2(t-r)(t-s)-\frac{21}{2},\qquad
Q=[(t-r)^2+9/4][(t-s)^2+9/4].
\]

The collapsed mixed creation matrix in appendix E of [arXiv:2112.10569v2](https://arxiv.org/abs/2112.10569v2) is

\[
\Pi_{f\phi\phi\bar f}(t,r,s,t)
=-\frac{N}{4Q(d+i)(d+2i)}.
\tag{6}
\]

The four mixed pentagons multiply to \(t^{-2}\). Their old/new convention phases cancel pairwise, as follows from the mixed entries in the Born paper's appendix-C \(\Omega\) matrix and the small-sheet formulas in appendix A.2 of arXiv:1508.02987v2. The small-pair measure contributes \(-1\), and the flavor trace contributes \(4\) relative to the scalar parent. The scalar symmetry factor \(1/2\) is present in both parent and attachment and therefore cancels in their ratio.

There is a source-level sign issue in extracting that ratio:

| Input | Scalar pair factor after stripping the same Gamma ratio |
| --- | --- |
| Physical two-scalar creation amplitude, `scalarCase` of arXiv:1402.3307v1 and the Born FFOPE display | \(+1/[(d+i)(d+2i)]\) |
| Two-hole creation matrix from `2GammaHole` and `SingletHoleFF` of [arXiv:1607.06555v3](https://arxiv.org/abs/1607.06555v3) | \(+1/[(d+i)(d+2i)]\) |
| Standalone scalar matrix listed in appendix E.1 of arXiv:2112.10569v2 | \(-1/[(d+i)(d+2i)]\) |

Combining (6) directly with the physical positive pair factor gives the attachment integrand \(+t^2N/Q\). Dividing the mixed matrix by the standalone negative matrix instead gives \(-t^2N/Q\). A matrix factor can carry a sign compensated in its dynamical factor, so this comparison alone is not sufficient to declare a misprint or to choose a sign in the complete mixed amplitude. The retrieved sources do not give an unambiguous common-convention full mixed creation amplitude that settles this residual conversion. No new matrix *function* is missing: the missing datum is this overall dynamical/matrix normalization for the ordered state \(f\phi\phi\bar f\).

Define the positive-integrand candidate by

\[
\rho_{\phi f}^{(+)}(r,s)=\rho_{0,\phi}(r,s)
\oint_{\mathcal C_S}\frac{dt}{2\pi}\frac{t^2N}{Q}.
\tag{7}
\]

The finite lower poles \(t=r-3i/2,s-3i/2\), with their coincident limit included, give the simple exact result

\[
\boxed{\frac{\rho_{\phi f}^{(+)}}{\rho_{0,\phi}}
=-\frac12-im+\frac{5m^2}{2(d^2+9)}.}
\tag{8}
\]

This is the simplification of the previous cubic residue numerator. Its small-sheet contour has no adjustable endpoint term, for the same reason as (4). The alternative convention multiplies all of (7)–(8) by \(-1\). The independent aggregate check below selects the plus-integrand candidate, but that selection is recorded as an observable anchor, not as an independent derivation of the missing conversion.

## Explicit bilocal seed

Let \(G(\sigma_1,\sigma_2)=\operatorname{sech}\sigma_1\operatorname{sech}\sigma_2\), \(u_i=(1+e^{2\sigma_i})^{-1}\), \(b_i=1-u_i\). Define the elementary relative-Green seed

\[
h_n(u_1,u_2)=\frac1{8n}\int_0^1y^n
\left[\frac1{(b_1+u_1y)(u_2+b_2y)}
+\frac1{(u_1+b_1y)(b_2+u_2y)}\right]dy.
\tag{9}
\]

The parent scalar seed and its extra relative denominator are

\[
h_0=-4h_1+4h_2,\qquad
h_9=-\frac12h_1+\frac45h_2-\frac3{10}h_3.
\tag{10}
\]

Indeed, \(Gh_9\) is the Fourier transform of \(\rho_{0,\phi}/(d^2+9)\), since

\[
\frac{-12}{(d^2+1)(d^2+4)(d^2+9)}
=-\frac1{2(d^2+1)}+\frac4{5(d^2+4)}-\frac3{10(d^2+9)}.
\]

Conjugating \(\partial_{\sigma_1}+\partial_{\sigma_2}\) by \(G\) gives the explicit rational differential operator

\[
\mathfrak D=-2u_1b_1\partial_{u_1}-2u_2b_2\partial_{u_2}
+2(u_1+u_2-1).
\tag{11}
\]

Therefore the positive-integrand candidate has the fully explicit bilocal seed

\[
\boxed{d_\phi^{(+)}=-\frac12(1+\mathfrak D)h_0
-\frac58\mathfrak D^2h_9.}
\tag{12}
\]

This is a finite rational one-dimensional integral followed by a second-order differential operator. It retains the off-diagonal information needed for subsequent evolution. Replacing it by only its diagonal value would again lose that information.

## Independent aggregate check

For a compact diagonal expression, define

\[
J_n(c)=\sum_{j=0}^{n-1}\frac{(-c)^j}{n-j}
+(-c)^n\log\frac{1+c}{c},\qquad
S_n(A)=\frac{A[J_n(A)-J_n(A^{-1})]}{n(1-A^2)}.
\tag{13}
\]

The functions \(S_n\) are the diagonal ungauged transforms corresponding to (9). Put \(S_0=-4S_1+4S_2\) and \(S_9=-S_1/2+4S_2/5-3S_3/10\). Then (12) restricts to

\[
D_\phi^{(+)}(A)=-\frac12S_0-DS_0-\frac52D^2S_9.
\tag{14}
\]

Using the independently fixed localized seeds, exact symbolic simplification gives

\[
\boxed{P_2+D_F+D_\psi+D_\phi^{(+)}
=(A^2+4A+2+A^{-2})\log(1+A)
-(A^2+4A+2)\log A-A-\frac72-A^{-1}.}
\tag{15}
\]

The right side is precisely the \(T^4\) coefficient of the independently known one-loop expression `RRU1` in arXiv:2105.13367v2. No coefficient function has been fit in (15). The opposite overall scalar convention gives a nonzero discrepancy \(-2D_\phi^{(+)}\). At \(A=1\), the four contributions are respectively

\[
\frac1{12},\qquad \frac13,\qquad-\frac7{12},\qquad
8\log2-\frac{16}{3},
\]

whose sum is \(8\log2-11/2\). Thus the observable anchor uniquely selects the candidate (12) among the two convention choices. It does not by itself prove that no additional physical Born channel was omitted; the four-channel content is inherited from the stated FFOPE representation.

## All-moment representation

With the scalar sign selected by (15), all four Born moments have the concrete representation

\[
\boxed{\mathcal C_k(A)=
\mathcal J_2^kP_2(A)+\mathcal J_{3/2}^kD_F(A)+\mathcal J_1^kD_\psi(A)
+4u(1-u)\left[(\mathcal L_1+\mathcal L_2)^kd_\phi^{(+)}\right]_{u_1=u_2=u},
\quad u=(1+A)^{-1}.}
\tag{16}
\]

The normalized highest-log OPE term is \(T^4(-4\tau)^k\mathcal C_k/k!\) at loop \(k+1\). The operators are the established physical one-loop Hamiltonians; the small pair carries no one-loop anomalous energy. Equation (16) is independently normalized in the bound, gluon-attachment, and fermion-attachment channels. Its scalar normalization is conditional on the explicit convention identification compatible with (15). The one-loop check cannot justify replacing the distinct channel Hamiltonians by a single operator acting on their summed seed.

Compared with the completed first-power sewing, the genuinely new scalar input in (16) is the relative Green mode of rate three in \(h_9\), together with the displayed total-coordinate derivatives. This is a concrete starting point for a higher-power sewing calculation. No such sewing identity or amplitude-side matching is claimed here.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/next-twist-normalization.py
uv run research/antipodal-amplitude-duality/work/next-twist-gluon-normalization.py
uv run research/antipodal-amplitude-duality/work/next-twist-fermion-normalization.py
```

The main [certificate](next-twist-normalization.json) records the scalar finite residues, coincident-rapidity limit, relative partial fraction, exact aggregate identity, opposite-sign discrepancy, and direct closed-contour checks. The two channel certificates independently verify their normalization and Fourier seeds. New primary sources are pinned under `source/arxiv-1410.2534v2` and `source/arxiv-1607.06555v3`, each with provenance. The unresolved scalar convention issue is explicitly included in the certificate's scope.

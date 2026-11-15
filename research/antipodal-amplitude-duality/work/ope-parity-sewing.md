# Parity sewing of the terminal kernel

The scalar terminal CDD ansatz has an exact algebraic sewing description in terms of the BES kernel. It requires adding a parity-reflected **precision operator**, rather than averaging or restricting the ordinary BES resolvent. This distinction already changes the CDD exponent at order \(g^4\). The result supplies a concrete operator target for an OPE proof; no physical contour transformation identifying this sewing with the antipodal amplitude has been constructed.

The derivation below is conditional on the finite-coupling terminal ansatz, whose physical uniqueness is not proved by the available bootstrap axioms. It does not turn the published finite-order agreement into an all-loop theorem.

## Input

The definitions are from [Sever–Tumanov–Wilhelm, arXiv:2112.10569v2, equations (27)–(33)](https://arxiv.org/html/2112.10569v2#S3.SS3). Their BES matrix is \(K\), its octagon specialization is \(K_o\), and the sources are \(\kappa^r,\widetilde\kappa^r\), with rapidity \(r\). The terminal ansatz combines the even \(\kappa\) modes and odd \(\widetilde\kappa\) modes through \((1+K_o)^{-1}\). The remaining derivation is an algebraic consequence of those definitions.

Let

\[
D_{nn}=n,\qquad \Pi_{nn}=(-1)^n,\qquad
Q=-\Pi D,\qquad R=(1+K)^{-1},\qquad R_o=(1+K_o)^{-1}.
\]

Use odd modes followed by even modes. The tilted-kernel definition implies

\[
K_o=2\begin{pmatrix}K_{oo}&0\\0&K_{ee}\end{pmatrix}
=K+\Pi K\Pi.
\tag{1}
\]

Every identity can first be interpreted on a finite mode truncation. Since the mode-\(n\) source starts at \(g^n\) and \(K_{mn}\) starts at \(g^{m+n}\), only finitely many modes affect each formal perturbative coefficient. Thus (1) and its consequences are coefficientwise all-order identities of the stated ansatz, without an unjustified interchange of infinite sums.

## Resolvent identity

Substitute \(K=R^{-1}-1\) into (1). The exact result is

\[
\boxed{R_o=\left(R^{-1}+\Pi R^{-1}\Pi-1\right)^{-1}.}
\tag{2}
\]

This is not \(\frac12(R+\Pi R\Pi)\), nor is it the restriction of \(R\) to its parity blocks. It retains the doubled diagonal interaction and removes the mixed-parity interaction before inversion. In particular,

\[
(R_o)_{oo}=(1+2K_{oo})^{-1},
\qquad
R_{oo}=\left(1+K_{oo}-K_{oe}(1+K_{ee})^{-1}K_{eo}\right)^{-1}.
\]

The difference is present even before the mixed block contributes. A putative direct identification of the form-factor terminal kernel with a parity-selected amplitude propagator therefore misses an explicit operator transformation.

## Quadratic distance

Define the real source vector

\[
\eta^r=\kappa^r_++\widetilde\kappa^r_-,\qquad
\Delta\eta=\eta^r-\eta^s.
\]

The two summands live in orthogonal parity blocks. Using the symmetry of \(QR_o\), the published CDD exponent reduces exactly to

\[
\boxed{\log G(r,s)=2(\Delta\eta)^T D R_o\Delta\eta.}
\tag{3}
\]

For example, the \(f_5\) combination is \(-2\Delta\kappa_+^T QR_o\Delta\kappa_+\), while the \(f_6\) combination is \(+2\Delta\widetilde\kappa_-^T QR_o\Delta\widetilde\kappa_-\). On even modes \(Q=-D\); on odd modes \(Q=D\). Both therefore enter (3) with the same sign.

For real coupling and real rapidities, the weighted octagon matrix

\[
\mathcal K_o=D^{1/2}K_oD^{-1/2}
\]

is a positive semidefinite Gram matrix. Within either parity block its entries are

\[
(\mathcal K_o)_{mn}=4\sqrt{mn}
\int_0^\infty\frac{dt}{t(e^t-1)}J_m(2gt)J_n(2gt),
\]

and its mixed blocks vanish. Hence \(C=(1+\mathcal K_o)^{-1}\) is positive definite on every finite truncation, and

\[
\log G(r,s)=2\|C^{1/2}D^{1/2}(\eta^r-\eta^s)\|^2\ge0.
\tag{4}
\]

The infinite-dimensional conclusion needs convergence of the displayed norm; formally the coefficientwise identities remain valid regardless. When that norm converges, (4) gives

\[
1\le G(r,s)\le
\exp\left(2\|D^{1/2}(\eta^r-\eta^s)\|^2\right).
\]

It also yields an analytic constraint beyond the basic exchange and square-limit axioms: \(G(r,s)^{-t}\) is a positive semidefinite kernel for every real \(t>0\). Indeed, it is a Gaussian kernel of the feature vector \(C^{1/2}D^{1/2}\eta^r\). Equivalently, for real \(c_i\) with \(\sum_i c_i=0\),

\[
\sum_{ij}c_i c_j\log G(r_i,r_j)
=-4\left\|\sum_i c_i C^{1/2}D^{1/2}\eta^{r_i}\right\|^2\le0.
\]

This constraint is a consequence of the specified kernel ansatz. It is not derived here from the physical Wilson-loop definition and does not by itself fix the CDD ambiguity.

For example, for any positive integer \(N\), multiplying \(G(r,s)\) by

\[
\exp\left[g^{2N}(\cosh\pi r-\cosh\pi s)^2\right]
\]

preserves symmetry, reflection, the double-mirror periodic multiplier, the diagonal square limit, and this positivity property. Its logarithm adds another squared feature distance. It can begin arbitrarily late in perturbation theory. Additional growth or physical feature-space conditions are needed to exclude it.

## Gaussian sewing

There is an exact finite-mode Gaussian realization of (2). In the weighted basis, the BES matrix has the real block form

\[
\mathcal K=D^{1/2}KD^{-1/2}
=\begin{pmatrix}A&B\\-B^T&C_0\end{pmatrix},
\]

where \(A,C_0\) are symmetric Gram matrices. With \(S=\operatorname{diag}(1_o,i1_e)\),

\[
\mathcal K_s=S^{-1}\mathcal KS
=\begin{pmatrix}A&iB\\iB^T&C_0\end{pmatrix}
\]

is complex symmetric, and its parity reflection is its complex conjugate. Define the unnormalized mode Gaussian

\[
\Psi_B(x)=\exp[-\tfrac12x^T(1+\mathcal K_s)x],
\qquad \Psi_0(x)=\exp[-\tfrac12x^Tx].
\]

Pointwise multiplication gives

\[
\frac{\Psi_B(x)\Psi_B(\Pi x)}{\Psi_0(x)}
=\exp[-\tfrac12x^T(1+\mathcal K_o)x].
\tag{5}
\]

The division by one vacuum Gaussian matters: multiplying the two factors without it would double the identity in the precision operator. If \(Z_o(j)\) is the Gaussian integral on the right with source \(j\), then

\[
G(r,s)=\frac{Z_o(2D^{1/2}\Delta\eta)}{Z_o(0)}.
\tag{6}
\]

Thus the required terminal covariance can be produced by sewing one auxiliary BES Gaussian to its parity-reflected copy with one vacuum factor removed. These are auxiliary Bessel-mode Gaussians, not yet physical flux-tube wavefunctions or amplitude integration contours. A physical OPE proof would have to identify precisely this operation, its source difference, and the associated normalization in the correlated amplitude expansion. Equations (5)–(6) specify that target rather than assume the identification.

## First missed term of a naive projection

The distinction can be seen without a large perturbative calculation. Put \(t_r=\tanh(\pi r)\). Expanding the Bessel integrals and using

\[
\int_0^\infty\frac{\sin(rt)}{2\sinh(t/2)}dt=\frac\pi2t_r
\]

and its derivatives gives

\[
\Delta\widetilde\kappa_1
=-\frac{\pi g}{2}(t_r-t_s)
+\frac{\pi^3g^3}{2}\big[(t_r-t_r^3)-(t_s-t_s^3)\big]+O(g^5),
\]

\[
\Delta\kappa_2=\frac{\pi^2g^2}{4}(t_r^2-t_s^2)+O(g^4),
\qquad K_{11}=2\zeta_2g^2+O(g^4).
\]

Substitution in (3) produces

\[
\log G=\frac{\pi^2g^2}{2}(t_r-t_s)^2
+\frac{\pi^4g^4}{12}(t_r-t_s)^2
\left(15t_r^2+15t_s^2+18t_rt_s-16\right)+O(g^6).
\tag{7}
\]

This also reproduces the published coefficient, but the purpose of the calculation is to expose the operator mismatch. Replace \(R_o\) by the ordinary BES resolvent in (3), keeping exactly the same sources and normalization. The error is

\[
\log G-\log G_{\rm naive}
=-\frac{\pi^4g^4}{6}(t_r-t_s)^2+O(g^6).
\tag{8}
\]

The first differing term is therefore a rapidity-dependent interaction, not a constant normalization. It is caused by \((R_o)_{11}=1-4\zeta_2g^2+\cdots\) versus \(R_{11}=1-2\zeta_2g^2+\cdots\). It enters a form-factor sector beginning at \(g^2\) at order \(g^6\). A parity selection on an amplitude kernel cannot replace the sewing (2).

## Rapidity boundary and octagon datum

The quadratic form also gives a direct bridge between a boundary value of the terminal ansatz and the octagon anomalous dimension. For fixed mode index, the defining source integrals imply

\[
\lim_{r\to\pm\infty}\widetilde\kappa_n^r
=\mp\frac{\pi g}{2}\delta_{n1}
\quad(n\text{ odd}),
\qquad
\lim_{r\to\pm\infty}\kappa_n^r=c_n(g)
\quad(n\text{ even}),
\tag{9}
\]

where the even-mode limit is independent of the sign. To see this, write the rapidity-dependent integrand as \(J_n(2gt)/(2t\sinh(t/2))\) times a sine or cosine. For even \(n\ge2\) and odd \(n\ge3\), this kernel is integrable at zero and infinity, so the Riemann–Lebesgue lemma applies. At \(n=1\), subtract \(g e^{-t}/t\); the remainder is integrable, while the subtracted sine transform is \(g\arctan r\). This proves (9) on every finite mode truncation. At each fixed perturbative order only finitely many modes are needed, so it also proves the following identity coefficientwise in \(g\):

\[
\lim_{r\to+\infty,\ s\to-\infty}\log G(r,s)
=2\pi^2g^2(R_o)_{11}
=\frac{\pi^2}{2}\Gamma_o(g),
\qquad \Gamma_o(g):=4g^2(R_o)_{11}.
\tag{10}
\]

The same-sign limit, including a common large rapidity shift with fixed difference, gives \(G\to1\). A fixed-coupling statement for the untruncated operator additionally requires convergence permitting the mode limit to be exchanged; the formal perturbative result does not need that extra assumption.

The standard octagon resolvent evaluation is \(\Gamma_o(g)=2\pi^{-2}\log\cosh(2\pi g)\), in the conventions of [Basso–Dixon–Papathanasiou, equations (7) and (18)](https://arxiv.org/html/2001.05460). The closed null-octagon function is derived in [Belitsky–Korchemsky, equation (8)](https://arxiv.org/html/1907.13131v2). Thus (10), within the terminal ansatz, gives

\[
\boxed{G(+\infty,-\infty)=\cosh(2\pi g).}
\tag{11}
\]

In particular the logarithm starts as \(2\pi^2g^2-4\pi^4g^4/3+\cdots\), as follows directly by setting \(t_r=1,t_s=-1\) in (7). The appearance of the same octagon datum is now an explicit boundary identity rather than a statement that the two constructions happen to use similar kernels. It still concerns a rapidity boundary of the terminal ansatz and the hexagon **origin** kernel. The positive antipodal surface is not that origin limit, and no kinematic or contour identification between them is supplied.

## Scope and next test

The correlated OPE map is \(\widehat\tau=\tau+\sigma\), \(\widehat\sigma=\tau-\sigma\), \(\widehat\phi=0\). It transforms propagation exponents but does not act on the BES precision operator by itself. The exact result here is a candidate operator-level sewing target. The missing physical statement is that the amplitude's analytically continued, fully normalized spectral sum implements (5), or an equivalent transformation, while also realizing the symbol antipode.

The complementary [one-gluon contour calculation](amplitude-soft-kernel.md) shows exactly what a direct local residue accomplishes: the leading correlated \(T^2\) coefficient in that sector comes from one rapidity pole and is polynomial in \(\tau,\sigma\) at each loop. It supplies an all-order highest-log formula, but neither a uniform exclusion of higher twists nor the terminal sewing operation. The auxiliary Gaussian transform and the local rapidity residue are therefore distinct steps that a physical construction must connect.

Even establishing that statement in the two-scalar leading-power sector would leave other species, higher powers, multi-particle matrix contractions, and MPL closure to be controlled. The terminal CDD ansatz itself remains a physical input requiring justification beyond finite perturbative fits. No all-loop claim follows from the Gaussian algebra.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/ope-parity-sewing.py
```

The script checks the finite-block resolvent identity and phase symmetrization, derives (7) from the leading source components, and proves the mismatch (8). Its record is [ope-parity-sewing.json](ope-parity-sewing.json). The general block identities and positivity statement follow from the displayed algebra and Gram integral; they are not inferred from a two-mode numerical example.

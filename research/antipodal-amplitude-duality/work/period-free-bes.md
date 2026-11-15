# Period-free BES reduction

At maximal allowed iterated length, every nontrivial BES or octagon resolvent correction drops out of the specified first-power three-pair representation. The surviving scalar density has a closed bilinear Bessel form. On the pure scalar word module it becomes a commuting heat operator times an explicit formal prefactor. This is an all-order simplification of the source, rather than a fit to successive logarithmic towers.

The statement concerns the maximal length \(2L-1-k\) of \([v(\log v)^k]\mathcal W_3^{(L)}\), within the same terminal and contour assumptions as [first-power-conditional-closure.md](first-power-conditional-closure.md). It does not equate complete finite-coupling functions or prove the terminal ansatz physically complete. The surviving rapidity functions, including \(\pi\tanh(\pi r)\), must be retained.

## Filtration

The primary scalar kernel and source definitions are equations (27)–(33) of [arXiv:2112.10569v2](https://arxiv.org/abs/2112.10569v2), pinned locally in [paperIII.tex](source/arxiv-2112.10569v2/paperIII.tex). With \(i,j\ge1\),

\[
K_{ij}=2j(-1)^{ij+j}\int_0^\infty
\frac{J_i(2gt)J_j(2gt)}{t(e^t-1)}\,dt.
\]

Expanding both Bessel functions gives the exact coefficient formula

\[
K_{ij}=
2j(-1)^{ij+j}\sum_{a,b\ge0}
\frac{(-1)^{a+b}\Gamma(w)\zeta_w}
{a!(i+a)!\,b!(j+b)!}\,g^w,
\qquad w=i+j+2a+2b\ge2.
\tag{1}
\]

Every nonidentity term of \(R=(1+K)^{-1}\), and of the octagon resolvent \(R_o=(1+K+\Pi K\Pi)^{-1}\), therefore contains a positive-weight zeta value. At each fixed coupling order the Neumann series and mode sums are finite. No infinite-matrix convergence assumption is needed for (1).

The source-degree proof in the conditional closure theorem gives a length bound of one plus the total rapidity-multiplier degree. A factor \(\zeta_w\) consumes degree \(w\) without adding variable iterated length. Consequently a term containing a kernel coefficient of weight \(w\) has length at most

\[
2L-1-k-w\le2L-3-k.
\]

This remains true after products, exponentiation, energy insertions, momentum expansion, and admissible local contour residues: none of these operations divides by a source period, and the fixed-order degree bound applies to the complete coefficient. Thus at the specified maximal length one may replace

\[
\boxed{R\longmapsto1,\qquad R_o\longmapsto1.}
\tag{2}
\]

Positive-weight rapidity-independent source subtractions can be removed by the same reasoning. The leading digamma subtraction \(\psi(1)\) is kept as part of the normalized degree-one source. We use \(\doteq\) for equality in this filtered sense.

This does not say that every printed \(\pi\) can be set to zero. For example, \(\pi\tanh(\pi r)\) is a rapidity-dependent digamma difference and can generate one variable logarithm. The proof uses the polynomial polygamma source algebra with rational coefficients before reflection identities introduce thermal functions. The normalized Born density and Fourier measure are held fixed; their conventional \(\pi\) factors are not additional source periods.

## Source representative

Use the source convention of arXiv:2112.10569, in which

\[
\kappa_n(r)=-\int_0^\infty\frac{dt}{t}J_n(2gt)
\frac{e^{t/2}\cos(rt)-J_0(2gt)}{e^t-1},
\]

\[
\widetilde\kappa_n(r)=-\int_0^\infty\frac{dt}{t}J_n(2gt)
\frac{e^{t/2}\sin(rt)}{e^t-1}.
\]

Put

\[
h(r)=\frac{\psi(\tfrac12+ir)+\psi(\tfrac12-ir)-2\psi(1)}2,
\qquad d(r)=-\frac{\pi}{2}\tanh(\pi r).
\tag{3}
\]

For a formal differential variable \(D\), define

\[
M_n(D)=\frac{I_n(2gD)}D
=\sum_{a\ge0}\frac{g^{n+2a}D^{n+2a-1}}{a!(n+a)!}.
\tag{4}
\]

Since \(n\ge1\), (4) has no negative derivative power. The quotient is only notation for its regular formal series. Bessel expansion and polygamma reflection give, modulo the source constants described above,

\[
\eta_n(r):=
\begin{cases}
\widetilde\kappa_n(r),&n\text{ odd},\\
\kappa_n(r),&n\text{ even},
\end{cases}
\quad\doteq\quad
(-1)^{\lfloor(n-1)/2\rfloor}M_n(\partial_r)d(r),
\]

\[
\xi_n(r):=
\begin{cases}
\kappa_n(r),&n\text{ odd},\\
\widetilde\kappa_n(r),&n\text{ even},
\end{cases}
\quad\doteq\quad
(-1)^{\lfloor n/2\rfloor}M_n(\partial_r)h(r).
\tag{5}
\]

For instance, \(\eta_1=gd+g^3d''/2+\cdots\) and \(\eta_2=g^2d'/2+\cdots\). The mode signs square to one in every same-mode bilinear used below.

The rapidity-dependent elementary measure exponent has the representative

\[
I_\mu^\circ(r)
=2\sum_{m\ge1}\frac{g^{2m}}{(m!)^2}d^{(2m-1)}(r)
=2\frac{I_0(2g\partial_r)-1}{\partial_r}d(r).
\tag{6}
\]

The full elementary exponent differs from (6) only by its rapidity-independent positive-weight constants. The source representatives (5)–(6) can still contain constants when rewritten using thermal reflection. “Period-free” specifies their equivalence class at maximal length, not a claim that a chosen formula contains no \(\pi\) or zeta symbol.

## Scalar density assembly

The scalar direct pentagon and measure are given in appendix E of [arXiv:1306.2058v2](https://arxiv.org/abs/1306.2058v2), in [DataPaperv2.tex](source/arxiv-1306.2058v2/DataPaperv2.tex); the creation factor is fixed in [arXiv:1402.3307v1](https://arxiv.org/abs/1402.3307v1), label scalarCase in [2pt.tex](source/arxiv-1402.3307v1/2pt.tex). The terminal is the ansatz with label eq: scalar two-particle at finite coupling in arXiv:2112.10569.

Use Watson's relation to replace the creation-pentagon/terminal product by its symmetric density before comparing source conventions. The relative logarithm is one half the sum of the two measure logarithms, minus the symmetric direct-pentagon logarithm, plus \(\log G\). Its elementary terms combine to the sum of the two elementary measure exponents. The rapidity-difference Gamma factors cancel as well. After (2), the source bilinear is

\[
\begin{aligned}
U(g;r,s)\doteq{}&I_\mu(r)+I_\mu(s)\\
&+(\widetilde\kappa^r+\widetilde\kappa^s)^TQ
(\widetilde\kappa^r+\widetilde\kappa^s)
- (\kappa^r+\kappa^s)^TQ(\kappa^r+\kappa^s)
+\log G(r,s).
\end{aligned}
\tag{7}
\]

Here \(Q_{nn}=(-1)^{n+1}n\), and the Born density is unchanged:

\[
\rho_\phi=g^2\rho_{0,\phi}\,e^U,\qquad
\rho_{0,\phi}
=-\frac{12\pi^2}
{\cosh(\pi r)\cosh(\pi s)[(r-s)^2+1][(r-s)^2+4]}.
\]

For the terminal CDD ansatz, the quadratic-distance identity gives
\(\log G=2(\eta^r-\eta^s)^TDR_o(\eta^r-\eta^s)\).
After (2), define

\[
\mathcal B_g[f_1,f_2](r,s)
=\sum_{n\ge1}n\,[M_n(\partial_r)f_1(r)]\,
[M_n(\partial_s)f_2(s)].
\tag{8}
\]

Then the complete scalar source has the closed representative

\[
\boxed{\begin{aligned}
U^\circ={}&I_\mu^\circ(r)+I_\mu^\circ(s)
+3\mathcal B_g[d,d](r,r)+3\mathcal B_g[d,d](s,s)
-2\mathcal B_g[d,d](r,s)\\
&-\mathcal B_g[h,h](r,r)-\mathcal B_g[h,h](s,s)
-2\mathcal B_g[h,h](r,s).
\end{aligned}}
\tag{9}
\]

Diagonal evaluations in (8) mean that the two derivatives act on independent arguments first and those arguments are then identified. In particular, they are not derivatives of an already identified product.

The published scalar/gluon appendices use global and parity sign changes in their source conventions. Symmetrization removes the mixed \(f_1,f_2\) phase, and at \(R=1\) those signs cancel from each same-mode \(f_3,f_4\) bilinear. Equation (7) is deliberately stated in the filtered sense; no unnecessary equality of differently presented full resolvents is inferred.

The CDD factor alone is

\[
\log G^\circ
=2\mathcal B_g[d,d](r,r)+2\mathcal B_g[d,d](s,s)
-4\mathcal B_g[d,d](r,s).
\tag{10}
\]

## Closed Bessel kernel

The mode sum in (8) can be evaluated:

\[
\sum_{n\ge1}nI_n(x)I_n(y)
=\frac{xy}{2(x+y)}
[I_0(x)I_1(y)+I_1(x)I_0(y)].
\tag{11}
\]

For a short proof, use \(nI_n(x)=x[I_{n-1}(x)-I_{n+1}(x)]/2\). Dividing the two versions of the sum by \(x\) and \(y\), respectively, makes the shifted tails telescope. The remaining boundary terms are \(I_0(x)I_1(y)\) and \(I_1(x)I_0(y)\). At fixed degree this is a finite formal identity.

Consequently

\[
\boxed{
\mathcal B_g[f_1,f_2]
=\frac{g}{D_1+D_2}
[I_0(2gD_1)I_1(2gD_2)+I_1(2gD_1)I_0(2gD_2)]
f_1(r)f_2(s).
}
\tag{12}
\]

The numerator is divisible by \(D_1+D_2\) as a formal series; no nonlocal inverse derivative or new integration prescription is introduced. Equations (9) and (12) remove the infinite source-mode sum from the scalar maximal-length problem.

## Word realization

The one-sided polygamma word map is derived in [period-free-dispersion.md](period-free-dispersion.md), using the regularized Cauchy transform, and extends the [commuting hierarchy](ope-word-hierarchy.md). It gives

\[
h^{(m)}\longmapsto(-i)^m m!\mathsf L_m,\qquad
d^{(m)}\longmapsto
\frac{(-i)^{m+1}m!}{2}\operatorname{left}(X^{m+1}).
\tag{13}
\]

All \(\mathsf L_m\) commute and commute with left concatenation by \(X=B-U\). Define

\[
z_g(X)=gX\,C(-g^2X^2)
=\frac{\sqrt{1+4g^2X^2}-1}{2gX},
\qquad C(z)=\frac{1-\sqrt{1-4z}}{2z},
\]

\[
\mathsf L[f]=\sum_m f_m\mathsf L_m
\quad\text{for }f(X)=\sum_m f_mX^m,
\qquad
\mathsf H_n=\mathsf L[z_g(X)^n/X].
\tag{14}
\]

All quotients are regular series; \(z_g^n/X\) begins with \(g^nX^{n-1}\). Lagrange inversion,

\[
C(z)^n=\sum_{a\ge0}
\frac{n}{n+2a}\binom{n+2a}{a}z^a,
\]

converts (4) and (13) into

\[
M_nd\longmapsto\frac{i^{-n}}{2n}\operatorname{left}(z_g^n),
\qquad
M_nh\longmapsto\frac{i^{1-n}}n\mathsf H_n.
\tag{15}
\]

The elementary measure exponent is particularly short:

\[
I_\mu^\circ\longmapsto
\sum_{m\ge1}\frac{(-1)^m}{2m}\binom{2m}{m}g^{2m}X^{2m}
=\log(1-z_g^2).
\tag{16}
\]

Indeed \(gX=z_g/(1-z_g^2)\). For two independent copies, write \(z_i=z_g(X_i)\). The thermal bilinear and CDD operator become

\[
\mathcal B_g[d,d]\longmapsto-\frac14\log(1+z_1z_2),
\]

\[
\boxed{
G^\circ\longmapsto
\frac{1+z_1z_2}{\sqrt{(1+z_1^2)(1+z_2^2)}}.
}
\tag{17}
\]

The full relative density in (9) has the operator form

\[
\boxed{e^{U^\circ}\longmapsto
V_g(X_1,X_2)\exp\!\left[
-\sum_{n\ge1}\frac{(-1)^{n-1}}n
(\mathsf H_{n,1}+\mathsf H_{n,2})^2\right],}
\tag{18}
\]

\[
V_g=
\frac{(1-z_1^2)(1-z_2^2)\sqrt{1+z_1z_2}}
{[(1+z_1^2)(1+z_2^2)]^{3/4}}.
\tag{19}
\]

This is a commuting heat operator in the common one-body hierarchy times a formal left-concatenation prefactor. The fractional powers in (17)–(19) are formal series in commuting left operators on the two copies. They are not ordinary functions obtained by substituting logarithms for symbol letters.

The independent dispersion calculation gives

\[
\mathsf H_g^{\rm top}
=\mathsf L[C(-g^2X^2)],\qquad
\mathsf p_{\rm corr}^{\rm top}=-2ig\,\operatorname{left}z_g(X).
\tag{20}
\]

Thus the scalar two-leg integrand at arbitrary logarithmic degree is generated by applying (18), the energy evolution
\(\exp[t(\mathsf H_{g,1}+\mathsf H_{g,2})]\), and the momentum insertion
\(\exp[g\ell(z_1+z_2)]\) to the two unit seeds, before the same Born Green convolution. Here \(t=2g^2\log v\) for the physical leading-power propagation, and \(\ell=2\sigma\) is an external parameter until the bilocal sewing is performed. Ordinary multiplication by \(\ell\) must then be represented by shuffle, with the completion normalization retained. Collapsing the two variables before applying their operators would lose this distinction.

## Localized fusion and homogeneous pinch

The [localized fusion theorem](localized-free-fusion.md) proves that the complete normalized fermion and gluon densities are respectively the \(j=1,2\) restrictions of this same free-resolvent scalar source, under \(r=q+ij/2,\ s=q-ij/2\). The scalar source means reproduce the localized polygamma sources up to harmless parity and global signs. The remaining elementary exponent differences reproduce the exact Zhukowski prefactors of \(\mu_a/P_{a\bar a}\). This is a formal bulk identity; moving-pole contacts remain a separate operation.

There is a closed homogeneous source model at each pinch. At \(j=1-2\epsilon\), put

\[
a=q-i\epsilon,\qquad b=q+i\epsilon,\qquad
x_a=x(a),\quad x_b=x(b),\qquad
x(z)=\frac{z+\sqrt{z^2-4g^2}}2\sim z.
\]

The leading local scalar functions are

\[
h_a=\frac{i}{2a},\quad h_b=-\frac{i}{2b},\qquad
d_a=-\frac1{2a},\quad d_b=-\frac1{2b}.
\]

By Lagrange inversion in (4),
\(M_nd_a=(-1)^n(g/x_a)^n/(2n)\), and similarly for \(b\).
The signs \(h_a=-id_a,\ h_b=id_b\) reduce (9) to an algebraic factor. Including the homogeneous Born density gives

\[
\boxed{\rho_{\rm p}(q,\epsilon,g)=
\frac{4(x_ax_b-g^2)}
{(x_a^2-g^2)(x_b^2-g^2)}.}
\tag{21}
\]

The complete local momentum and normalized energy are

\[
\boxed{
P_{\rm p}=2(x_a+x_b),\qquad
H_{\rm p}=\frac i2\left(\frac1{x_a}-\frac1{x_b}\right)
=-\frac{\epsilon}{x_ax_b-g^2}.
}
\tag{22}
\]

Thus the local moment-generating integrand is
\(\rho_{\rm p}\exp[i\ell(x_a+x_b)+tH_{\rm p}]\).
Equations (21)–(22) retain the density, scalar CDD difference, momentum, and all higher energies together. At \(g=0\), they reduce to \(4/(q^2+\epsilon^2)\), total momentum \(4q\), and energy \(-\epsilon/(q^2+\epsilon^2)\), as required by the Born pinch. The two gluon clusters have the same local model up to their fixed density sign and external Fourier factor. Subleading analytic rapidity terms and explicit source periods lie below the maximal-length contact under the same homogeneity count used at NLL.

## Check and limitation

At order \(g^2\), (9) gives the [explicit NLL density](ff-nll-input.md) up to the rapidity-independent difference \(-2\pi^2/3\). At order \(g^4\), the full CDD exponent minus (10) is

\[
-\frac{\pi^4}{3}(t_r-t_s)^2
=-\frac{2\pi^2}{3}\,[g^2]\log G.
\tag{23}
\]

It has two fewer units of variable source degree. This explains why the nonzero BES-versus-octagon mismatch in [ope-parity-sewing.md](ope-parity-sewing.md) obstructs a full-function identification while disappearing at the maximal symbol considered here. The exact certificate also checks the maximal thermal degree of the published CDD expansion through \(g^6\).

The simplification does not remove every CDD ambiguity. An arbitrary new period-free rapidity-dependent factor outside the specified source algebra could change the maximal symbol. Nor does (18) by itself identify the BFKL spin sum or endpoint and contour transport at all logarithmic degrees. The localized density identification is supplied separately by the fusion theorem above. The [BFKL source relation](bfkl-terminal-sewing.md) still requires coherent sums across different spins.

The accompanying [dispersion](period-free-dispersion.md) and [measure](period-free-bfkl-measure.md) calculations give an independent closed free-resolvent BFKL representation. The measure contains this same Bessel bilinear kernel acting on \(E_{\rm LO}(r_1)E_{\rm LO}(r_2)\), while its rational source sum becomes an explicit Zhukowski prefactor. The [normal-ordered zero-mode identity](period-free-zero-mode.md) supplies an exact Lagrange-inversion check of the scalar word prefactor and momentum operation. Neither fact alone replaces the all-log spin-sum, endpoint, and physical contour arguments.

## Reproduction

Run the script with uv run research/antipodal-amplitude-duality/work/period-free-bes.py from the repository root.

The [exact record](period-free-bes.json) checks the Bessel telescoping identity through total degree twelve, the NLO source normalization, the maximal thermal degree of three published CDD coefficients, the elementary measure word series, and four thermal-mode word maps. The all-order claims follow from the degree filtration, exact source assembly, telescoping identity, and Lagrange inversion above.

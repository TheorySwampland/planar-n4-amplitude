# Period-free BFKL measure

The free-resolvent BFKL measure admits a closed all-order formal expression: a single bilinear Bessel operator acts on the leading eigenvalue, multiplied by an explicit algebraic Zhukowski factor. The spectral Jacobian is retained. Expanding at fixed DDP Fourier coordinate gives exactly the period-free NLL and NNLL impact factors, without using a form-factor coefficient.

This result uses the [period-free BES filtration](period-free-bes.md) and the [closed dispersion map](period-free-dispersion.md). It concerns formal perturbative coefficients at maximal iterated length. It is not a finite-coupling replacement for the full physical measure, and it does not choose the zero-spin contour.

## Source convention

The primary input is [Basso–Caron-Huot–Sever, arXiv:1407.3766v2, equations (59)–(64)](https://arxiv.org/html/1407.3766v2#A1.SS4). Put \(q=g^2\), \(c=|m|/2\), and

\[
x_\pm=x(r\pm ic),\qquad
x(z)=\frac{z+\sqrt{z^2-4q}}2,\qquad x(z)\sim z.
\]

The BCHS rapidity measure is

\[
\mu_m(r)=
\frac{q(x_+x_--q)}
{x_+x_-\sqrt{(x_+^2-q)(x_-^2-q)}}
\exp[A+2f_3-2f_4].
\tag{1}
\]

At the level considered here, the constant \(A\) has only positive-weight-period coefficients and is removed. The resolvent in the quadratic source exponent is the identity. With \(\mathbb Q_{jj}=(-1)^{j+1}j\), the exponent becomes

\[
S_g=4\sum_{j\ge1}(-1)^{j+1}j
(\widetilde\kappa_j^2-\kappa_j^2).
\tag{2}
\]

Every coefficient involves finitely many modes. The formulas below are therefore formal power-series identities and require no exchange of an unbounded mode sum with a physical spectral integral.

For \(c>0\), define the elementary and thermal transforms

\[
\begin{aligned}
L^c_j&=\int_0^\infty\frac{dt}{t}J_j(2gt)e^{-ct}\cos(rt),&
L^s_j&=\int_0^\infty\frac{dt}{t}J_j(2gt)e^{-ct}\sin(rt),\\
T^c_j&=\int_0^\infty\frac{dt}{t}J_j(2gt)\coth(t/2)e^{-ct}\cos(rt),&
T^s_j&=\int_0^\infty\frac{dt}{t}J_j(2gt)\coth(t/2)e^{-ct}\sin(rt).
\end{aligned}
\]

The parity factors in the primary sources give

\[
\begin{array}{c|cc}
 & j\ {\rm odd} & j\ {\rm even}\\ \hline
\kappa_j &-\tfrac12T^c_j+c_j&-\tfrac12L^c_j+c_j\\
\widetilde\kappa_j&+\tfrac12L^s_j&-\tfrac12T^s_j
\end{array}
\tag{3}
\]

where \(c_j=\int J_j(2gt)J_0(2gt)\,dt/[t(e^t-1)]\). Its positive-weight constants are removed; the leading \(j=1\) subtraction is kept in the combination defining the digamma difference. Thus no divergent integral in (3) is assigned a separate unregulated value.

## Reduction to two fields

Use the leading BFKL eigenvalue and an elementary rational field,

\[
E(r,c)=\psi(1+c+ir)+\psi(1+c-ir)-2\psi(1)
-\frac{c}{r^2+c^2},\qquad
W(r,c)=\frac{r}{r^2+c^2}=-iV.
\tag{4}
\]

Let

\[
\mathcal O_j
=\partial_r^{j-1}
\sum_{a\ge0}\frac{q^a\partial_r^{2a}}{a!(j+a)!}
=\frac{I_j(2g\partial_r)}{g^j\partial_r}.
\tag{5}
\]

The last expression is a regular formal series since \(I_j(2g\partial_r)\) starts with \(\partial_r^j\). Expanding the Bessel functions in (3), and using the derivative relation between sine and cosine transforms, gives

\[
\begin{array}{c|cc}
 &j=2\ell+1&j=2\ell\\ \hline
\kappa_j&(-1)^\ell\,g^j\mathcal O_jE/2
&(-1)^\ell\,g^j\mathcal O_jW/2\\
\widetilde\kappa_j&(-1)^\ell\,g^j\mathcal O_jW/2
&(-1)^\ell\,g^j\mathcal O_jE/2
\end{array}
\quad\text{modulo explicit periods}.
\tag{6}
\]

The signs in (6) drop out of the squares, and the parity sign in (2) interchanges the two fields at even mode number. Consequently every mode contributes with the same order:

\[
\boxed{S_g=
\sum_{j\ge1}j q^j
\left[(\mathcal O_jW)^2-(\mathcal O_jE)^2\right].}
\tag{7}
\]

For example,

\[
S_g=q(W^2-E^2)
+q^2\left[WW''+\frac12(W')^2-EE''-\frac12(E')^2\right]+O(q^3).
\tag{8}
\]

The rational term in \(E\) is essential here. Replacing \(E\) by its digamma part would change both the measure and its fixed-coordinate normalization.

## Closed bilinear kernel

Introduce commuting derivatives \(D_1,D_2\) acting on two independent source rapidities. The Bessel recurrence
\(jI_j(z)=z[I_{j-1}(z)-I_{j+1}(z)]/2\)
telescopes to

\[
\sum_{j\ge1}jI_j(x)I_j(y)
=\frac{xy}{2(x+y)}
\bigl[I_0(x)I_1(y)+I_1(x)I_0(y)\bigr].
\tag{9}
\]

Since \(q^j\mathcal O_j(D_1)\mathcal O_j(D_2)
=I_j(2gD_1)I_j(2gD_2)/(D_1D_2)\), define

\[
\boxed{\mathcal K_g(D_1,D_2)=
\frac{g}{D_1+D_2}
\left[I_0(2gD_1)I_1(2gD_2)
+I_1(2gD_1)I_0(2gD_2)\right].}
\tag{10}
\]

The numerator is divisible by \(D_1+D_2\) at every order, so (10) introduces no antiderivative or boundary choice. Then

\[
\boxed{S_g=
\left.\mathcal K_g(\partial_{r_1},\partial_{r_2})
\left[W(r_1)W(r_2)-E(r_1)E(r_2)\right]\right|_{r_1=r_2=r}.}
\tag{11}
\]

The first terms of the kernel are

\[
\mathcal K_g
=q+\frac{q^2}{2}(D_1^2+D_1D_2+D_2^2)
+\frac{q^3}{12}
(D_1^4+2D_1^3D_2+4D_1^2D_2^2+2D_1D_2^3+D_2^4)
+O(q^4).
\]

Equation (10) sums the whole diagonal source quadratic form into two products of modified Bessel operators.

## Algebraic rational part

The \(W\)-part of (11) can be summed in elementary functions. For
\(\alpha=ig/x_+\), \(\beta=-ig/x_-\), the Laplace transform is

\[
\int_0^\infty\frac{dt}{t}J_j(2gt)e^{-zt}
=\frac1j\left(\frac{\sqrt{z^2+4q}-z}{2g}\right)^j.
\]

The two complex shifts therefore give
\(L^c_j=(\alpha^j+\beta^j)/(2j)\) and
\(L^s_j=(\alpha^j-\beta^j)/(2ij)\).
Substitution in the elementary part of (2) gives

\[
S_W=\frac14\sum_{j\ge1}
\frac{(-1)^j(\alpha^{2j}+\beta^{2j})+2(\alpha\beta)^j}{j}.
\]

The geometric logarithm sum proves

\[
\boxed{S_W
=-\frac14\log\left[\left(1-\frac q{x_+^2}\right)
\left(1-\frac q{x_-^2}\right)\right]
-\frac12\log\left(1-\frac q{x_+x_-}\right).}
\tag{12}
\]

Write

\[
p=x_+x_-,\qquad
R=\left(1-\frac q{x_+^2}\right)\left(1-\frac q{x_-^2}\right),\qquad
\mathcal E_g=
\left.\mathcal K_g(\partial_{r_1},\partial_{r_2})
E(r_1)E(r_2)\right|_{r_1=r_2=r}.
\]

Combining (12) with the original algebraic prefactor in (1) gives the promised closed measure:

\[
\boxed{\mu_m^{\rm free}(r)=
\frac q p\left(1-\frac q p\right)^{1/2}R^{-3/4}
e^{-\mathcal E_g(r)}.}
\tag{13}
\]

Branches are fixed by the expansion from \(q=0\). Although (13) is compact, its intended meaning remains coefficientwise after period projection.

## Fourier-coordinate Jacobian

The [dispersion calculation](period-free-dispersion.md) gives

\[
\nu=\nu_{\rm DDP}(r,c)=\frac{x_++x_-}2,\qquad
\nu'=\frac12\left[
\left(1-\frac q{x_+^2}\right)^{-1}
+\left(1-\frac q{x_-^2}\right)^{-1}\right].
\tag{14}
\]

The normalization bridge to DDP is

\[
\mu_m(r)\,dr=q\,\frac{\Phi_{\rm Reg}(\nu,m)}{\nu^2+c^2}\,d\nu.
\]

Hence the closed impact factor is

\[
\boxed{\Phi^{\rm free}_{\rm Reg}(\nu,m)
=\left.
\frac{\nu(r)^2+c^2}{p(r)\nu'(r)}
\left(1-\frac q{p(r)}\right)^{1/2}R(r)^{-3/4}
e^{-\mathcal E_g(r)}
\right|_{r=r(\nu)}.}
\tag{15}
\]

The inverse \(r(\nu)\) is a well-defined formal series, with the branch \(r=\nu+O(q)\). Dropping \(\nu'\), or evaluating the source at \(r=\nu\) before expanding, changes the NLL result already.

For a transparent check, put \(d=\nu^2+c^2\). The logarithm of the algebraic factor in (15) is

\[
-\frac{3qc^2}{d^2}
+\frac{5q^2c^2(c^2-\nu^2)}{d^4}+O(q^3).
\tag{16}
\]

Using \(r=\nu-qf_1(\nu)+O(q^2)\), \(f_1=-\nu/d\), the exponent becomes

\[
\mathcal E_g(r(\nu))
=qE^2+q^2\left[EE''+\frac12(E')^2-2f_1EE'\right]+O(q^3).
\tag{17}
\]

With the physical coupling \(a=2q\), write
\(\Phi=1+a\Phi_1+a^2\Phi_2+\cdots\).
Equations (16)–(17) give exactly

\[
\boxed{\Phi_1=-\frac12E^2-\frac38N^2,}
\]

\[
\boxed{\Phi_2=
\frac12\Phi_1^2-E_1E+\frac18(DE)^2
+\frac5{64}N^2(N^2+4V^2),}
\tag{18}
\]

where \(D=-i\partial_\nu\), \(V=i\nu/d\), \(N=2c/d\), and
\(E_1=-D^2E/4+VDE/2\).
These are the known period-free NLL/NNLL coefficients in the same convention as the [NLL word generator](bfkl-nll-symbol-generator.md). The calculation derives them from the closed source and Jacobian; no fixed-order coefficient is used to determine (10) or (13).

## Zero-spin chart and scope

At \(c=0\), on the formal outer chart, \(x_+=x_-=\nu\). Therefore

\[
p=\nu^2,\qquad R=(1-q/\nu^2)^2,\qquad
\nu'=(1-q/\nu^2)^{-1}.
\]

The entire algebraic factor in (15) is identically one:

\[
\Phi^{\rm free}_{\rm Reg}(\nu,0)=e^{-\mathcal E_g(r(\nu))}.
\tag{19}
\]

The local Taylor coefficients of \(E(r,0)\) at \(r=0\) are positive-weight zeta values. Equation (19) is thus consistent with the absence of an extra period-free local zero-mode contribution. It is not a proof of the finite-coupling contour conversion: BCHS uses a displaced contour and DDP a half residue with an explicit cosine term. The prescribed continuation through the shrinking cut remains necessary.

The result supplies a complete formal period-free measure and energy representation for comparing the two sides at first power. It does not perform the Fourier–Mellin sum, prove antipodal reversal, or establish physical form-factor terminal completeness. Those are separate transformations of the closed input obtained here.

## Reproduction

Run the script with uv run research/antipodal-amplitude-duality/work/period-free-bfkl-measure.py from the repository root.

The [certificate](period-free-bfkl-measure.json) checks the bilinear kernel through six coupling orders, the elementary source logarithm through eight modes, the exact NLL/NNLL impact-factor normalization, and the zero-spin algebraic cancellation. The all-order statement is proved by the Bessel recurrence and geometric resummation, not extrapolated from those finite checks.

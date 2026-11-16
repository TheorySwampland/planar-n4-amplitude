# Uniform bound-pair evolution

The complete positive-charge Born gluon-bound-pair tower admits an exact charge resummation and a closed two-variable energy evolution. Put \(q=T^2\), \(A=e^{2\sigma}\), and

\[
G_k(q,A)=\sum_{a\ge1}q^a\mathcal B_{a,k}(A),\qquad
\mathcal B_{a,k}(A)=\int_{\mathbb R}\frac{dr}{2\pi}\rho_a(r)A^{2ir}e_a(r)^k,
\]

\[
\rho_a(r)=\frac{(-1)^a[\Gamma(a/2+ir)\Gamma(a/2-ir)]^2}{\Gamma(a)\Gamma(a+1)},\qquad
e_a(r)=\psi(1+a/2+ir)+\psi(1+a/2-ir)-2\psi(1).
\tag{1}
\]

The result is

\[
\boxed{G_0(q,A)=\log^2A-
\operatorname{arcosh}^2\!\left(\frac{A+A^{-1}+q}{2}\right),
\qquad G_k=\mathbb H^kG_0.}
\tag{2}
\]

The operator \(\mathbb H\) is rational and becomes a sum of two commuting one-coordinate operators after the change \(x=qA\), \(y=q/A\). The charge sum has therefore been removed without replacing the charge-dependent anomalous energy by a guessed common eigenvalue. This is a conditional bound-pair result: it assumes the localized terminal \(F_{F_a\bar F_a}=2\pi\delta/\mu_a\), as explained in [bound-pair-leading-log.md](bound-pair-leading-log.md). It includes no small-fermion descendants or general multiparticle states.

## Charge-resummed spectral density

The original rapidity can be retained throughout the resummation. Splitting the positive charges into odd and even sectors gives

\[
\begin{aligned}
\mathcal R(q,r)&:=\sum_{a\ge1}q^a\rho_a(r)\\
&=q\rho_1(r)\,{}_4F_3\!\left(
\begin{matrix}\frac12+ir,\frac12+ir,\frac12-ir,\frac12-ir\\
\frac12,1,\frac32\end{matrix};\frac{q^2}{16}\right)\\
&\quad+q^2\rho_2(r)\,{}_4F_3\!\left(
\begin{matrix}1+ir,1+ir,1-ir,1-ir\\
\frac32,\frac32,2\end{matrix};\frac{q^2}{16}\right),
\end{aligned}
\tag{3}
\]

where \(\rho_1=-\pi^2\operatorname{sech}^2\pi r\) and \(\rho_2=\pi^2r^2/(2\sinh^2\pi r)\). This follows from Gamma recurrence and duplication, not from fitting low charges. For example,

\[
\frac{\rho_{2m+3}}{\rho_{2m+1}}
=\frac{[(m+1/2)^2+r^2]^2}
{16(m+1/2)(m+1)^2(m+3/2)},
\]

\[
\frac{\rho_{2m+4}}{\rho_{2m+2}}
=\frac{[(m+1)^2+r^2]^2}
{16(m+1)(m+3/2)^2(m+2)}.
\tag{4}
\]

These are exactly the coefficient ratios of the two hypergeometric series in (3). The common convergence disk is \(|q|<4\). Formula (3) is a useful rapidity-level generating function; multiplying it by a single fixed-spin energy would be wrong, because \(e_a\) depends on the charge.

The [independent beta/Fourier derivation](all-twist-born-bound-seed.md) resums its Fourier transform more simply:

\[
G_0(q,A)=-\int_0^\infty\frac{dz}{z}
\log\left[1+\frac{qz}{(z+A)(z+A^{-1})}\right].
\tag{5}
\]

Factoring the quadratic numerator yields (2). The same note proves

\[
\int_{\mathbb R}\frac{dr}{2\pi}|\rho_a(r)|
=\frac{\Gamma(a)^2}{a\Gamma(2a)}
\sim\frac{2\sqrt\pi}{4^a a^{3/2}},
\tag{6}
\]

which justifies the charge/Fourier exchange on compact subsets of \(|q|<4\). Fixed powers of the energy grow only logarithmically in charge and rapidity, so every fixed moment has the same safe convergence disk. An explicit sufficient polynomial domination follows from Gamma recurrence and the first Barnes lemma:

\[
\int\frac{dr}{2\pi}|\rho_a(r)|\,r^{2m}
\le\frac{\Gamma(a)^2}{a\Gamma(2a)}
\frac{(a)_{2m}(a)_m^2}{(2a)_{2m}},\qquad m\ge0.
\]

The extra ratio grows polynomially in \(a\) for fixed \(m\), and dominates any fixed power of the logarithmic energy after enlarging \(m\). No infinite moment expansion needs to be exchanged with the integral. Positive \(q\) outside this disk can be reached for the seed by (5), but convergence of the original charge/Fourier expansion there is not inferred from that continuation.

## Closed scaling operator

The fixed-charge Hamiltonian is already normalized by its exact spectral eigenvalue:

\[
\mathcal J_{1+a/2}P(A)
=4\int_0^1\frac{z\,dz}{1-z^2}
\left[P(A)-\frac{z^a}{2}\{P(Az)+P(A/z)\}\right].
\]

Multiplying by \(q^a\) and summing gives the uniform operator

\[
\boxed{\mathbb HF(q,A)=4\int_0^1\frac{z\,dz}{1-z^2}
\left[F(q,A)-\frac{F(qz,Az)+F(qz,A/z)}2\right].}
\tag{7}
\]

The endpoint subtraction remains combined. At \(z=1\), its numerator vanishes, and the small-\(z\) endpoint is inherited from the physical spectral expression. Equation (7), together with the fixed-charge spectral action, proves \(G_{k+1}=\mathbb HG_k\) coefficientwise in the charge and at every finite energy moment. In the safe convergence disk it is also a convergent resummed representation.

Set

\[
x=qA,\qquad y=q/A,\qquad F(q,A)=\widehat F(x,y).
\tag{8}
\]

The two shifted terms in (7) become \(\widehat F(xz^2,y)\) and \(\widehat F(x,yz^2)\). With \(v=z^2\),

\[
\boxed{\widehat{\mathbb H}=\mathbb H_x+\mathbb H_y,\qquad
\mathbb H_xF(x,y)=\int_0^x\frac{F(x,y)-F(s,y)}{x-s}\,ds,}
\tag{9}
\]

and \(\mathbb H_y\) is the corresponding second-coordinate operator. They commute because they act on independent variables with independent endpoint subtractions. Thus

\[
\boxed{G_k=(\mathbb H_x+\mathbb H_y)^kG_0
=\sum_{j=0}^k\binom kj\mathbb H_x^j\mathbb H_y^{k-j}G_0.}
\tag{10}
\]

The charge and rapidity content of this lift is explicit:

\[
q^aA^{2ir}=x^{a/2+ir}y^{a/2-ir},
\]

\[
\mathbb H_x[x^\nu y^\mu]=[\psi(1+\nu)-\psi(1)]x^\nu y^\mu.
\tag{11}
\]

Adding the two eigenvalues gives exactly \(e_a(r)\) in (1). No averaging over the spin \(1+a/2\), truncation of the charge sum, or loss of the mean rapidity is involved.

## Rational seed lift

The resummed seed contains

\[
\Delta_{x,y}=(x+y+xy)^2-4xy.
\tag{12}
\]

The apparent quartic obtained by inserting \(qz,Az\) in the original \((q,A)\) seed is not an elliptic obstruction: \(v=z^2\) makes it a quadratic in the integration variable. More strongly, use the rational lift derived in [all-twist-born-bound-seed.md](all-twist-born-bound-seed.md):

\[
\boxed{x=-(1-r)(1-s),\qquad y=\frac{x}{rs},\qquad
G_0=\log r\log s.}
\tag{13}
\]

The letters \(r,s\) here are coordinate variables, not the spectral rapidity of (1). Their relation to the quadratic root is

\[
r,s=\frac{x+y+xy\pm\sqrt{\Delta_{x,y}}}{2y}.
\]

Both integrations in (9) then follow rational curves. At fixed \(y\),

\[
s=\frac{r-1}{(1+y)r-1},
\]

while at fixed \(x\),

\[
s=1+\frac{x}{1-r}.
\tag{14}
\]

This is a concrete rational-coordinate starting point for an all-moment hyperlogarithmic analysis. It does not, by itself, prove that repeated alternation of the two operators preserves a finite linearly reducible divisor arrangement. Establishing that induction, or identifying a genuine obstruction, is separate from the exact resummation and evolution proved here. In particular, neither the \({}_4F_3\) notation in (3) nor the temporary quartic square root before \(z^2\) substitution proves a non-MPL period.

## Relation to homogeneous sewing

For each fixed \(a\), the common scalar homogeneous kernel at shift \(j=a+1\) has energy \(e_a\). The density \(\rho_a\) is a finite polynomial in spectral rapidity squared times its thermal density. Hence that charge can be represented by a finite polynomial in \(-D_A^2/4\) acting on the \(j=a+1\) homogeneous convolution, with its physical contour correction. The \(a=2\) case is explicit in [next-power-bound-kernel.md](next-power-bound-kernel.md).

The degree of this differential polynomial grows without bound with \(a\). In addition, the coordinate kernel grows as \(\cosh((a+1)y_{\rm rel})\) before its meromorphic finite part is taken. A charge sum of these kernels is not uniformly convergent on the unbounded relative-coordinate line for any nonzero \(q\). Continuing to larger integer \(j\) also encounters additional pole clusters. Thus simply replacing the charge sum by a geometric coordinate kernel while ignoring the finite-part contours is unjustified.

Equations (2), (7), and (9) avoid that obstruction by summing the physical spectral seed first, then applying its exact uniform energy operator. They furnish a closed rational integration scheme rather than an unbounded formal sum of differential operators. A finite rational homogeneous kernel for the complete physical tower has not been established here, and none is needed for the displayed resummed representation.

## Descendant limitation

In the bound-only tower the exponent of \(q\) is the charge \(a\), which is why the scaling \(q\mapsto qz\) in (7) reproduces \(z^a\). If \(n\) small-fermion pairs are attached, the physical twist becomes \(q^{a+n}\), while their Born anomalous energy still depends on the large bound-state charge \(a\). Applying (7) directly after this identification would produce the wrong spin \(1+(a+n)/2\).

The correct extension must retain separate charge and attachment variables, for example

\[
\mathcal G(c,h,A)=\sum_{a,n}c^a h^n\mathcal B_{a,n}(A),
\qquad \mathcal G_{\rm physical}(q,A)=\mathcal G(q,q,A).
\tag{15}
\]

The charge Hamiltonian scales \(c\mapsto cz\) while keeping \(h\) fixed, or uses the commuting coordinates \(x=cA\), \(y=c/A\) at fixed \(h\). The physical diagonal \(c=h=q\) is taken only after evolution. Additional independent large rapidities require their own lift as well. This note supplies the complete bound-only tower, not a replacement for the descendant residue series or its contracted matrix part.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/all-twist-born-bound.py
```

The script checks the general symbolic charge ratios underlying (3), the exact coordinate scaling and Jacobian in (9), and the charge/rapidity Euler eigenvalues. Seed integration and convergence certificates are maintained separately in [all-twist-born-bound-seed.json](all-twist-born-bound-seed.json); they are not repeated as finite-twist tests here.

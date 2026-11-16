# Rate-three homogeneous kernel

The charge-two gluon bound-pair channel is a second total-coordinate derivative of the scalar-unit convolution continued to relative rate three. Its exact spectral normalization is

\[
\boxed{\mathcal B_{2,k}(A)=-\frac1{32}D_A^2 I_{3,k}^{\mathrm{straight}}(A),
\qquad D_A=A\partial_A.}
\tag{1}
\]

The meromorphically continued coordinate integral gives a different representative until its contour correction has been included. This note derives the common unit kernel and its rational residues; it does not compute that correction.

## Spectral identity

Use the scalar unit evolution and its relative convolution from [born-pinch-counterterm.md](born-pinch-counterterm.md):

\[
I_j(t,\sigma)=\int_{\mathbb R}dy\,\cosh(jy)
F_t(\sigma+y/2)F_t(\sigma-y/2),
\]

\[
\mu_j(r)=\frac{4\pi^2}{\cosh\pi(r+ij/2)\cosh\pi(r-ij/2)},\qquad
e_j(r)=\frac{\gamma_{1/2}(r+ij/2)+\gamma_{1/2}(r-ij/2)}4.
\tag{2}
\]

The coordinate and straight spectral integrals agree for \(|\Re j|<1\); continuation beyond that strip must retain the deformed contour. At \(j=3\),

\[
\boxed{\mu_3(r)=4\pi^2\operatorname{csch}^2\pi r,
\qquad e_3(r)=\frac12\gamma_2(r).}
\tag{3}
\]

For the energy relation, digamma recurrence gives

\[
\psi(2\pm ir)-\psi(-1\pm ir)
=\frac1{\pm ir-1}+\frac1{\pm ir}+\frac1{\pm ir+1}.
\]

The sum over both signs vanishes, proving (3) as a meromorphic identity. The apparent separate poles at \(r=0\) cancel in the energy sum.

The independently normalized bound-pair density in [bound-pair-leading-log.md](bound-pair-leading-log.md) satisfies

\[
\rho_2(r)=\frac{\pi^2r^2}{2\sinh^2\pi r}
=\frac{r^2}{8}\mu_3(r).
\tag{4}
\]

Since \(D_A^2 A^{2ir}=-4r^2A^{2ir}\), (4) proves (1) at every fixed moment. Thus the homogeneous mode coefficient is the operator \(-D_A^2/32\), not a constant multiplying \(\cosh3y\).

The straight \(I_{3,k}\) integrand has only a double pole at real \(r=0\), because \(e_3\) is regular there. Its finite-part/contact ambiguity is a constant plus a term linear in \(\log A\), and \(D_A^2\) annihilates both. Consequently (1) defines the ordinary convergent physical bound-pair integral independently of that zero-rapidity extension. This does not remove the separate continuation contacts from shifted poles encountered when moving \(j\) from the original strip to three.

## Common unit kernel

Set \(x=e^{-|y|}\),

\[
p=\frac{x}{A+x},\qquad q=\frac1{1+Ax},\qquad
U_t(A,x)=a_t(p)a_t(q),
\]

where \(F_t(\sigma)=\operatorname{sech}\sigma\,a_t((1+e^{2\sigma})^{-1})\) at highest iterated length. The coordinate rate-three kernel is

\[
I_3^{\mathrm{coord}}(t,A)
=\operatorname{FP}\int_0^1R_3(A,x)U_t(A,x)\,dx,
\qquad
\boxed{R_3=\frac{4(x^3+x^{-3})}{(x+A)(x+A^{-1})}.}
\tag{5}
\]

This normalization agrees with the established rate-one and rate-two representatives: \(\tfrac12 I_1\) gives the localized fermion kernel and \(-\tfrac14 I_2\) gives the localized gluon kernel.

At moment \(k\), the product \(U_t\) has length \(k\), and one integration can raise it to \(k+1\). A coordinate derivative of the pure product lowers its length, so only derivatives acting on the rational kernel survive in the length-\(k+1\) grade. Thus the bound-pair coordinate representative is obtained from

\[
K_2(A,x)=-\frac1{32}D_A^2R_3(A,x).
\tag{6}
\]

Only simple poles in \(x\) contribute to the next length. Introduce

\[
c_3(A)=\frac{4(A^6+1)}{A^2(A^2-1)}.
\]

The simple-pole part before differentiation is

\[
[R_3]_{\mathrm{simple}}
=\frac{4(A^2+1+A^{-2})}{x}
+c_3(A)\left[\frac1{x+A}-\frac1{x+A^{-1}}\right].
\tag{7}
\]

Differentiating the locations of moving poles raises their order, so the simple-pole residues after \(D_A^2\) are just derivatives of the residues in (7). Define

\[
\begin{aligned}
k_0(A)&=-\frac{A^4+1}{2A^2},\\
k_+(A)&=-\frac{(A^2+1)(A^8-4A^6+8A^4-4A^2+1)}{2A^2(A^2-1)^3}
=-\frac1{32}D_A^2c_3(A).
\end{aligned}
\]

Then

\[
\boxed{[K_2]_{\mathrm{simple}}
=\frac{k_0(A)}x
+k_+(A)\left[\frac1{x+A}-\frac1{x+A^{-1}}\right].}
\tag{8}
\]

The discarded remainder has zero residue at all finite poles \(0,-A,-A^{-1}\). Polynomial and higher-pole integrals have length at most \(k\) after integration by parts, with the common endpoint finite part retained. Equations (5)–(8) therefore supply the exact rational kernel needed to combine this channel with the scalar and attachment channels at maximal length.

## Scope and reproduction

The coordinate representative in (6) must still be converted to the physical straight spectral contour at \(j=3\). In particular, the real-zero contact killed by \(D_A^2\) must not be confused with shifted-pole continuation terms proportional to nonconstant rational powers of \(A\), which can survive that derivative. No pinch coefficient is asserted here.

```sh
uv run research/antipodal-amplitude-duality/work/rate-three-homogeneous-kernel.py
```

The [certificate](rate-three-homogeneous-kernel.json) checks the energy recurrence remainder, density trigonometric reduction, the simple-pole residues before and after differentiation, and the vanishing residues of the discarded remainder. The normalization follows from the existing independently sourced bound-pair density; it is not fitted to a higher-power sewing target.

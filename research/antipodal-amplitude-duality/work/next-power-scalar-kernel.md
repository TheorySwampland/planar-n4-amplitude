# Next-power scalar sewing kernel

The four twist-four Born channels reduce at maximal iterated length to the **same bilocal sewing primitive** as the first collinear power. The exact bulk identity is

\[
\boxed{R_4(A,x)=-2M(A)
\left[\frac1x-\frac1{x+A}-\frac1{x+A^{-1}}\right]
+\partial_xK(A,x),}
\tag{1}
\]

\[
\boxed{M(A)=\frac{A^2+A^{-2}+4A+2}{4}.}
\tag{2}
\]

Here \(R_4\) is the common coordinate kernel after all external derivatives have acted on its rational prefactors. Terms in which an external derivative acts on the pure unit propagators have lower iterated length. The scalar sign in (1) is the explicitly calibrated sign of [next-twist-normalization.md](next-twist-normalization.md). Equation (1) is an exact rational identity, independent of any predicted pinch coefficient. It does not identify the coordinate finite part with the physical spectral prescription; endpoint and pinch cancellation remain separate.

## Common unit orbit

Set \(A=e^{2\sigma}\), \(D=A\partial_A\), and

\[
\Delta=(x+A)(x+A^{-1}),\qquad
p=\frac{x}{A+x},\qquad q=\frac1{1+Ax}.
\]

Let \(a_t(z)\) be the established scalar unit propagator. At order \(t^k/k!\), its bilocal product

\[
U_t(A,x)=a_t(p)a_t(q)
\tag{3}
\]

has maximal iterated length \(k\). The scalar Born relative kernel and the extra relative denominator \((r-s)^2+9\) have the exact coordinate representatives

\[
R_\phi=\frac{-4x+2x^2}{\Delta},\qquad
R_{\phi,9}=\frac{-x/2+2x^2/5-x^3/10}{\Delta}.
\tag{4}
\]

The second equation follows from

\[
\frac{-12}{(d^2+1)(d^2+4)(d^2+9)}
=-\frac1{2(d^2+1)}+\frac4{5(d^2+4)}-\frac3{10(d^2+9)}.
\]

Each elementary relative rate \(n\) supplies \(x^n/(n\Delta)\), fixing all coefficients in (4).

The existing coordinate finite-part representatives of the localized Born pairs are

\[
R_\psi=\frac{2(x+x^{-1})}{\Delta},\qquad
R_F=-\frac{x^2+x^{-2}}{\Delta}.
\tag{5}
\]

The charge-two bound pair requires the rate-three homogeneous scalar mode. The independently derived [rate-three normalization](rate-three-homogeneous-kernel.md) gives

\[
\mu_3(r)=4\pi^2\operatorname{csch}^2\pi r,
\qquad e_3(r)=\frac{\gamma_2(r)}2,
\qquad \rho_2(r)=\frac{r^2}{8}\mu_3(r).
\]

Consequently its coordinate representative is \(-D^2/32\) applied to the continued \(\cosh3y\) convolution, whose rational kernel is

\[
R_3=\frac{4(x^3+x^{-3})}{\Delta}.
\tag{6}
\]

This representation must still be corrected by the difference between the continued coordinate contour and the physical straight rapidity contour. No new terminal normalization is assumed in deriving (6).

## External derivative at highest length

The normalized density relations imply the channel operations

\[
\begin{aligned}
\mathcal C_{\phi,k}&=-\left(\frac12+D\right)\mathcal B_{\phi,k}
-\frac52D^2\mathcal B_{\phi,9,k},\\
\mathcal C_{\psi f,k}&=\left(-\frac5{16}D^2-D-\frac12\right)\mathcal B_{\psi,k},\\
\mathcal C_{Ff,k}&=-\frac12(D+1)^2\mathcal B_{F,k},\\
\mathcal C_{2,k}&=-\frac1{32}D^2I_{3,k}^{\rm straight}.
\end{aligned}
\tag{7}
\]

The first relation uses the scalar sign fixed in the aggregate benchmark. The first three derivative relations hold at every moment because total coordinate translations commute with the corresponding spectral energy multiplication. The last one is the exact bound-pair relation to the straight-contour rate-three moment.

For a pure length-\(k\) term \(U_k\), \(D U_k\) has rational prefactors and length at most \(k-1\). A second derivative still has length at most \(k-1\), even when it acts on the rational prefactors produced by the first. A subsequent rational integration raises length by at most one. Thus, at target length \(k+1\), every derivative in (7) acts only on the rational kernel. Define

\[
\begin{aligned}
R_{4,\phi}&=-\left(\frac12+D\right)R_\phi-\frac52D^2R_{\phi,9},\\
R_{4,\psi}&=\left(-\frac5{16}D^2-D-\frac12\right)R_\psi,\\
R_{4,F}&=-\frac12(D+1)^2R_F,\\
R_{4,2}&=-\frac1{32}D^2R_3,
\qquad R_4=R_{4,\phi}+R_{4,\psi}+R_{4,F}+R_{4,2}.
\end{aligned}
\tag{8}
\]

All kernels in (8) multiply the same \(U_t\) in (3). This is the needed common bilocal representation; no separate marked unit propagator is introduced.

## Scalar residue and cancellation

The two simple residues of the undifferentiated scalar kernels are

\[
\begin{aligned}
c_{\phi,+}&=-\frac{2A^2(A+2)}{A^2-1},&
c_{\phi,-}&=\frac{2(2A+1)}{A(A^2-1)},\\
c_{9,+}&=-\frac{A^2(A^2+4A+5)}{10(A^2-1)},&
c_{9,-}&=\frac{5A^2+4A+1}{10A^2(A^2-1)}.
\end{aligned}
\tag{9}
\]

The subscripts \(+,-\) refer respectively to the poles \(x=-A,-A^{-1}\). Differentiating the moving pole locations produces only higher poles. Therefore their simple residues after applying (8) are exactly the same external differential operations applied to (9). They simplify to

\[
\boxed{\operatorname{Res}_{-A}R_{4,\phi}=2M+J,\qquad
\operatorname{Res}_{-A^{-1}}R_{4,\phi}=2M-J,}
\tag{10}
\]

where

\[
\boxed{J(A)=\frac{
A^{10}+4A^9-A^8-12A^7-4A^6+20A^5+28A^4+4A^3-A^2+1
}{2A^2(A^2-1)^3}.}
\tag{11}
\]

The scalar has no pole at \(x=0\). For the localized channels the undifferentiated moving residues are opposite pairs, with positive-pole coefficients

\[
c_\psi=\frac{2(A^2+1)}{A^2-1},\qquad
c_F=\frac{A^4+1}{A(A^2-1)},\qquad
c_3=\frac{4(A^6+1)}{A^2(A^2-1)}.
\tag{12}
\]

After applying (8), their sum has moving residues \(-J,+J\). Equivalently, the exact identity

\[
\left(-\frac5{16}D^2-D-\frac12\right)c_\psi
-\frac12(D+1)^2c_F-\frac1{32}D^2c_3=-J
\tag{13}
\]

cancels the asymmetric scalar residue. Their residues at zero are

| Channel | \(\operatorname{Res}_{x=0}R_{4,a}\) |
| --- | --- |
| Fermion attachment | \(-1\) |
| Gluon attachment | \(-2A\) |
| Charge-two bound pair | \(-(A^2+A^{-2})/2\) |

The sum is \(-2M\). Thus the full kernel has exactly the simple residues

\[
\operatorname{Res}_{0}R_4=-2M,\qquad
\operatorname{Res}_{-A}R_4=\operatorname{Res}_{-A^{-1}}R_4=2M.
\tag{14}
\]

Equations (10)–(14) explain the cancellation channel by channel. The rate-three scalar relative pole does not survive as an independent simple-pole sewing structure.

## Rational remainder

The rational primitive in (1) can be taken to be

\[
\boxed{\begin{aligned}
K(A,x)={}&-\frac{(A+1)^4}{8(x+A)^2}
-\frac{(A+1)^4}{8A^2(Ax+1)^2}\\
&-\frac{(A+1)^2(3A^2+6A-5)}{8A^2(Ax+1)}
+\frac{(A+1)^2(5A^2+10A-3)}{8A(x+A)}\\
&-\frac{A^2+4A+1}{8A}\left(x+x^{-1}\right).
\end{aligned}}
\tag{15}
\]

An arbitrary \(x\)-independent term may of course be added. Direct differentiation gives the full remainder, not merely its principal parts. Unlike the separate residues in (9)–(13), both (1) and (15) are manifestly regular at \(A=1\), where the moving poles coincide. The calculation may be done at generic \(A\) and continued to that point.

Integration by parts gives

\[
\operatorname{FP}\int_0^1\partial_xK\,U_k\,dx
=\operatorname{FP}[KU_k]_0^1
-\operatorname{FP}\int_0^1K\,\partial_xU_k\,dx.
\tag{16}
\]

The boundary term has length at most \(k\), and \(\partial_xU_k\) has length at most \(k-1\) before the remaining rational integration. Thus (16) contributes nothing at length \(k+1\). The same inherited tangential/coordinate finite-part regulator is used throughout; separate divergent pieces are not assigned independent prescriptions.

## Primitive and conditional second jet

The previously established bilocal primitive \(\mathscr T\) satisfies

\[
d_x\mathscr T=2U_t(A,x)
\left[\frac1x-\frac1{x+A}-\frac1{x+A^{-1}}\right]dx.
\]

Hence the bulk coordinate result supplied by (1) is

\[
\operatorname{gr}_{k+1}\widetilde{\mathcal C}_k
=-M(A)\left[\mathcal C(q_k)-T_k(\log A)\right],
\tag{17}
\]

where \(T_k\) is the same endpoint polynomial as in the first-power sewing. Equation (17) is the coordinate finite-part result. Its physical interpretation requires the rate-one, rate-two, and rate-three contour-pinch corrections; those corrections are not computed in this bulk note.

If their complete difference cancels the endpoint in (17), the physical result is \(-M\mathcal C(q_k)\). Combining this with the already proved first-power prefactor \(\mathcal B_k^{\rm top}=K_1(A)\mathcal C(q_k)\), \(K_1=(1+A)^2/(2A)\), and the exact fixed-\(u\) twist mixing gives the purely rational relation

\[
-M+K_1-\partial_AK_1
=\frac{(1-A)(1+A)^3}{4A^2}
=\frac{2u-1}{4u^2(1-u)^2},\qquad A=\frac{1-u}{u}.
\tag{18}
\]

This is half the \(u\)-derivative of the first-power prefactor \(1/[2u(1-u)]\). Equation (18) is an exact algebraic consequence of the bulk kernel and the known coordinate map. The endpoint/pinch step, the calibrated scalar sign, and the physical terminal assumptions must remain explicit in any ensuing sewing theorem.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/next-power-scalar-kernel.py
uv run research/antipodal-amplitude-duality/work/rate-three-homogeneous-kernel.py
```

[next-power-scalar-kernel.json](next-power-scalar-kernel.json) records the channel kernels, \(J\), the full residue cancellation, the rational primitive \(K\), and the conditional fixed-\(u\) prefactor. Six exact assertions establish (1), (10), (13), (14), and (18). The rate-three certificate separately checks its spectral normalization and homogeneous-coordinate conversion. No closure proof or finite-loop physical formula is rechecked by these scripts.

# Bound-pair homogeneous sewing

The charge-two gluon bound-pair moments have a common-propagator representation at auxiliary relative shift \(j=3\). Their physical-minus-coordinate correction at highest iterated length is explicit at every positive moment:

\[
\boxed{\left[\mathcal B_{2,k}^{\rm physical}
-\mathcal B_{2,k}^{\rm coord}\right]_{k+1}
=\frac{A^2+A^{-2}}4\,C_k(\log A),\qquad k\ge1.}
\tag{1}
\]

Here \(A=e^{2\sigma}\), the subscript selects length \(k+1\), and \(C_k\) is the same universal pinch polynomial as in [born-pinch-counterterm.md](born-pinch-counterterm.md):

\[
C_{2m}=0\quad(m\ge1),\qquad
C_{2m+1}(\ell)=\frac{(-1)^m\ell^{2m+2}}
{4^m(m!)^2(m+1)(2m+1)}.
\tag{2}
\]

The outer pinches at \(r=\pm i\) supply (1). The new central pinch at \(r=0\) is suppressed by the bound-state density's \(r^2\) factor and has length at most \(k-1\). Thus this channel is represented by the same scalar unit propagator as twist two, with a different rational kernel and an explicitly fixed contact. The physical input remains the localized bound-pair terminal of [bound-pair-leading-log.md](bound-pair-leading-log.md).

## Spectral coefficient

Keep the scalar one-body evolution and normalization of the existing pinch note:

\[
F_t(\sigma)=\int_{\mathbb R}dr\,
\frac{e^{2ir\sigma}}{\cosh\pi r}
\exp\!\left[\frac t4\gamma_{1/2}(r)\right],
\qquad F_0(\sigma)=\operatorname{sech}\sigma.
\tag{3}
\]

For \(|\operatorname{Re}j|<1\), the homogeneous convolution is

\[
I_j(t,\sigma)=\int_{\mathbb R}dy\,\cosh(jy)
F_t(\sigma+y/2)F_t(\sigma-y/2)
=\int_{\mathbb R}\frac{dr}{2\pi}\mu_j(r)A^{2ir}e^{t e_j(r)},
\tag{4}
\]

\[
\mu_j(r)=\frac{4\pi^2}
{\cosh\pi(r+ij/2)\cosh\pi(r-ij/2)},\qquad
e_j(r)=\frac{\gamma_{1/2}(r+ij/2)+\gamma_{1/2}(r-ij/2)}4.
\]

The exact integer-shift energy recurrence gives

\[
\mu_3(r)=4\pi^2\operatorname{csch}^2\pi r,
\qquad e_3(r)=\frac{\gamma_2(r)}2.
\tag{5}
\]

The independently normalized charge-two density is

\[
\rho_2(r)=\frac{\pi^2r^2}{2\sinh^2\pi r}=\frac{r^2}{8}\mu_3(r).
\tag{6}
\]

Writing \(D=A\partial_A\), the exact moment-generating relation is therefore

\[
\boxed{\mathcal B_2^{\rm physical}(t,A)
=-\frac1{32}D^2I_3^{\rm physical}(t,A).}
\tag{7}
\]

Every generating series is formal, coefficientwise: \(\mathcal B_{2,k}=k![t^k]\mathcal B_2\). The auxiliary physical \(I_3\) may use a Hadamard finite part or the inherited above-zero contour. At any fixed \(k\), their difference is proportional to \(\log A\), because \(\mu_3e_3^k\) has an even double pole at zero. The operator \(D^2\) annihilates this difference. The bound-pair integral itself is regular at zero and has no such ambiguity.

## Unit-propagator kernel

Let \(a_t(z)\) be the HPL realization of the scalar word propagator

\[
\mathscr A(t)=e^{tX/2}\left(1-U\frac{e^{tX}-1}{X}\right)^{-1},
\qquad U=[z],\quad X=[1-z]-[z].
\tag{8}
\]

Then \(F_t(\sigma)=\operatorname{sech}\sigma\,a_t((1+e^{2\sigma})^{-1})\) at the respective highest lengths. On the standard sewing path

\[
p=\frac{x}{A+x},\qquad q=\frac1{1+Ax},\qquad0<x<1,
\]

the coordinate continuation in (7) is

\[
\boxed{\mathcal B_2^{\rm coord}(t,A)
=-\frac1{32}D^2\operatorname{FP}\int_0^1
\frac{4A(x^3+x^{-3})}{(A+x)(1+Ax)}
a_t(p)a_t(q)\,dx}
\tag{9}
\]

at highest length. The finite part is the coefficientwise meromorphic continuation from (4), equivalently the fixed-\(x\)-cutoff finite part. It is the same prescription as for the \(j=1,2\) homogeneous kernels; it must be corrected by (1) to obtain physical moments.

At order \(t^k\), the pure product \(a_t(p)a_t(q)\) has length \(k\). Differentiating it with \(D\) lowers that length before the last integration adds at most one. Thus, for the length-\(k+1\) result, **both derivatives in (9) act only on the rational kernel**:

\[
\left[\mathcal B_{2,k}^{\rm coord}\right]_{k+1}
=\left[\operatorname{FP}\int_0^1R_2(A,x)
\,k![t^k]\{a_t(p)a_t(q)\}\,dx\right]_{k+1},
\tag{10}
\]

\[
R_2(A,x)=-\frac18D^2
\frac{A(x^3+x^{-3})}{(A+x)(1+Ax)}.
\tag{11}
\]

This rule includes the derivative of every external rational prefactor. In general it is incorrect to declare that \(D^2\) lowers the whole expression's length by two. For a term \(R(A)H_w(A)\), the surviving highest-length term is \((D^2R)H_w\), while the terms containing derivatives of \(H_w\) are shorter.

For reuse in a bulk sewing calculation, the simple-pole part of (11) is

\[
R_2^{\rm log}(A,x)
=-\frac{A^2+A^{-2}}{2x}
-H(A)\left[\frac1{x+A}-\frac1{x+1/A}\right],
\tag{12}
\]

\[
H(A)=\frac{(A^2+1)(A^8-4A^6+8A^4-4A^2+1)}
{2A^2(A^2-1)^3}.
\]

The remaining terms of (11) have rational \(x\)-primitives. After integration by parts they contribute at most length \(k\), including the common endpoint finite parts. Formula (12) is intended at generic \(A\); its apparent coincident-pole singularities at \(A=1\) are handled by the regular limit of the full combined expression.

## Continued contour

The first pair of scalar poles in (4) is

\[
r_-(j)=\frac{i(1-j)}2,\qquad r_+(j)=-\frac{i(1-j)}2.
\]

As \(j\) increases through one, the first pole crosses from above to below the real line and the second from below to above. Keeping the original contour separation gives, for \(1<j<3\) away from the meromorphic collision at two,

\[
\boxed{\mathcal C_j-\mathbb R=+\gamma_{r_-(j)}-\gamma_{r_+(j)},}
\tag{13}
\]

where each circle is counterclockwise. No further pole crosses the real line until \(j=3\). Continuing past the collision at two does not erase these circles or exchange their orientations.

Approach \(j=3\) by \(j=3-2\epsilon\), \(\epsilon>0\). The circles in (13) approach \(r=-i+i\epsilon\) and \(r=+i-i\epsilon\). They meet the companion poles near \(r=-i-i\epsilon\) and \(r=+i+i\epsilon\), respectively. A third pair at \(r=\pm i\epsilon\) pinches the straight real contour. Thus all three clusters are retained.

At any center \(r_c\in\{-i,0,i\}\), write \(r=r_c+z\). The local density is

\[
\mu_{3-2\epsilon}(r_c+z)
=\frac4{z^2+\epsilon^2}\,[1+O(z^2,\epsilon^2)].
\tag{14}
\]

The normalized energy is

\[
e_{3-2\epsilon}(r_c+z)
=-\frac\epsilon{z^2+\epsilon^2}+R_c(z,\epsilon).
\tag{15}
\]

The remainder is analytic near the cluster. Its non-zeta rational pieces are particularly explicit:

\[
\begin{aligned}
R_0&=\frac1{1-\epsilon-iz}+\frac1{1-\epsilon+iz}+\text{odd-zeta Taylor terms},\\
R_{-i}&=\frac1{1-\epsilon+iz}+\frac1{2-\epsilon+iz}+\text{odd-zeta Taylor terms},\\
R_{+i}&=\frac1{1-\epsilon-iz}+\frac1{2-\epsilon-iz}+\text{odd-zeta Taylor terms}.
\end{aligned}
\tag{16}
\]

These follow directly from the exact thermal expansion \(f_N(a)=-1/(2a)+\sum_{n=1}^N1/(n-a)-\sum_{m\ge1}\zeta_{2m+1}a^{2m}\), using \(f_1(\epsilon+iz)+f_1(\epsilon-iz)\) at zero and \(f_0+f_2\) at the outer centers. In particular, the analytic constants are \(R_0(0,0)=2\), \(R_{\pm i}(0,0)=3/2\).

## Highest-length pinch

The universal singular Fourier term is

\[
U_k(z,\epsilon)=\frac{(-\epsilon)^k e^{2i\ell z}}
{(z^2+\epsilon^2)^{k+1}},\qquad
C_k(\ell)=\operatorname{FP}_{\epsilon=0}\frac1\pi\int_{\mathbb R}U_k\,dz.
\tag{17}
\]

For positive \(\ell\), its upper-pole residue satisfies \(\operatorname{FP}(i\operatorname{Res}_{z=i\epsilon}U_k)=C_k/2\). Reversing \(z\), and using the evenness of (2), gives the same value for \(-i\operatorname{Res}_{z=-i\epsilon}U_k\). The all-\(k\) finite-part formula is

\[
C_k(\ell)=\frac{(-2\ell)^{k+1}}{2^k k!(k+1)!}
\prod_{n=0}^{k-1}(k-2n),
\tag{18}
\]

which reduces to (2).

For the bound state, \(r^2\mu_j/8\) is the relevant density. At the two outer centers its principal term is \(-1/[2(z^2+\epsilon^2)]\). With the signs in (13), their coordinate-minus-physical contributions are therefore

\[
-\frac{A^2}{2}\operatorname{FP}\left(i\operatorname{Res}_{z=i\epsilon}U_k\right),
\qquad
-\frac{A^{-2}}2\operatorname{FP}\left(-i\operatorname{Res}_{z=-i\epsilon}U_k\right).
\tag{19}
\]

Their sum is \(-(A^2+A^{-2})C_k/4\), establishing the sign and coefficient in (1).

At the central cluster the extra numerator is \(z^2\). Rescaling \(z=\epsilon y\), or counting powers in (17), shows that its finite Fourier polynomial has degree at most \(k-1\), rather than \(k+1\). It therefore cannot enter (1). Terms linear or quadratic in the displacement from an outer center similarly lower the degree. Replacing any singular energy factor in (15) by an analytic term reduces the highest possible degree by at least one. Positive-degree density corrections do the same; their coefficients also carry positive-weight periods. None can restore the missing length through the rational factors \(A^{\pm2}\).

Equivalently, before multiplying by \(r^2/8\), the three clusters give

\[
[I_{3,k}^{\rm coord}-I_{3,k}^{\rm physical}]_{k+1}
=2(A^2+1+A^{-2})C_k,
\]

and applying \(-D^2/32\) at highest length differentiates only the prefactor. The central coefficient is constant and disappears, while \(D^2(A^{\pm2})=4A^{\pm2}\). This reproduces (19).

The argument applies to \(k\ge1\). At \(k=0\), the auxiliary central finite part and framing terms have the same length as the target and must be treated separately. The physical zeroth seed is already fixed independently as \(P_2(A)\); equation (1) is not asserted at \(k=0\). Reflection and regular continuation extend the positive-moment result from \(\ell>0\) to all physical \(A>0\).

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/next-power-bound-kernel.py
```

The certificate checks the spectral coefficient, rational kernel residues, local energy principal parts, and universal finite-part residue coefficients. The all-order statement follows from the contour tracking and degree argument above, not from finite-loop extrapolation.

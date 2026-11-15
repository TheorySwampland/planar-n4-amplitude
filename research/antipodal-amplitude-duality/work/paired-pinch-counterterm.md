# Pair pinch counterterm

The two crossed thermal poles in the continuous gluon-pair continuation give a universal highest-length contact. With \(A=e^{2\sigma}\), the finite-part continuation minus the fixed-integer physical gluon moment is

\[
\cosh(2\sigma)F_k(\log A)
\quad\text{at iterated length }k+1,\qquad k\ge1.
\tag{1}
\]

Here \(F_k\) is the same local contact that appears at the fermion pinch. Including the fermion correction, the physical-minus-continuation difference multiplied by \(2u(1-u)\), \(u=1/(1+A)\), is exactly \(-F_k\) at this length. The result follows from the specified pole-preserving contour continuation. Identifying a particular coordinate finite-part calculation with that continuation is a separate step; this note does not alter the original fixed-spin physical OPE integrals or prove the Born/BFKL intertwiner.

## Continuous relative pole

Let

\[
\mathcal E_j(q)=\frac14H(q,ij)
=\frac12\left[
\psi\left(\frac{1-j}2+iq\right)+\psi\left(\frac{1-j}2-iq\right)
+\psi\left(\frac{1+j}2+iq\right)+\psi\left(\frac{1+j}2-iq\right)
-4\psi(1)\right].
\tag{2}
\]

The relative-pole family that equals the gluon density at \(j=2\) is

\[
\rho_j(q)=-\frac{4\pi^2}{j[\cosh(2\pi q)+\cos(\pi j)]}.
\tag{3}
\]

At the integer point, \(\rho_2=-\pi^2\operatorname{sech}^2\pi q\) and \(\mathcal E_2=H_F/4\). Away from integer \(j\), (2) must be used; the integer identity \(H(q,ij)=2E_{(j+1)/2}(q)\) does not extend by simply substituting a continuous \(j\) in its right side.

Begin with \(0<j<1\) and a real \(q\) contour. Continue through \(j=1\) while keeping each pole branch on its original side. For \(1<j<2\), only two thermal branches have crossed the real line:

\[
q_+=+\frac{i(j-1)}2,\qquad q_-=-\frac{i(j-1)}2.
\]

The transported contour has a clockwise detour around \(q_+\) and a counterclockwise detour around \(q_-\). Consequently its difference from the straight contour is exactly

\[
\int_{\mathcal C_j-\mathbb R}\frac{dq}{2\pi}
e^{4iq\sigma}\rho_j\mathcal E_j^k
=i\operatorname{Res}_{q=q_-}(e^{4iq\sigma}\rho_j\mathcal E_j^k)
-i\operatorname{Res}_{q=q_+}(e^{4iq\sigma}\rho_j\mathcal E_j^k).
\tag{4}
\]

This is a finite contour-difference identity; it does not require closing the whole Fourier contour at infinity. The energy has poles on these same branches, so the residues in (4) have to retain their full higher-order Laurent structure.

## Local gluon pinch

Put \(j=2-2\epsilon\), \(\epsilon>0\), and use \(q=\pm i/2+x\). The crossed poles are \(x=-i\epsilon\) in the upper cluster and \(x=+i\epsilon\) in the lower cluster. The neighboring uncrossed thermal poles approach from the opposite sides.

The density is exactly

\[
\rho_j(\pm i/2+x)=\frac{C(x,\epsilon)}{x^2+\epsilon^2},
\]

\[
C(x,\epsilon)=\frac1{1-\epsilon}
\frac{\pi(x+i\epsilon)}{\sinh\pi(x+i\epsilon)}
\frac{\pi(x-i\epsilon)}{\sinh\pi(x-i\epsilon)}.
\tag{5}
\]

Thus \(C\) is analytic jointly at \((x,\epsilon)=(0,0)\), with \(C(0,0)=1\). Equation (5) follows from \(\cosh(2\pi x)-\cos(2\pi\epsilon)=2\sinh\pi(x+i\epsilon)\sinh\pi(x-i\epsilon)\).

Set \(a=\epsilon+ix\), \(b=\epsilon-ix\). Digamma recurrence gives the exact local normal form

\[
\mathcal E_j(\pm i/2+x)
=-\frac{\epsilon}{x^2+\epsilon^2}+R_\pm(x,\epsilon),
\tag{6}
\]

\[
R_+=\frac1{1-a}-\sum_{r\ge1}\zeta_{2r+1}(a^{2r}+b^{2r}),
\qquad
R_-=\frac1{1-b}-\sum_{r\ge1}\zeta_{2r+1}(a^{2r}+b^{2r}).
\tag{7}
\]

The series converges in a neighborhood of the pinch. In particular both regular parts are analytic and equal one at the origin. To prove (7), replace \(\psi(-1+a)\) by \(\psi(1+a)-1/a-1/(a-1)\), and similarly shift the other three arguments. The pairs \(\psi(1+a)+\psi(1-a)-2\psi(1)\) contain only \(-2\zeta_{2r+1}a^{2r}\). Thus (6)–(7) retain the regular energy exactly rather than dropping it at the outset.

## Universal contact

For \(\ell=\log A=2\sigma>0\), define

\[
F_k(\ell)=\operatorname{FP}_{\epsilon\to0}
\frac{(-\epsilon)^k}{\pi}
\int_{\mathbb R}\frac{e^{2i\ell x}}{(x^2+\epsilon^2)^{k+1}}\,dx.
\tag{8}
\]

Starting from \(\pi^{-1}\int e^{i\lambda x}(x^2+\epsilon^2)^{-1}dx=e^{-\lambda\epsilon}/\epsilon\), \(\lambda>0\), differentiate with respect to \(\epsilon^2\). The constant term comes from the \(\epsilon^{k+1}\) term of the exponential, giving

\[
F_k(\ell)=c_k\ell^{k+1},\qquad
c_k=\frac{2(-1)^{k+1}}{k!(k+1)!}
\prod_{r=0}^{k-1}(k-2r).
\tag{9}
\]

Therefore

\[
c_{2m}=0\quad(m\ge1),\qquad
c_{2m+1}=\frac{(-1)^m}{4^m(m!)^2(m+1)(2m+1)}.
\tag{10}
\]

The first positive contacts are \(F_1=\ell^2\), \(F_2=0\), and \(F_3=-\ell^4/24\). The zeroth contact is \(-2\ell\) on this half-line and is outside the leading-log comparison beginning at \(k=1\).

For the leading local integrand without the \(1/\pi\) in (8), the upper-pole residue has finite part \(F_k/2\). The lower-pole residue is \(-F_k(-\ell)/2\). For every positive \(k\), (10) makes this \(-F_k(\ell)/2\): the nonzero contacts have even log degree, while the positive even moments vanish.

The Fourier factor at the lower cluster is \(A\), and at the upper cluster it is \(A^{-1}\). Substitution in the signed contour difference (4) now gives

\[
A\frac{F_k}{2}-A^{-1}\left(-\frac{F_k}{2}\right)
=\cosh(2\sigma)F_k.
\tag{11}
\]

Positive-moment parity extends this polynomial identity to negative real \(\sigma\), and continuity covers \(\sigma=0\).

## Why the regular terms are shorter

The analytic factors in (5)–(7) cannot be discarded before checking their order. A general local term has \(r\) powers of \(x\), \(s\) powers of \(\epsilon\), and \(j\le k\) copies of the singular energy. Its Fourier finite part is controlled by

\[
\epsilon^s(-\epsilon)^j
\int\frac{x^r e^{i\lambda x}}{(x^2+\epsilon^2)^{j+1}}\,dx.
\]

Scaling \(x=\epsilon y\), or differentiating with respect to \(\lambda\), proves that its finite part is a polynomial in \(\lambda\) of degree at most

\[
j+1-r-s.
\tag{12}
\]

If a regular energy factor is used, then \(j<k\), so (12) is at most \(k\). If all \(k\) singular factors are used but the density correction is nonconstant, then \(r+s\ge1\), with the same bound. The coefficients of those local polynomials are kinematics-independent constants; their zeta values do not increase iterated length. The external factors \(A^{\pm1}\) are rational prefactors. Thus only the leading density and all-singular-energy term can contribute at length \(k+1\), proving (1) without prematurely suppressing any regular part.

On the straight real \(q\) contour the \(j\to2\) limit is regular, so its limit is the fixed-integer physical gluon integral. Combining this fact with (4) and (11) gives physical minus continued finite part equal to \(-\cosh(2\sigma)F_k\), modulo length at most \(k\).

At the fermion endpoint \(j=1-2\epsilon\), the analogous density begins with \(2/(q^2+\epsilon^2)\) and the energy begins with \(-\epsilon/(q^2+\epsilon^2)\). Its straight-contour finite-part contact is precisely (8). The same degree argument gives physical minus continued finite part equal to \(-F_k\) at length \(k+1\). Therefore the complete normalized difference is

\[
2u(1-u)[-F_k-\cosh(2\sigma)F_k]=-F_k,
\tag{13}
\]

because \(2u(1-u)[1+\cosh(2\sigma)]=1\).

The correction also has a compact word-series form. Let \(X=[A]=[1-u]-[u]\), with powers understood as concatenated tensor words. Since \(\mathcal S_{k+1}(\ell^{k+1})=(k+1)!X^{k+1}\), equations (9)–(10) give

\[
\boxed{\sum_{k\ge1}\frac{t^k}{k!}\mathcal S_{k+1}(F_k)
=2X\int_0^{tX}J_0(s)\,ds.}
\tag{14}
\]

The integral in (14) denotes its formal one-letter power series. Thus the normalized physical-minus-continuation defect is the negative of this explicit rank-one word series. This provides an all-order correction for a proposed symbol-level sewing formula; it is not a finite-coupling resummation claim for the complete observable.

## Check and scope

[paired-pinch-counterterm.py](paired-pinch-counterterm.py) verifies the exact digamma normal form, thermal density factorization, general contact coefficient through representative orders, crossed-pole signs, and normalized factor. [paired-pinch-counterterm.json](paired-pinch-counterterm.json) stores the formulas and exact coefficients. The all-order conclusion follows from (9), the contour identity (4), and the homogeneous bound (12), not from a finite fit.

```sh
uv run research/antipodal-amplitude-duality/work/paired-pinch-counterterm.py
```

The correction applies when the candidate coordinate or spectral continuation uses the pole-preserving \(j\)-family defined above. A different continuation prescription must be matched explicitly. The fixed-integer Born evolution itself remains unchanged; the counterterm controls exchanging the singular \(j\)-limit, finite part, and highest-length projection. No all-loop physical antipodal equality follows from this local statement alone.

The [complete Born pinch derivation](born-pinch-counterterm.md) identifies the cosh-sewing finite part with its Mellin continuation and fixes the literal coordinate normalization. The family (3) differs from its gluon density by the analytic factor \(2/j\), equal to one at \(j=2\); positive Taylor powers of this factor have lower logarithmic degree by (12). Thus the highest-length contact agrees, while the two continuations need not agree in their shorter-length finite terms. The main derivation also matches the counterterm to the all-order bilocal word boundary.

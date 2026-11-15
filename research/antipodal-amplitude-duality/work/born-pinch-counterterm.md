# Born sewing pinch counterterm

The analytically continued coordinate sewing of the two Born scalar propagators differs from the physical localized fermion and gluon moments by a calculable contact term. At every positive moment \(k\), its maximal iterated-length contribution is

\[
\boxed{\bigl[B_{k,\mathrm{coord}}-B_{k,\mathrm{physical}}\bigr]_{k+1}
=\frac{C_k(\ell)}{2u(1-u)},\qquad \ell=\log A=2\sigma,\quad u=\frac1{1+A}.}
\tag{1}
\]

The bracket selects length \(k+1\). The polynomial is

\[
C_{2m}=0\quad(m\ge1),\qquad
\boxed{C_{2m+1}=\frac{(-1)^m\ell^{2m+2}}
{4^m(m!)^2(m+1)(2m+1)}.}
\tag{2}
\]

The first values are \(C_1=\ell^2\), \(C_2=0\), \(C_3=-\ell^4/24\), and \(C_5=\ell^6/960\). The two pinches of the gluon continuation supply precisely \(\cosh\ell\) times the fermion contact. Thus the physical-minus-coordinate sign is negative, and normalization by \(2u(1-u)\) makes the correction \(-C_k\).

This is the missing boundary correction for the proposed leading-log sewing. It concerns the Born OPE representation and the specified meromorphic continuation, not the unproved full two-variable amplitude–form-factor identity. No unbounded perturbative time series is interchanged with an integral.

## Pair sewing and its continuation

Use the one-loop scalar energy \(E_{1/2}\), normalized as in [born-lla-transform.md](born-lla-transform.md). Define the formal one-body evolution

\[
f_t(\sigma)=\int_{\mathbb R}dr\,
\frac{e^{2ir\sigma}}{\cosh\pi r}
\exp\!\left[\frac t4E_{1/2}(r)\right],
\qquad f_0(\sigma)=\operatorname{sech}\sigma.
\]

Every statement below is coefficientwise in \(t\); the \(k\)-th moment is \(k![t^k]\). For \(|\operatorname{Re}j|<1\), the convolution theorem and contour shifts inside the scalar analyticity strip give

\[
I_j(t,\sigma)=\int_{\mathbb R}dy\,\cosh(jy)
f_t(\sigma+y/2)f_t(\sigma-y/2)
=\int_{\mathbb R}\frac{dq}{2\pi}\,
\mu_j(q)e^{2i\ell q+t e_j(q)},
\tag{3}
\]

\[
\mu_j(q)=\frac{4\pi^2}
{\cosh\pi(q+ij/2)\cosh\pi(q-ij/2)},\qquad
e_j(q)=\frac{E_{1/2}(q+ij/2)+E_{1/2}(q-ij/2)}4.
\]

At integer \(j\), the energy recurrence in the Born note gives

\[
e_1=E_1/2,\qquad e_2=E_{3/2}/2.
\]

Consequently the physical localized moments are one half of the straight-contour spectral expression at \(j=1\) for fermions, and minus one quarter at \(j=2\) for gluons. For \(k\ge1\), the fermion integrand is regular at \(q=0\), because \(e_1(q)=2\zeta_3q^2+O(q^4)\). The zeroth-moment contact/framing issue is separate and is not included in (1).

At any fixed moment, \(f_t\)'s large-coordinate expansion is a sum of exponentials times finite logarithmic polynomials. The coordinate integral therefore has a coefficientwise meromorphic continuation in \(j\). Its finite part at integer \(j\) equals the Hadamard finite part obtained from a symmetric cutoff in \(y\), or equivalently from the constant term of the cutoff expansion in \(x=e^{-|y|}\). In particular, growing exponential terms are analytically continued together, not assigned arbitrary finite subtractions.

The right side of (3) must continue its contour as well. Merely substituting an integer \(j\) into the straight real contour is not that continuation. This distinction produces (1).

## Fermion pinch

Approach \(j=1\) from below by \(j=1-2\epsilon\), \(\epsilon>0\). The two first scalar poles approach \(q=0\). Their universal singular parts are

\[
\mu_j(q)=\frac4{q^2+\epsilon^2}
\bigl[1+O(q^2,\epsilon^2)\bigr],
\qquad
e_j(q)=-\frac{\epsilon}{q^2+\epsilon^2}
+O(q^2,\epsilon^2).
\tag{4}
\]

The density corrections have positive-weight even-zeta coefficients. The analytic energy correction begins with odd zetas. These statements follow directly by expanding the two sine factors and the exact digamma pair; the pole and its residue are not guessed from a finite number of moments.

The highest-length difference between the continued coordinate expression and the physical fermion integral is therefore

\[
C_k(\ell)=\operatorname{FP}_{\epsilon=0}
\frac{(-\epsilon)^k}{\pi}
\int_{\mathbb R}\frac{e^{2i\ell q}\,dq}
{(q^2+\epsilon^2)^{k+1}}.
\tag{5}
\]

The one-half fermion coefficient has already been included. Outside a fixed neighborhood of \(q=0\), the integrand tends regularly to the physical one. The difference is therefore supported at the pinch and transforms to a polynomial in \(\ell\). Corrections in (4) either lower its polynomial degree or carry a positive-weight period, so they cannot alter its length-\(k+1\) term.

For \(\ell>0\), the elementary Fourier integral and differentiation in \(\epsilon^2\) give

\[
\frac{(-\epsilon)^k}{\pi}
\int\frac{e^{2i\ell q}\,dq}{(q^2+\epsilon^2)^{k+1}}
=\frac{\epsilon^k}{k!}
\left(\frac{\partial}{\partial\epsilon^2}\right)^k
\frac{e^{-2\epsilon\ell}}\epsilon.
\]

Only the \(\epsilon^{k+1}\) Taylor term of the exponential contributes to the finite part. Hence

\[
C_k=\frac{(-2\ell)^{k+1}}{2^k k!(k+1)!}
\prod_{r=0}^{k-1}(k-2r),
\tag{6}
\]

which proves (2). For every positive \(k\), this polynomial is even in \(\ell\); for even \(k\) it is zero. Evenness also follows from the positive-moment spectral density. The formula extends to \(\sigma<0\) and to \(\sigma=0\) by the corresponding reflection and regular limit.

## Gluon contour and its two pinches

The contour orientation can be fixed without ambiguity by tracking the first pole pair in (3). As \(j\) crosses one, the pole initially above the real axis moves to \(q=i(1-j)/2\) below it, and the initially lower pole moves to \(q=-i(1-j)/2\) above it. Keeping their original side of the contour gives, for \(1<j<2\),

\[
\mathcal C_j-\mathbb R
=+\gamma_{i(1-j)/2}-\gamma_{-i(1-j)/2},
\tag{7}
\]

where each \(\gamma\) has counterclockwise orientation. The simple test \(\int e^{2i\ell q}/(q^2+a^2)\,dq\), continued from \(a>0\) to \(a<0\), gives exactly the signs in (7).

Put \(j=2-2\epsilon\). The two tracked inner poles now collide with the next scalar poles near \(q=\pm i/2\). At either center, with \(q=\pm i/2+x\),

\[
\mu_j=-\frac4{x^2+\epsilon^2}
\bigl[1+O(x^2,\epsilon^2)\bigr],\qquad
e_j=-\frac{\epsilon}{x^2+\epsilon^2}+R_\pm(x,\epsilon),
\tag{8}
\]

where \(R_\pm\) is analytic and \(R_\pm(0,0)=1\). More explicitly, its non-zeta part is \(1/(1-\epsilon\mp ix)\); the remaining terms are the odd-zeta Taylor series of the digamma pairs. This follows from the exact identity \(f_1(a)=f_0(a)+1/(1-a)\) in [moving-pole-harmonic-kernel.md](moving-pole-harmonic-kernel.md).

The straight-real spectral integral is analytic in \(j\) near two, so its finite part is exactly the physical gluon integral. Only the two circles in (7) contribute to the difference. After the gluon coefficient \(-1/4\) has been applied, their highest-length terms are

\[
i e^{\ell}\operatorname{Res}_{x=i\epsilon}
\frac{(-\epsilon)^k e^{2i\ell x}}{(x^2+\epsilon^2)^{k+1}},
\qquad
-i e^{-\ell}\operatorname{Res}_{x=-i\epsilon}
\frac{(-\epsilon)^k e^{2i\ell x}}{(x^2+\epsilon^2)^{k+1}}.
\tag{9}
\]

The first has finite part \(e^\ell C_k/2\). Reversing \(x\) in the second residue and using \(C_k(-\ell)=C_k(\ell)\) gives \(e^{-\ell}C_k/2\). Their sum is precisely

\[
\bigl[B^F_{k,\mathrm{coord}}-B^F_{k,\mathrm{physical}}\bigr]_{k+1}
=\cosh\ell\,C_k.
\tag{10}
\]

Replacing one singular energy factor in (8) by an analytic one reduces the maximum pole budget, and therefore the Fourier-log degree, from \(k+1\) to at most \(k\). Positive-degree density corrections do the same. The factors \(e^{\pm\ell}=A^{\pm1}\) are rational external prefactors and do not restore iterated length. This establishes the all-moment highest-length statement without discarding regular parts before checking their contribution.

Adding (5) and (10), and using \(1+\cosh\ell=1/[2u(1-u)]\), proves (1). There is no unknown function of \(A\) in this contact: the deformed-contour difference consists of the two explicitly identified local pole clusters, whose Fourier transforms are polynomials in \(\ell\) times \(A^{\pm1}\).

## Match to the word boundary

The finite part of the bilocal endpoint in the [BFKL word generator](bfkl-lla-symbol-generator.md) has exactly the opposite normalized coefficient. Let \(Q_k=[t^k]Q(t)\). At the two ends of the sewing path, the first HPL alphabet has \(X\mapsto-\log x+\ell\), \(Z\mapsto\log x-\ell\), while the second has \(X\mapsto\log x+\ell\), \(Z\mapsto0\), at maximal length. Taking the \((\log x)^0\) coefficient gives, for \(k\ge1\),

\[
\mathfrak b_k(\ell)=
\frac{2^{1-k}\ell^{k+1}}{k!}
\sum_{r=1}^{k}
\frac{(-1)^{k+1-r}\binom{k-1}{r-1}}
{r!(k+1-r)!}
=-\frac{C_k(\ell)}{k!}.
\tag{11}
\]

One way to derive the first equality is to remove a right suffix of \(r\) copies of \(X\) from \(Q_k\), then evaluate the remaining prefix at \(X=-1,Z=1\). Its coefficient is \(2^{1-k}\binom{k-1}{r-1}/k!\). The two pure-log endpoint factors supply the factorials in (11). For the second equality, the finite sum is the coefficient of \(x^k\) in \((1-x)^{k-1}(1+x)^{k+1}\), divided by \((k+1)!\) with the displayed sign. It vanishes for even \(k\); the odd coefficient yields (2).

Thus a coordinate sewing that gives its diagonal primitive minus \(\mathfrak b_k\) acquires precisely the required \(+\mathfrak b_k\) when converted to the physical pair moments. This supplies the contact part of the leading-log intertwiner. Its use still requires the separately derived bulk sewing identity and the physical Born OPE inputs; it is not a claim about lower logarithms or all kinematics.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/born-pinch-counterterm.py
```

The script checks the local measure and energy normalizations, contour-orientation calibration, Fourier finite-part formula, and word-boundary equality. [born-pinch-counterterm.json](born-pinch-counterterm.json) records the exact coefficients and scope. The all-order statements follow from the derivations above, not from the finite coefficient benchmarks.

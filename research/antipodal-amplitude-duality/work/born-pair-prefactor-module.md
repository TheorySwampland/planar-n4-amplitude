# Localized Born prefactor module

The highest-iterated-length fermion and gluon evolutions close on rational prefactor spaces of dimensions two and three, respectively. This is an all-weight kernel decomposition, not a basis fitted to finitely many moments. The pure-function part is governed by one common moving-pole operator and two constant matrices for each species.

The result makes the localized part of the physical Born evolution finite in its rational prefactors. It does not by itself construct the scalar two-coordinate module, cancel its extra alphabet letters, or prove the leading-log antipodal intertwiner.

## Operator and grading

Use the independently normalized operator in [ope-leading-log-closure.md](ope-leading-log-closure.md):

\[
\mathcal J_sP(A)=4\int_0^1\frac{z\,dz}{1-z^2}
\left[P(A)-\frac{z^{2s-2}}2\{P(A/z)+P(Az)\}\right],
\qquad A=e^{2\sigma}.
\tag{1}
\]

The relevant spins are \(s=1,3/2\). Suppose a term has the form \(R(A)F_n(A)\), where \(R\) is rational and \(F_n\) is a pure weight-\(n\) HPL in \(A,1-A,1+A\). The highest length after applying (1) is \(n+1\).

Set \(x=Az\) in the lower shifted term and \(x=A/z\) in the upper shifted term. Their exact rational kernels are

\[
K_s^<(A,x;R)=\frac{2A^{2-2s}x^{2s-1}}{x^2-A^2}R(x),
\qquad
K_s^>(A,x;R)=-\frac{2A^{2s}}{x^{2s-1}(x^2-A^2)}R(x).
\tag{2}
\]

The integration intervals are \(0<x<A\) and \(A<x<\infty\). A common original cutoff \(z<1-\delta\) gives the exact transformed endpoints \(A(1-\delta)\) and \(A/(1-\delta)\). The virtual term is

\[
-2R(A)F_n(A)\log[1-(1-\delta)^2]
\ \widehat{=}\ -2R(A)F_n(A)\log\delta
\tag{3}
\]

at length \(n+1\). The discarded \(\log2\) is a positive-weight constant multiplying a shorter symbol. No \(\log\delta\) term is discarded before the combined endpoint cancellation.

Only simple-pole terms of (2) contribute to length \(n+1\). If a remainder has a rational primitive \(Q(A,x)\), integration by parts gives \(QF_n\) at the endpoints and \(-\int Q\,dF_n\). Both have length at most \(n\), because differentiation lowers the pure function's weight. Thus this omission is justified in the associated length grading; it is not a claim about the complete function.

## Finite basis

Choose the column vectors

\[
\mathbf R_\psi(A)=
\begin{pmatrix}1\\(A^2-1)^{-1}\end{pmatrix},
\qquad
\mathbf R_F(A)=
\begin{pmatrix}A\\A^{-1}\\A/(A^2-1)\end{pmatrix}.
\tag{4}
\]

For every basis component, the simple-pole residue at \(x=\alpha\) is a constant rational combination of the same basis. Let \(M_\alpha^<,M_\alpha^>\) denote the matrices of these combinations, with output prefactor as row and input prefactor as column. For both species,

\[
M_{+A}^<=M_{-A}^<=I,\qquad
M_{+A}^>=M_{-A}^>=-I,\qquad M_0^<=0.
\tag{5}
\]

The constant-pole matrices are the same for \(\alpha=+1\) and \(-1\). Write them as \(P_s=M_{\pm1}^<\), \(Q_s=M_{\pm1}^>\), and \(Z_s=M_0^>\). For the fermion,

\[
P_\psi=\begin{pmatrix}0&0\\0&-1\end{pmatrix},\quad
Q_\psi=\begin{pmatrix}0&1\\0&1\end{pmatrix},\quad
Z_\psi=\begin{pmatrix}2&-2\\0&0\end{pmatrix}.
\tag{6}
\]

For the gluon,

\[
P_F=\begin{pmatrix}0&0&0\\0&0&1\\0&0&-1\end{pmatrix},\quad
Q_F=\begin{pmatrix}0&0&1\\0&0&0\\0&0&1\end{pmatrix},\quad
Z_F=\begin{pmatrix}2&0&-2\\0&2&0\\0&0&0\end{pmatrix}.
\tag{7}
\]

These residue identities are exact rational functions of generic \(A\), with no kinematic sampling. All nonlogarithmic remainders vanish except two gluon entries:

\[
K_{3/2}^<(A,x;R=A)-\text{simple poles}
=\frac{2x}{A}=\partial_x\frac{x^2}{A},
\]

\[
K_{3/2}^>(A,x;R=A^{-1})-\text{simple poles}
=\frac{2A}{x^3}=\partial_x\left(-\frac{A}{x^2}\right).
\tag{8}
\]

Equation (8) is the complete list of discarded lower-length terms. In particular the fermion kernels decompose exactly into the displayed simple poles, even before taking the highest-length quotient.

## Pure-function evolution

Write \(P=\mathbf R_s^T\mathbf F\). For a pure input function, let \(\mathfrak I_\alpha^<F\) and \(\mathfrak I_\alpha^>F\) denote the maximal symbols of the integrals with kernel \(dx/(x-\alpha)\) on the two intervals above, with a common tangential regularization where separate terms diverge. The universal operator is

\[
\mathfrak U F=\operatorname{FP}\left[
\mathfrak I_A^<F+\mathfrak I_{-A}^<F
-\mathfrak I_A^>F-\mathfrak I_{-A}^>F
-2\mathcal S(F)\shuffle[\delta]\right].
\tag{9}
\]

The finite-part notation also retains a common fixed scale at infinity for the separately decomposed terms. Their original rational-kernel sum is convergent there. Different constant tangential choices affect positive-weight periods times shorter symbols, not the length under consideration. The endpoint at \(x=A\) cancels as required by (5): the two shifted contributions each contain \(+F(A)\log\delta\), cancelling (3).

For a constant pole \(p\in\{0,1,-1\}\), the sum \(\mathfrak I_p^<F+\mathfrak I_p^>F\) is independent of \(A\), modulo the common endpoint regularization. Hence at maximal symbol

\[
\mathfrak I_p^>F=-\mathfrak I_p^<F,
\qquad
\mathfrak I_p^<F=\mathcal S(F)\otimes[A-p].
\tag{10}
\]

The complete induced highest-length evolution is therefore

\[
\boxed{
\mathbf S'=
\mathfrak U\mathbf S
+(P_s-Q_s)\mathbf S\otimes[A^2-1]
-Z_s\mathbf S\otimes[A].}
\tag{11}
\]

The matrices act on prefactor indices and \(\mathfrak U\) acts identically on every component. Thus all dependence on localized species is contained in the two constant matrices \(P_s-Q_s\) and \(Z_s\), together with the seed.

The finite-part fermion seed and the gluon seed are

\[
\mathbf S_{\psi,0}=\begin{pmatrix}-2\\-4\end{pmatrix}[A],
\qquad
\mathbf S_{F,0}=\begin{pmatrix}0\\0\\-2\end{pmatrix}[A].
\tag{12}
\]

The physical fermion contact adds \((2,0)^T[A]\). It is annihilated by the exact \(s=1\) operator, since \(\log(A/z)+\log(Az)=2\log A\) on the positive contour. It can therefore be omitted for every positive moment.

Induction in the moment index now proves finite prefactor closure at arbitrary weight: the seed belongs to (4), every residue matrix returns the same basis, and terms discarded at one stage cannot reach the subsequent highest length because each further application raises length by at most one. This proves closure of the highest-weight physical orbit, without asserting that either rational basis is minimal on that orbit.

The universal operator \(\mathfrak U\) is nontrivial; it is not a last-letter append rule or a commutative multiplication. The subsequent [canonical word calculation](born-pair-word-operator.md) derives its all-word endpoint recursion and solves the physical localized coefficient vectors in closed generating form. Equation (11) is the finite rational module used by that derivation. The complete scalar-plus-localized sewing remains distinct from this localized result.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/born-pair-prefactor-module.py
```

[born-pair-prefactor-module.py](born-pair-prefactor-module.py) computes every residue, proves the constant-matrix decomposition, and checks the exact rational primitives in (8). [born-pair-prefactor-module.json](born-pair-prefactor-module.json) exports both bases, all pole matrices, seed vectors, and the lower-length remainders. No previously completed physical loop comparison is rerun.

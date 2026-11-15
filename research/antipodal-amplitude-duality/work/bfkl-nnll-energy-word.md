# NNLL energy insertion

The maximal-length holomorphic transforms of the NNLL BFKL eigenvalue and the square of the NLL eigenvalue are finite polynomials in the established leading-logarithm series \(Q(t)\) and the fixed letter \(X\). Write

\[
\mathsf a(F)=[X,F],\qquad \mathsf c(F)=\{X,F\}=XF+FX.
\]

Then

\[
\boxed{
\begin{aligned}
K(t)&:=\mathcal I_{\rm hol}[E^{(2)}e^{tE}]\ \widehat{=}\\
&\frac1{32}\bigl[-\mathsf a^2\mathsf c(QXQ)
+\mathsf c^2(QX^2Q)-6\mathsf c(QX^3Q)+8QX^4Q\bigr],
\end{aligned}}
\tag{1}
\]

\[
\boxed{
\begin{aligned}
H(t)&:=\mathcal I_{\rm hol}[(E^{(1)})^2e^{tE}]\ \widehat{=}\\
&\frac1{64}\bigl[2\mathsf c^2(QXQXQ)
-4\mathsf c(QX\{X,Q\}XQ)+8QX^2QX^2Q
-\mathsf a^2\{X^4,Q\}\bigr].
\end{aligned}}
\tag{2}
\]

The hat projects to maximal iterated length. Products in (1)–(2) are concatenations, and the operator powers mean composition. In particular, \(H(t)\) is not the concatenation square of the NLL transformed insertion. These formulas hold before the single-valued completion and real-line restriction. Their degrees are respectively six and seven; multiplication by \(t\) and \(t^2/2\) gives the required NNLL weight \(k+5\) at coefficient \(t^k\).

## Primary input

[Broedel–Sprenger, arXiv:1512.04963v1, equation (2.12)](https://arxiv.org/html/1512.04963v1#S2) gives, after projecting out positive-weight periods,

\[
E^{(1)}\ \widehat{=}\ -\frac14D^2E+\frac12VDE,
\]

\[
E^{(2)}\ \widehat{=}\ \frac1{48}D^4E-\frac18VD^3E
+\frac18V^2D^2E-\frac18VN^2DE,
\tag{3}
\]

where \(D=-i\partial_\nu\), \(V=i\nu/(\nu^2+n^2/4)\), and \(N=n/(\nu^2+n^2/4)\). The original DDP half-residue prescription is retained. The independently derived [NLL marked-word calculus](bfkl-nll-marked-word.md) supplies the single-mark rule used below; no form-factor coefficient is used as an input.

## Multiple mark

At the positive-spin holomorphic residues, split

\[
E=E_\psi+\frac12(\chi_--\chi_+),\qquad
\chi_\pm=V\pm N/2.
\]

For \(h_m(n)=\sum_{j=1}^n j^{-m}\), one has

\[
D^rE_\psi\ \widehat{=}\ (-1)^r r!h_{r+1}(n),\qquad
D^r\chi_\pm=r!\chi_\pm^{r+1}.
\tag{4}
\]

Insert any product of harmonic sums by differentiating

\[
\exp\!\left(th_1(n)+\sum_{m\ge2}s_mh_m(n)\right)
=\prod_{j=1}^n\exp\!\left(\frac tj+\sum_{m\ge2}\frac{s_m}{j^m}\right).
\]

The same strict ordered-sum argument as at NLL now uses

\[
f(X)=\exp\!\left(tX+\sum_{m\ge2}s_mX^m\right),\qquad
B_f=X+2fZ\left(1-\frac{f-1}{X}Z\right)^{-1}.
\]

After the fixed rational dressing, \(Q_f=e^{-tX/2}B_fe^{tX/2}\). At arbitrary values of the marking variables,

\[
\partial_{s_m}Q_f=\frac12(Q_f+X)X^{m-1}(Q_f-X).
\tag{5}
\]

Thus the insertion of \(h_m\) is represented on every polynomial in \(Q_f,X\) by the free-algebra derivation

\[
\boxed{\delta_mX=0,\qquad
\delta_mQ=\frac12(Q+X)X^{m-1}(Q-X).}
\tag{6}
\]

The derivations commute because they arise from independent derivatives of the same scalar exponential. For example, an insertion of \(h_2h_3\) is \(\delta_2\delta_3Q\), including configurations in which both marks occupy the same summation index. No separate collision term has to be added.

## Spectral polynomial operator

Let \(L(F)=XF\) and \(R(F)=FX\). The transform rules for \(\chi_-\) and \(\chi_+\) are respectively \(-L\) and \(-R\). Consequently

\[
\mathsf V=-\frac12(L+R),\qquad \mathsf N=L-R,
\]

\[
\boxed{
\mathsf A_r=(-1)^r r!\delta_{r+1}
+\frac{(-1)^{r+1}r!}{2}(L^{r+1}-R^{r+1}),
\qquad r\ge1.
}
\tag{7}
\]

The operator \(\mathsf A_r\) multiplies the spectral integrand by \(D^rE\); it is not differentiation of the whole integrand. The endpoint operators commute with each marking derivation. Therefore all products in (3) can be translated directly:

\[
\mathsf E_1=-\frac14\mathsf A_2+\frac12\mathsf V\mathsf A_1,
\qquad
\mathsf E_2=\frac1{48}\mathsf A_4-\frac18\mathsf V\mathsf A_3
+\frac18\mathsf V^2\mathsf A_2-\frac18\mathsf V\mathsf N^2\mathsf A_1.
\tag{8}
\]

Applying (8) gives

\[
K=\mathsf E_2Q,\qquad
H=\mathsf E_1^2Q.
\]

Substituting (6) and collecting words yields (1)–(2). The polynomial cancellations are exact in the two-generator free algebra, so the conclusion holds at every fixed coefficient of \(t\), without fitting moments.

## Zero mode and scope

At zero spin, \(N=0\), \(\chi_-=\chi_+\), and every nonzero coefficient of \(E_\psi(\nu,0)\) contains a positive-weight odd zeta. Rapidity derivatives and powers of \(V\) cannot remove that period. The period-free rational parts in (4) vanish because they contain a difference of equal \(\chi_\pm\) powers. Hence the inherited zero-mode half-residue does not supply an extra maximal-length polynomial in \(X\). Equations (1)–(2) both vanish under \(Q=X\), consistent with this argument.

The result concerns only the two energy insertions required in the NNLL BFKL generator. The impact-factor insertion, coupling and energy-scale normalization, final single-valued completion, and comparison with the form-factor OPE belong to the companion NNLL calculation.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/bfkl-nnll-energy-word.py
```

[bfkl-nnll-energy-word.py](bfkl-nnll-energy-word.py) constructs (7)–(8), compares their output with (1)–(2), and checks the commuting-mark identity, homogeneous degree, reversal symmetry, and zero pure-\(X\) specialization. The [JSON record](bfkl-nnll-energy-word.json) contains the ten terms of \(K\) and fourteen terms of \(H\). These are finite polynomial identities, not checks of a truncated perturbative sequence.

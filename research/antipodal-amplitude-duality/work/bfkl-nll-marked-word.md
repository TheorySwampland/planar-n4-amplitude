# Marked harmonic sum for the NLL eigenvalue

The highest-length Fourier–Mellin transform of one next-to-leading BFKL eigenvalue insertion closes quadratically on the known leading-logarithm word generator. With the conventions of [bfkl-lla-symbol-generator.md](bfkl-lla-symbol-generator.md), the result is

\[
\boxed{\mathcal I_{\rm hol}[E^{(1)}e^{tE}]\ \widehat{=}\
\frac18\left(XQXQ+QXQX-2QX^2Q\right).}
\tag{1}
\]

Here the hat means projection to maximal iterated length, \(X=x_0\), and multiplication is concatenation. The holomorphic representative is promoted to SVHPLs before restriction to the real line. This result is a BFKL word identity derived from harmonic sums; it does not establish equality with the next-to-leading form-factor OPE.

## Primary input

Write \(D=-i\partial_\nu\), \(\chi_\pm=V\pm N/2\), and, on the positive-spin residues, split

\[
E=H+\frac12(\chi_--\chi_+),\qquad
H=\psi(1+i\nu+n/2)+\psi(1-i\nu+n/2)-2\psi(1).
\tag{2}
\]

The primary expressions for \(E^{(1)}\), \(\Phi^{(1)}\), and the transform convention are [Broedel–Sprenger, arXiv:1512.04963v1, equations (2.9)–(2.13)](https://arxiv.org/html/1512.04963v1#S2). At maximal length they give

\[
E^{(1)}\ \widehat{=}\ -\frac14D^2E+\frac12VDE,
\qquad
\Phi^{(1)}\ \widehat{=}\ -\frac12E^2-\frac38N^2.
\tag{3}
\]

The insertion rules, modulo positive-weight periods, are

\[
\mathcal I_{\rm hol}[\chi_-f]=-X\mathcal I_{\rm hol}[f],\qquad
\mathcal I_{\rm hol}[\chi_+f]=-\mathcal I_{\rm hol}[f]X.
\tag{4}
\]

They follow from the two transverse differential equations, with integration constants and the right-alphabet corrections carrying positive-weight periods; see [equations (3.12)–(3.16)](https://arxiv.org/html/1512.04963v1#S3.SS2). The remaining basis integrals reduce to finite harmonic sums at the simple poles \(i\nu=n/2\), with the separately prescribed half-residue at \(n=\nu=0\).

## Marked product

Set \(h_p(n)=\sum_{j=1}^n j^{-p}\). At \(i\nu=n/2\),

\[
H=h_1(n),\qquad
DH\ \widehat{=}\ -h_2(n),\qquad
D^2H\ \widehat{=}\ 2h_3(n).
\tag{5}
\]

These follow directly from the integer-argument polygamma identity. For the nonzero-spin residues, the basis transform is represented by

\[
2\sum_{n\ge1}\frac{\xi^n}{n}e^{t h_1(n)},\qquad \xi=-z.
\tag{6}
\]

The strict ordered sum over the indices below \(n\) converts to HPL words. Let

\[
D_t=\frac{e^{tX}-1}{X},\qquad
R_t=(1-ZD_t)^{-1}Z.
\]

The factor \(e^{t/n}\) at the outer summation index produces \(e^{tX}\), while each selected inner index contributes a block \(D_t\). Consequently (6) has word representative \(2e^{tX}R_t\). Restoring the auxiliary zeroth-moment half-residue yields

\[
B(t)=\mathcal I_{\rm hol}[e^{tH}]\ \widehat{=}\ X+2e^{tX}R_t.
\tag{7}
\]

To insert \(h_p(n)\), mark one summation index. A mark at the outer index gives \(2e^{tX}X^pR_t\). A mark at an inner index can either select a previously unselected index or increase the weight of an already selected one. Its complete block is therefore

\[
M_p(t)=\sum_{r\ge0}\frac{t^rX^{r+p-1}}{r!}
=X^{p-1}e^{tX}.
\]

Inserting this block at every position in the geometric word series gives

\[
J_p^{H}(t)=2e^{tX}\left(X^pR_t+R_tX^{p-1}e^{tX}R_t\right).
\tag{8}
\]

This is an all-order combinatorial identity: it follows from the product \(e^{t h_1(n)}=\prod_{j=1}^n e^{t/j}\), with one index marked, and does not fit any finite set of moments. Equivalently, replace \(e^{tX}\) by \(f=e^{tX+sX^p}\) and \(D_t\) by \((f-1)/X\) in (7), then differentiate with respect to \(s\) at zero.

## Dressing and cancellation

The rational part of (2) dresses a basis transform by \(e^{-tX/2}\) on the left and \(e^{tX/2}\) on the right. The established generator is therefore

\[
Q=e^{-tX/2}B(t)e^{tX/2}
=X+2G,\qquad
G=e^{tX/2}R_t e^{tX/2}.
\]

For \(p\ge2\), the dressed marked sum becomes

\[
\boxed{J_p=2\left(X^pG+GX^{p-1}G\right)
=\frac12(Q+X)X^{p-1}(Q-X).}
\tag{9}
\]

Since \(D\chi_\pm=\chi_\pm^2\), the period-free eigenvalue insertion in (3) can first be split spectrally:

\[
E^{(1)}\ \widehat{=}\
-\frac14D^2H+\frac14(\chi_-+\chi_+)DH
-\frac18(\chi_--\chi_+)(\chi_-^2+\chi_+^2).
\tag{10}
\]

Using (4), (5), and (9), its transform is

\[
\frac18\left(X^3Q-X^2QX+XQX^2-QX^3\right)
-\frac12J_3+\frac14\{X,J_2\}.
\tag{11}
\]

Substituting (9) cancels every term linear in \(Q\), leaving precisely (1). This cancellation is a free-algebra polynomial identity, so it holds at every order in \(t\).

The impact-factor insertion follows immediately from (4):

\[
\mathcal I_{\rm hol}[\Phi^{(1)}e^{tE}]
\ \widehat{=}\ -\frac12Q''-\frac38[X,[X,Q]].
\]

Combining it with (1) gives the full marked word series

\[
\boxed{P(t)=\mathcal I_{\rm hol}[(\Phi^{(1)}+tE^{(1)})e^{tE}]
\ \widehat{=}\ -\frac12Q''-\frac38[X,[X,Q]]
+\frac{t}{8}(XQXQ+QXQX-2QX^2Q).}
\tag{12}
\]

The [normalized NLL generator note](bfkl-nll-symbol-generator.md) supplies the coupling, phase, energy scale, completion, and boundary interpretation of (12).

## Zero mode

No independent period-free polynomial in \(X\) is missing from (8)–(12). At \(n=0\), \(N=0\), \(\chi_+=\chi_-=i/\nu\), and

\[
E(\nu,0)=H(\nu,0)=
2\sum_{r\ge1}(-1)^{r+1}\zeta_{2r+1}\nu^{2r}.
\tag{13}
\]

Any \(D\)-derivative or rational \(V\)-factor can change the rapidity power but cannot remove the positive-weight period. The rational part of \(E\) and the rational cubic term in (10) vanish at \(n=0\). Thus all nontrivial NLL half-residues carry a positive-weight period and vanish under the indicated length projection. The explicit constants in the full primary formulas have the same property. In particular, \(-D^2E/4\), \(VDE/2\), and \(-3\zeta_3\) cancel at \(\nu=0\), giving \(E^{(1)}(0,0)=0\).

This is consistent with the exact word specialization \(Z=0\Rightarrow Q=X\): both the right side of (1) and all of (12) vanish. The \(X\) term in (7) remains necessary to represent the zeroth leading moment correctly, but it does not generate an additional NLL contact term of maximal length. This argument preserves the DDP half-residue convention throughout.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/bfkl-nll-marked-word.py
```

The script verifies the exact polynomial identity (11) to (1), the two forms of the marked insertion, and the pure-\(X\) specialization. [bfkl-nll-marked-word.json](bfkl-nll-marked-word.json) stores these identities. The all-order argument is the marked product derivation, not a loop table.

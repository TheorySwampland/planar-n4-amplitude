# NLL BFKL word generator

The highest-length next-to-leading-logarithm BFKL series closes on the proved leading-logarithm series \(Q(t)\). No new letter, spectral integral, or finite-loop fit is required. In the concatenation algebra on \(X,Z\), define

\[
Q'=\frac12(Q^2-X^2),\qquad Q(0)=X+2Z,
\]

\[
\boxed{
P(t)=-\frac12Q''(t)-\frac38[X,[X,Q(t)]]
+\frac t8\bigl(XQXQ+QXQX-2QX^2Q\bigr).
}
\tag{1}
\]

With the real-line completion \(\mathcal C(w)=\sum_{w=rs}r\shuffle\operatorname{rev}(s)\), the all-order result is

\[
\boxed{
\left.\mathcal C(P(t))\right|_{X=B-U,\,Z=U}
=\sum_{k\ge0}\frac{t^k}{k!}
\operatorname{rev}\mathcal S_{k+3}
\mathcal I\!\left[\Phi^{(1)}E^k+kE^{(1)}E^{k-1}\right].
}
\tag{2}
\]

Here \(U=[u]\), \(B=[1-u]\); the second term inside the transform is absent at \(k=0\). The transform, coupling, and continuation are those of [bfkl-real-line-kernel.md](bfkl-real-line-kernel.md). Equation (2) proves rational-alphabet closure for the maximal-length NLL boundary target. It does not prove that the physical form-factor NLL densities sew to that target, or settle the ambient cut/restriction issue.

## Primary input

[Broedel–Sprenger, arXiv:1512.04963v1, equations (2.6), (2.9)–(2.12)](https://arxiv.org/html/1512.04963v1#S2) fixes

\[
\omega=-a(E+aE^{(1)}+O(a^2)),\qquad
\Phi_{\rm Reg}=1+a\Phi^{(1)}+O(a^2),\qquad a=2g^2,
\]

\[
D_\nu=-i\partial_\nu,\qquad
N=\frac n{\nu^2+n^2/4},\qquad
V=\frac{i\nu}{\nu^2+n^2/4},
\]

\[
E^{(1)}=-\frac14D_\nu^2E+\frac12V D_\nu E-\zeta_2E-3\zeta_3,
\qquad
\Phi^{(1)}=-\frac12E^2-\frac38N^2-\zeta_2.
\tag{3}
\]

The signs agree with the DDP clockwise continuation, including the \(i\pi\) in the energy exponent. Positive-weight periods in (3) have shorter iterated-integral length and do not enter (2).

At maximal length, the Fourier–Mellin insertion rules of [Broedel–Sprenger §3.2–§3.4](https://arxiv.org/html/1512.04963v1#S3.SS2) give

\[
\chi_-=V-N/2\longmapsto-\operatorname{left}(X),\qquad
\chi_+=V+N/2\longmapsto-\operatorname{right}(X).
\tag{4}
\]

The right-letter associator corrections carry positive-weight zetas. Thus \(N^2\) acts as \(\operatorname{ad}_X^2\), and the impact-factor part of (1) follows immediately. The eigenvalue insertion is derived below.

## Marked residue

At the holomorphic poles \(i\nu=n/2\), \(n>0\), split

\[
E=E_\psi-\frac12(\chi_+-\chi_-).
\]

If \(h_m(n)=\sum_{j=1}^n j^{-m}\), the regular polygamma part obeys

\[
E_\psi\mapsto h_1(n),\qquad
D_\nu E_\psi\mapsto-h_2(n),\qquad
D_\nu^2 E_\psi\mapsto2h_3(n)
\tag{5}
\]

modulo periods. Marking \(h_m\) means differentiating \(\exp(th_1+s h_m)\) at \(s=0\). The finite product identity

\[
e^{th_1(n)+sh_m(n)}=\prod_{j=1}^n e^{t/j+s/j^m}
\]

converts the residues into a geometric concatenation series. Set

\[
f_{t,s}(X)=e^{tX+sX^m},\qquad
D_{t,s}(X)=\frac{f_{t,s}(X)-1}{X}.
\]

The regular residue generator is

\[
\mathscr B_m(t,s)=X+2f_{t,s}(X)Z\bigl(1-D_{t,s}(X)Z\bigr)^{-1}.
\tag{6}
\]

The rational part of \(E\) dresses this expression by \(e^{-tX/2}\) on the left and \(e^{tX/2}\) on the right. At \(s=0\), the result is the known \(Q(t)\). Differentiating (6) gives the exact marked generator

\[
J_m(t):=e^{-tX/2}\left.\partial_s\mathscr B_m(t,s)\right|_{s=0}e^{tX/2}
=\frac12(Q+X)X^{m-1}(Q-X).
\tag{7}
\]

The rational and regular parts of the NLL eigenvalue combine as

\[
E^{(1)}\ \widehat{=}\
\frac18(\chi_+-\chi_-)(\chi_+^2+\chi_-^2)
-\frac14D_\nu^2E_\psi+\frac14(\chi_++\chi_-)D_\nu E_\psi.
\]

Using (4), (5), and (7), its transformed insertion is

\[
\begin{aligned}
\mathscr J(t)
&=\frac18\bigl(X^3Q-X^2QX+XQX^2-QX^3\bigr)
-\frac12J_3+\frac14(XJ_2+J_2X)\\
&=\boxed{\frac18\bigl(XQXQ+QXQX-2QX^2Q\bigr)}.
\end{aligned}
\tag{8}
\]

Every term linear in \(Q\) cancels. Since

\[
(\Phi^{(1)}+tE^{(1)})e^{tE}
=\sum_{k\ge0}\frac{t^k}{k!}
\bigl(\Phi^{(1)}E^k+kE^{(1)}E^{k-1}\bigr),
\]

equations (3), (4), and (8) prove (1)–(2). The companion [marked-word derivation](bfkl-nll-marked-word.md) records the residue argument and polynomial cancellation separately.

## Zero mode

The prescription remains the DDP half residue at \(n=\nu=0\). At \(n=0\),

\[
E(\nu,0)=2\zeta_3\nu^2-2\zeta_5\nu^4+\cdots,\qquad N=0.
\]

Derivatives and rational factors can lower powers of \(\nu\), but every nonzero term still contains a positive-weight zeta. In particular, the constant terms of \(-D_\nu^2E/4+VD_\nu E/2\) add to \(3\zeta_3\), cancelled by the explicit \(-3\zeta_3\) in (3). The \(-\zeta_2\) impact-factor term can contribute a period-weighted half residue, but its maximal-length symbol vanishes.

No extra period-free pure-\(X\) polynomial is therefore allowed. This is also visible in (1): upon setting \(Z=0\), one has \(Q=X\) and \(P=0\). The zero-mode \(X\) in the auxiliary LLA generator is retained throughout (6)–(8); deleting it before dressing would be incorrect. The result uses no displaced BCHS contour and does not combine that prescription with the DDP cosine term.

## Energy scale and first-entry normalization

On the antipodal boundary, with \(b=1-u\), the exact leading energy variable is

\[
Y+i\pi+\log(ub)=\log v+i\pi+O(v).
\]

Write \(\ell_v=\log v\). Expanding the single Regge-cut term at loop \(L=k+2\) gives

\[
\left.\frac{R^{(k+2)}_{\rm cont}}{2\pi i}\right|_{\ell_v^k,\,\text{maximal length}}
=\frac{2^k}{k!}\,
\mathcal I\!\left[\Phi^{(1)}E^k+kE^{(1)}E^{k-1}\right].
\tag{9}
\]

The complete factor inside \(\mathcal I\) has weight \(k+2\), and the transform adds one iterated-integral length. Multiplication by \(\ell_v^k\) gives the full first-entry-tail length \(2k+3=2L-1\).

The discarded terms are controlled by this length filtration. Taking the logarithm of the Regge formula produces products with at least two explicit factors of \(\pi\); dividing by the one \(2\pi i\) used to extract the discontinuity leaves a positive-weight period. The cosine term starts at \(\pi^2\) and has the same property. Terms from the \(i\pi\) energy shift also leave an extra period. The subtraction of \(i\pi\delta\) at \(L\ge2\) contains the positive-weight cusp coefficient. Each contribution consequently has length below \(2L-1\). This argument concerns these phase-generated products, not arbitrary products of period-free polylogarithms, whose shuffle symbols generally survive.

For clockwise continuation, \(D_{\hat v}=-R_{\rm cont}/(2\pi i)\) at this length. Under the separately stated cut-to-restricted-tail identification, the [antipodal boundary criterion](antipodal-regge-boundary.md) therefore predicts the first-power form-factor coefficient

\[
\boxed{
\mathcal S_{k+3}\,[v\ell_v^k]\,F_3^{(k+2)}
=\frac{2^k}{u(1-u)}[t^k]\mathcal C(P(t)).
}
\tag{10}
\]

Here \([v\ell_v^k]\) extracts the ordinary coefficient, so the \(1/k!\) is already present in \([t^k]P\). If the physical NLL OPE is written as \(2^k(C_k+kD_{k-1})/k!\), its remaining all-order sewing problem is precisely

\[
u(1-u)\,\mathcal S_{k+3}(C_k+kD_{k-1})
=\operatorname{rev}\mathcal S_{k+3}\mathcal I[\Phi^{(1)}E^k+kE^{(1)}E^{k-1}].
\]

## Normalization anchor

The operator was derived before comparison with the independent form-factor coefficients. It gives

\[
[t^0]\mathcal C(P)=-8(BUU+UBB)
=8\mathcal S_3[\operatorname{Li}_3(u)+\operatorname{Li}_3(b)],
\]

matching the two-loop first-power constant-log coefficient after multiplication by \(ub\). At the next order,

\[
\begin{aligned}
[t]\mathcal C(P)={}&-12(UUBB+UBBB+BUUU+BBUU)\\
&-10(UBUB+UBBU+BUUB+BUBU)\\
&-4(UBUU+BUBB).
\end{aligned}
\]

Twice this tensor matches the independently extracted three-loop \(ub[v\log v]F_3^{(3)}\) coefficient. These checks fix the normalization and energy convention; they do not substitute for the marked-residue proof.

The separate [jet extraction script](antipodal-regge-nll.py) derives both anchors directly from the saved independent physical data and compares them with this generator. Its [record](antipodal-regge-nll.json) pins the input hashes and the ordinary-logarithm normalization.

## Sewing target

There is a useful purely algebraic comparison with a cubic deformation of the unit Robin evolution. Replace \(tX\) by \(\Theta=tX+sX^3\) in its exponentials and in \((e^{tX}-1)/X\), keeping the denominator \(X\). The corresponding \(Q_\Theta\) satisfies

\[
\left.\partial_sQ_\Theta\right|_{s=0}
=J_3-\frac12[X^3,Q]
=\frac12(QX^2Q-X^4).
\tag{11}
\]

Suppose the physical two-loop energy insertion is represented by \(\Theta=tX-g^2tX^3\), and that its continuation through the Born sewing, including its contact prescription, is justified. Then the LLA normalization \(2ub\mathcal B=\mathcal C(Q)\) assigns the energy contribution \(-t\mathcal C(QX^2Q-X^4)/4\) to the NLL \(ub\) target. A relative density correction \(-H_0^2\) contributes \(-\mathcal C(Q'')/2\). After these two pieces, the remaining density, momentum, and contact correction would have to be

\[
\boxed{
\mathcal C\!\left[-\frac38[X,[X,Q]]
+\frac t8(XQXQ+QXQX-2X^4)\right].
}
\tag{12}
\]

Equation (11) is an exact formal identity. Equation (12) is a conditional target for the separate physical NLL sewing calculation; no scalar-only completeness or NLL contact theorem is inferred from it.

The [scalar word hierarchy](ope-word-hierarchy.md) derives the physical pure one-body energy deformation in (11). The [explicit FF insertion](ff-nll-input.md) and its [MPL closure theorem](ff-nll-closure.md) retain the additional density, momentum, sheet, and contour requirements.

The subsequent [conditional NLL sewing theorem](nll-sewing.md) now derives precisely (12) from that insertion and completes the endpoint/contact calculation. The physical terminal and state-completeness qualification remains in force.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/bfkl-nll-symbol-generator.py [--degree <n>]
```

[bfkl-nll-symbol-generator.py](bfkl-nll-symbol-generator.py) implements the Riccati recurrence, (1), completion, and physical letter substitution with exact rational arithmetic. The default [JSON record](bfkl-nll-symbol-generator.json) stores \(k=0,\ldots,4\), including the holomorphic and energy-insertion tensors. The counts of nonzero completed words are \(2,10,26,58,122\). Its assertions are the two independent normalization anchors; no finite-loop tensor enters the generator itself.

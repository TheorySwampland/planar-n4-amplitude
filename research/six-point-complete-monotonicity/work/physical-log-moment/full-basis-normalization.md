# Full-basis normalization bridge

Research date: 2026-11-15. The appendix conventions of [arXiv:1308.2276v2](https://arxiv.org/abs/1308.2276) are now matched exactly to the current supplied \(G[w,n]\) functions through the needed odd weights three, four, and five. The bridge includes the period correction \(J_1=G[5,n]-8\zeta_2\widetilde\Phi_6\). Relative to the old generated algebra, the minimal new primitives are one symmetric odd weight-four function and four odd weight-five functions. No full-basis weight-six fit is performed here. The new derivation awaits independent review.

The retained primary source is [R63.tex](source/1308.2276v2/README.md), appendix B. The comparison uses the existing [exact coproduct export](../four-loop-scan/system-exact.json), whose original ancillary header explicitly identifies \(G[3,13]\) and \(G[4,23],G[4,24],G[4,25]\) with the functions in that paper. No ancillary archive is downloaded by this calculation.

## Convention and boundary

Let \(r=\sqrt\Delta\) on the established Euclidean branch and write \(\Phi=\widetilde\Phi_6\). Then

\[
\boxed{\Phi=G[3,13]=r\Phi_6,}
\]

where \(\Phi_6=2\int d\mu_\alpha F^{-3}\) is the scalar kernel used in this research unit. There is no extra factor of two, sign, or \(i\pi\) in the pure numerator. The appendix's HPL shorthand is

\[
H_{n_1,\ldots,n_k}^{u}=H_{n_1,\ldots,n_k}(1-u),
\qquad H_1^u=-\log u.
\]

An HPL \(H_1^u\) must not be confused with the named weight-five function \(H_1(u,v,w)\). Likewise, the appendix function named \(G(u,v,w)\), denoted \(G_{\rm app}\) below, is not a current basis symbol \(G[w,n]\).

| Appendix function | Weight and parity | Argument symmetry | Value at \((1,1,1)\) |
| --- | --- | --- | --- |
| \(\widetilde\Phi_6\) | 3, odd | Fully symmetric | 0 |
| \(F_1\) | 4, odd | Last two arguments | 0 |
| \(\Omega^{(2)}\) | 4, even | First two arguments | \(-6\zeta_4\) |
| \(G_{\rm app}\) | 5, odd | Fully symmetric | 0 |
| \(H_1,J_1,K_1\) | 5, odd | First and third arguments | 0 |

All odd functions have vanishing boundary value, but that does not permit arbitrary period times lower-function shifts: those change their first coproducts. The bridge below compares the full period-valued coproducts as well as the boundary constants.

Two source prose slips should not enter an importer. The \(\Omega^{(2)}\) appendix paragraph calls it weight three once, although its correct weight is four and its displayed coproduct is \(\Delta_{3,1}\). The \(F_1\) paragraph similarly mentions \(\{4,1\}\), whereas its displayed and correct coproduct is \(\Delta_{3,1}\).

## Weight-four bridge

The even integral is already present:

\[
\boxed{\Omega^{(2)}(u,v,w)=\frac12G[4,23],\quad
\Omega^{(2)}(v,w,u)=\frac12G[4,24],\quad
\Omega^{(2)}(w,u,v)=\frac12G[4,25].}
\]

These equations include the constant \(-6\zeta_4\). In particular, the current basis values are \(G[4,23](1,1,1)=G[4,24](1,1,1)=G[4,25](1,1,1)=-12\zeta_4\).

Put

\[
F_u=F_1(u,v,w),\quad F_v=F_1(v,w,u),\quad F_w=F_1(w,u,v).
\]

Exact full-function comparison gives

\[
\boxed{G[4,26]=F_u-F_v-\log(u/v)\Phi,\qquad
G[4,27]=F_u-F_w-\log(u/w)\Phi.}
\]

Thus only one additional primitive is needed to retain all three appendix orientations. A cyclically convenient choice is

\[
S_4=F_u+F_v+F_w.
\]

The inverse bridge is

\[
\begin{aligned}
3F_u={}&S_4+G[4,26]+G[4,27]+(2\log u-\log v-\log w)\Phi,\\
3F_v={}&S_4-2G[4,26]+G[4,27]+(-\log u+2\log v-\log w)\Phi,\\
3F_w={}&S_4+G[4,26]-2G[4,27]+(-\log u-\log v+2\log w)\Phi.
\end{aligned}
\]

To see that \(S_4\) is genuinely absent from the old odd weight-four generated space, define

\[
D_m=C_{1-u}+C_{1-v}+C_{1-w}.
\]

The appendix gives \(F_u^{1-u}=\Phi\), with its other rational final entries zero, and cyclically. Therefore \(D_mS_4=3\Phi\). In contrast, \(D_m\) annihilates \(G[4,26],G[4,27]\) and every \(\log u_i\,\Phi\). This proves the missing direction without a dimension inference or a period-independence assumption. The old five-dimensional generated odd weight-four space becomes six-dimensional after adjoining \(S_4\).

## Weight-five bridge

The named \(H_1\) functions are already the physical odd ladders, with an argument rotation:

\[
\boxed{\begin{aligned}
H_1(u,v,w)&=\frac{G[5,51]-G[5,52]-G[5,53]}4
=\mathcal O^{(2)}(w,u,v),\\
H_1(v,w,u)&=\frac{G[5,49]-G[5,53]-G[5,54]}4
=\mathcal O^{(2)}(u,v,w),\\
H_1(w,u,v)&=\frac{G[5,50]-G[5,52]-G[5,54]}4
=\mathcal O^{(2)}(v,w,u).
\end{aligned}}
\]

The \(J_1\) map requires a period product:

\[
\boxed{\begin{aligned}
J_1(u,v,w)&=G[5,51]-8\zeta_2\Phi,\\
J_1(v,w,u)&=G[5,49]-8\zeta_2\Phi,\\
J_1(w,u,v)&=G[5,50]-8\zeta_2\Phi.
\end{aligned}}
\]

The correction is not fixed by the vanishing odd boundary value alone. For example, at \((1,1,1)\), the middle-variable coproduct of \(G[5,51]\) is \(24\zeta_4\), while the appendix gives \(J_1^{y_v}=-16\zeta_4\). Since \((\zeta_2\Phi)^{y_v}=2\zeta_2^2=5\zeta_4\) there, the shift is \(-8\zeta_2\Phi\). The complete calculation confirms the same identity for all nine first entries, not only at this reference point.

The three remaining supplied functions can also be recovered directly. With \(H_u=H_1(u,v,w)\), \(H_v=H_1(v,w,u)\), \(H_w=H_1(w,u,v)\),

\[
\begin{aligned}
G[5,52]&=\frac{G[5,50]+G[5,51]-G[5,49]}2-2(H_u+H_w-H_v),\\
G[5,53]&=\frac{G[5,49]+G[5,51]-G[5,50]}2-2(H_u+H_v-H_w),\\
G[5,54]&=\frac{G[5,49]+G[5,50]-G[5,51]}2-2(H_v+H_w-H_u).
\end{aligned}
\]

Substituting the \(J_1\) bridge expresses the right sides entirely in appendix functions and \(\zeta_2\Phi\). Thus the six \(H_1,J_1\) orientations do not require new weight-five primitives relative to the old generated algebra.

## New weight-five primitive

The required additional imports are the symmetric \(G_{\rm app}\) and

\[
K_u=K_1(u,v,w),\qquad K_v=K_1(v,w,u),\qquad K_w=K_1(w,u,v).
\]

They are independent modulo the old generated odd weight-five space and the three new products \(S_4\log u_i\). The following small coproduct argument establishes this claim.

Set \(T_i=C_i+C_{1-i}\). On any relation among the old functions, \(G_{\rm app},K_u,K_v,K_w\), and \(S_4\log u_j\), the operators \(D_mT_i\) annihilate every term except the last products, where

\[
D_mT_i(S_4\log u_j)=3\delta_{ij}\Phi.
\]

Hence the coefficients of the three new products must vanish. Next, the appendix rational entries

\[
K_1^u=-F_w+\log w\,\Phi,\qquad
K_1^w=-F_u+\log u\,\Phi
\]

and their cyclic images give

\[
\begin{pmatrix}D_mC_u\\D_mC_v\\D_mC_w\end{pmatrix}
(K_u,K_v,K_w)
=-\Phi\begin{pmatrix}1&1&0\\0&1&1\\1&0&1\end{pmatrix}.
\]

The matrix has determinant two. The same projection vanishes on the old generated space and \(G_{\rm app}\), so the three \(K\) coefficients vanish as well.

Finally, \(G_{\rm app}\) has no rational final entries. On the old 22-dimensional odd weight-five generated space, the exact common kernel of those six entries is

\[
\operatorname{span}\{G[5,52],G[5,53],G[5,54],\zeta_2\Phi\}.
\]

The double-\(y\) map is injective on its first three generators. The appendix \(G_{\rm app}^{y_i}\) are HPL and logarithm products, so every double-\(y\) entry of \(G_{\rm app}\) vanishes. An old representation could therefore only be a multiple of \(\zeta_2\Phi\), which has zero ordinary symbol. But the reverse coproduct word

\[
(y_u,1-u,u,1-u,u)
\]

has coefficient one in \(G_{\rm app}\). For example, the relevant HPL combination in \(G_{\rm app}^{y_u}\) is \(-2H_{3,1}^u+(H_2^u)^2/2=H_{2,2}^u\). Thus \(G_{\rm app}\) has a nonzero symbol and is also new.

Consequently the full imported odd weight-five generated span has dimension

\[
22+3\quad\text{new products}\quad+4\quad\text{new primitives}=29.
\]

This describes the exact enlargement provided by these appendix functions. It does not assert a completeness theorem for an unrestricted larger alphabet or a weight-six ansatz.

## Existing scalar kernels and moments

This bridge lets the old physical inputs be retained unchanged. For the weighted zero moment,

\[
\boxed{H_{00}:=\mathcal J_W(0,0)
=-\frac{H_1(v,w,u)}r.}
\]

For the unweighted normalized joint moments \(J_{pq}=[s^pt^q]\mathcal J(s,t)\), the established degree-zero through degree-two formulas become

\[
\begin{aligned}
rJ_{00}&=\Phi,\\
2rJ_{10}&=-F_u+F_w+\log(u/w)\Phi,\\
2rJ_{01}&=-F_u+F_v+\log(u/v)\Phi,\\
4rJ_{20}&=J_1(u,v,w)+8\zeta_2\Phi,\\
4rJ_{02}&=J_1(v,w,u)+8\zeta_2\Phi,\\
4rJ_{11}&=J_1(u,v,w)+J_1(v,w,u)-J_1(w,u,v)+8\zeta_2\Phi.
\end{aligned}
\]

These are translations of the existing normalized moment identities, not new branch choices. In particular, neither the \(-8\zeta_2\Phi\) appendix correction nor the argument rotation in \(H_{00}\) may be omitted during import.

## Exact record

[full-basis-normalization.py](full-basis-normalization.py) constructs the appendix HPL coproducts with argument \(1-u_i\), inserts its explicit \(F_1,H_1,J_1\) formulas, and compares period-decorated word signatures. All nine normalization identities have zero residual. It also records the small rational-final-entry kernel, the double-\(y\) rank, and the nonzero symbol witness for \(G_{\rm app}\). The results and source hashes are preserved in [full-basis-normalization.json](full-basis-normalization.json).

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/physical-log-moment/full-basis-normalization.py
```

Only weights at most five are used. No full weight-six differential fit, generic high-weight symbol construction, or modification of the existing primary data is involved.

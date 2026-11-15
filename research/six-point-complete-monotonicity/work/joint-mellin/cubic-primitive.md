# Primitive cubic candidate

Date: 2026-11-15. A fixed exact coproduct functional proves that the complementary basis function \(G[6,112]\) cannot be expressed using cyclic odd pentaladders and products of lower-weight hexagon functions. It therefore strengthens the [finite cubic ladder comparison](cubic-ladder.md) to a comparison modulo **all** such products. The [homogeneous branch classification](branch-class.md) now promotes the candidate's primitive image to the actual joint Mellin coefficient; full normalized vector equality is a stronger statement and is not asserted. The new derivation awaits independent review.

## Functional

Use the final-letter operators \(C_\ell\) of the supplied non-cosmic hexagon coproduct system. Define

\[
\mathfrak L(\ell_1,\ldots,\ell_6)
=[C_{\ell_1},[C_{\ell_2},[C_{\ell_3},[C_{\ell_4},[C_{\ell_5},C_{\ell_6}]]]]],
\]

where \([A,B]=AB-BA\) and operators act on a target from the right. Set

\[
\begin{aligned}
\Lambda_6={}&\mathfrak L(u,v,y_u,1-u,u,w)
+\mathfrak L(w,u,y_u,v,w,1-w)\\
&+2\mathfrak L(u,1-v,1-u,v,v,y_w)
+\mathfrak L(u,1-u,1-v,1-u,v,y_w)\\
&-\mathfrak L(w,y_w,y_w,1-u,y_u,v).
\end{aligned}
\]

Its exact row on the thirteen supplied odd weight-six functions is

\[
\boxed{
\bigl(\Lambda_6G[6,100],\ldots,\Lambda_6G[6,112]\bigr)
=(4,4,4,4,4,4,10,12,18,10,12,18,20).
}
\]

The six source-normalized cyclic ladder vectors from [cubic-ladder.json](cubic-ladder.json) are all annihilated. For example,

\[
\Lambda_6\left(G[6,100]-G[6,103]
-\tfrac12G[6,106]+\tfrac12G[6,109]\right)=0,
\]

and \(\Lambda_6(G[6,100]-G[6,103])/4=0\), with the cyclic analogues also zero. On the complementary basis function,

\[
\boxed{\Lambda_6G[6,112]=20\ne0.}
\]

## All lower products

The coproduct product rule is

\[
C_\ell(UV)=(C_\ell U)V+U(C_\ell V).
\]

Every \(C_\ell\) is a derivation of degree \(-1\), so each six-fold Lie commutator is a derivation of degree \(-6\), and so is their linear combination \(\Lambda_6\). If \(U,V\) have positive weights adding to six, both have weight below six. Therefore \(\Lambda_6U=\Lambda_6V=0\), and \(\Lambda_6(UV)=0\). The argument also covers products of more factors and zeta-valued factors. No restriction to a selected product pool is involved.

Consequently

\[
\boxed{
G[6,112]\notin\Omega^{\rm odd}_{\rm cyc,6}
+\operatorname{span}\{\text{products of positive weights below six, totaling six}\}.
}
\]

The spaces in this statement use constant scalar coefficients, as in the graded pure-function coproduct algebra.

## Candidate consequence

Let \(r=\sqrt\Delta\). The exact comparison already established in [cubic-ladder.md](cubic-ladder.md) is

\[
rT^{\rm cand}_{03}=-\frac18A_1,
\]

\[
rT^{\rm cand}_{12}
=-\frac3{16}A_1-\frac1{16}A_2+\frac1{16}A_3
-\frac1{32}G[6,112],
\]

where the \(A_i\) are cyclic copies of \(\mathcal O^{(1)}_3\). Thus

\[
\boxed{
\Lambda_6(rT^{\rm cand}_{03})=0,
\qquad
\Lambda_6(rT^{\rm cand}_{12})=-\frac58.
}
\]

This proves a genuine new primitive direction in the cubic Horn candidate. A correction proportional to \(\zeta_3\Phi_6\) in the scalar candidate becomes \(\zeta_3\widetilde\Phi_6\) after multiplication by \(r\), and is annihilated. The same is true of any other lower-weight product correction. Therefore such corrections cannot remove the candidate's primitive obstruction.

The [branch-class theorem](branch-class.md) supplies the missing function-level control for primitive comparison. It classifies every homogeneous correction in the normal-crossing power-log class as a constant combination of normalized local monodromies of \(\Phi_6\). After multiplication by \(r\), their kinematically varying factors have weight at most three. The length-six functional annihilates every such correction. Therefore the actual normalized joint integral satisfies

\[
\boxed{\Lambda_6(rJ_{12})=-\frac58.}
\]

The [boundary normalization](cubic.md), [Mellin–Barnes branch](mellin-barnes.md), and [purity argument](purity.md) remain relevant to full normalized function identities. This primitive theorem does not omit or determine all their lower-product constants, and it is not a sign test for the amplitude.

## Exact reproduction

[cubic_primitive.py](cubic_primitive.py) evaluates the five fixed commutators with rational arithmetic and records the row, the six ladder zeros, and both candidate values in [cubic-primitive.json](cubic-primitive.json). It reads the existing sparse author system and the exact cubic ladder map; their hashes are included in the output.

```sh
uv run research/six-point-complete-monotonicity/work/joint-mellin/cubic_primitive.py
```

The reproduction contains no search over commutators, no full-symbol expansion, and no numerical dimension fitting.

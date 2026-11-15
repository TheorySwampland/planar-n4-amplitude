# Three-loop derivative exploration

Research date: 2026-11-15. This note supplies the exact three-loop derivative decomposition and an obstruction to one narrow kernel ansatz. The subsequent [complete three-loop proof](three-loop-cm.md) uses the larger ladder representation, the combined Mellin kernel, full counterterm domination, and boundary transport. The derivations remain pending independent review.

## Exact input

The [official Steinmann repository](https://s3df.slac.stanford.edu/people/lance/Steinmann/index.html) supplies the non-cosmic BDS-like amplitude through five loops via a 1.4 MB coproduct file. The unchanged local copy is [hexagon_coproducts_5loops.m](three-loop/hexagon_coproducts_5loops.m). Its header identifies `euvw[L]` with the MHV coefficient in the convention \(g^2=\lambda/(16\pi^2)\). Consequently the task's coefficient is

\[
\mathcal E^{(3)}=\frac18\,\mathtt{euvw[3]},\qquad a=2g^2.
\]

The file defines pure functions \(G_{W,N}\) through their final-letter coproducts and values at \((1,1,1)\). For a weight-\(W\) expression \(F\), write \(C_sF=F^s\), so

\[
dF=\sum_sF^s\,d\log s,
\qquad
s\in\{u,v,w,1-u,1-v,1-w,y_u,y_v,y_w\}.
\]

The function \(G_{3,13}\) is \(\widetilde\Phi_6=\sqrt\Delta\,\Phi_6\), and \(G_{4,23},G_{4,24},G_{4,25}\) are twice the three cyclic double pentagons. These identifications are explicitly given in the source header.

## First derivative

Set

\[
\epsilon=1-u-v-w,\qquad\Delta=\epsilon^2-4uvw,
\qquad F_u=C_{y_u}\mathcal E^{(3)},
\]

with analogous definitions of \(F_v,F_w\). Exact extraction gives

\[
\begin{aligned}
64F_u={}&G_{5,49}+2G_{5,50}+G_{5,51}+3G_{5,52}+4G_{5,53}+3G_{5,54},\\
64F_v={}&G_{5,49}+G_{5,50}+2G_{5,51}+3G_{5,52}+3G_{5,53}+4G_{5,54},\\
64F_w={}&2G_{5,49}+G_{5,50}+G_{5,51}+4G_{5,52}+3G_{5,53}+3G_{5,54}.
\end{aligned}
\]

The final-entry identity \(C_{1-u}\mathcal E^{(3)}=-C_u\mathcal E^{(3)}\) holds exactly in this file. Differentiating the alphabet therefore gives the ordinary derivative identity

\[
\boxed{
\partial_u\mathcal E^{(3)}
=\frac{C_u\mathcal E^{(3)}}{u(1-u)}
+\frac{\epsilon}{u\sqrt\Delta}F_u
+\frac{1-u-v+w}{(1-u)\sqrt\Delta}F_v
+\frac{1-u+v-w}{(1-u)\sqrt\Delta}F_w.
}
\]

The full exact coefficient vector for \(C_u\mathcal E^{(3)}\), which uses both signs in the published basis, is retained in [coproduct.json](three-loop/coproduct.json). Subsequent [enveloping](ladder-kernel.md) and [physical](physical-ladder.md) kernel proofs establish CM of the scalar combinations \(F_i/\sqrt\Delta\). The algebraic factors and the other amplitude terms must still be combined before this can imply the requested signs.

Even the algebraic factors require care. For example, on the target region \(P\),

\[
A=\frac{\epsilon}{u\sqrt\Delta}>0,
\qquad
\partial_v A=\frac{2w(1-u+v-w)}{\Delta^{3/2}}>0.
\]

Thus \(A\) is not completely monotone in \(v\). A sum of positive terms in this coproduct representation would not by itself prove the required derivative inequalities. The apparent discriminant singularities must be combined with the odd functions before a useful positive-integral argument is possible.

## Product obstruction

Exact iterated extraction gives

\[
\boxed{C_{y_u}C_{y_u}F_u=\frac9{32}\widetilde\Phi_6\ne0.}
\]

Also,

\[
C_{y_u}C_{y_v}F_u=C_{y_u}C_{y_w}F_u
=\frac{15}{64}\widetilde\Phi_6.
\]

The symbol of \(\widetilde\Phi_6\) contains exactly one \(y\) letter. Every weight-two hexagon function has no \(y\) letters. A product of these functions therefore has at most one \(y\) letter in each symbol word, by the shuffle product. The displayed coproduct proves that \(F_u\) has symbol words with three \(y\) letters.

**Exact conclusion:** \(F_u\) cannot be a constant linear combination of products \(\widetilde\Phi_6\,H_2\), where \(H_2\) is a weight-two hexagon function, including zeta-valued constants. This rules out the simplest direct reuse of the scalar hexagon kernel. It does not rule out iterated integrations, additional ladder kernels, cancellations between derivative sectors, or more general representations with kinematic prefactors.

## Ladder containment

The broader ladder route remains viable. [Caron-Huot–Dixon–von Hippel–McLeod–Papathanasiou, arXiv:1806.01361v2, section 5.6 and its dimension table](https://arxiv.org/html/1806.01361v2) shows that the cyclic completion \(\Omega_{\rm cyc}\) of the double-pentaladder function space contains all six parity-odd weight-five hexagon functions. Thus all three \(F_i\) lie in that ladder space. The product obstruction above is not a non-ladder obstruction.

The indexing matters: the odd ladder \(\mathcal O^{(L)}\) has weight \(2L+1\). The weight-five odd ladder is \(\mathcal O^{(2)}\), related to the three-loop even ladder by

\[
\left(\Omega^{(3)}\right)^{y_u}
=\left(\Omega^{(3)}\right)^{y_v}
=\frac12\mathcal O^{(2)}.
\]

Each orientation has two odd basis functions at weight five, denoted \(\mathcal O_2^{(1)}\) and \(\mathcal O_0^{(2)}\) in that source. Their three cyclic orientations span the six-dimensional odd sector above. The following finite coefficient map was obtained exactly.

Let \(P_i\) and \(Q_i\), \(i=1,2,3\), be the cyclic copies of \(\mathcal O_2^{(1)}(u,v,w)\) and \(\mathcal O_0^{(2)}(u,v,w)\), respectively. Let \(O_i\) be the corresponding copies of the physical ladder \(\mathcal O^{(2)}\). Then

\[
(P_1,P_2,P_3)=(-G_{5,49},-G_{5,50},-G_{5,51}),
\]

\[
Q_1=-\frac{G_{5,53}+G_{5,54}}4,\qquad
Q_2=-\frac{G_{5,52}+G_{5,54}}4,\qquad
Q_3=-\frac{G_{5,52}+G_{5,53}}4,
\]

\[
O_i=Q_i-\frac14P_i.
\]

The actual amplitude component is therefore

\[
\boxed{
F_u=-\frac18O_1-\frac1{16}O_2-\frac18O_3
-\frac3{64}(P_1+P_2+P_3).
}
\]

Equivalently,

\[
F_u=-\frac18Q_1-\frac1{16}Q_2-\frac18Q_3
-\frac1{64}(P_1+2P_2+P_3).
\]

These equations use the task's \(a^3\) convention throughout; the corresponding identities for raw `euvw[3]` are eight times larger.

The map follows from the source's recursive coproduct relations, not from a numerical fit. In the alphabet \(m_u=(1-u)/u\), and cyclic, the function \(Q_1\) has all three \(m_i\) coproducts zero. Its iterated coproducts obey

\[
C_{y_u}C_{y_w}Q_1=C_{y_v}C_{y_w}Q_1
=-\frac12\widetilde\Phi_6,\qquad
C_{y_w}C_{y_w}Q_1=0.
\]

These are consequences of the relations labeled `Omega space` and `Omega space remaining`: the extra \(\kappa\) functions have no \(y\) coproducts, and \(\mathcal O_0^{(1)}=-\widetilde\Phi_6\). Independently, the physical ladder satisfies \(C_{y_w}O_1=\Omega^{(2)}=G_{4,23}/2\), from `OLcsummary`. Each set of constraints determines a unique coefficient vector within the six-dimensional odd weight-five space. Cyclic constraints give the other four vectors. Finally `IntegralsInBasis`, the Catalan-weighted relation between physical ladders and the enveloping basis, gives \(P_i=4(Q_i-O_i)\).

The exact script solves these linear systems for all three orientations and returns zero for the displayed amplitude decomposition residual. This replaces the failed product-only ansatz by a concrete finite sum of ladder-space functions. The later [positive kernel proofs](physical-ladder.md) now establish the signs of the scalar combinations obtained after dividing by \(\sqrt\Delta\); this conclusion uses their integral representations, not membership in the linear span alone. In particular, the source convention includes \(\mathcal O^{(1)}=-\widetilde\Phi_6\).

## Signed logarithm coefficient

Subsequent exploration [analytically refuted CM of $h_3$](three-loop-mixed.md) near the origin. The identities and representation obstruction below remain valid, but they no longer describe a candidate proof that this logarithmic coefficient is CM. The requested amplitude proposition is still open.

Define the signed logarithm coefficient

\[
h_3=-[a^3]\log\mathcal E
=-\mathcal E^{(3)}+\mathcal E^{(1)}\mathcal E^{(2)}
-\frac13(\mathcal E^{(1)})^3.
\]

The one-loop amplitude has no \(y\) coproduct, while exact extraction gives

\[
\mathcal E^{(1)}=-\frac12Y,\qquad
C_{y_u}\mathcal E^{(2)}=-\frac14\widetilde\Phi_6.
\]

The Leibniz rule therefore gives the finite identity

\[
\boxed{
C_{y_u}h_3=-F_u+\frac18Y\widetilde\Phi_6
=\frac18O_1+\frac1{16}O_2+\frac18O_3
+\frac3{64}\sum_iP_i+\frac18Y\widetilde\Phi_6.
}
\]

The additional product does not absorb the \(P_i\) contribution into a constant linear combination of physical odd ladders. There is a short exact obstruction stronger than a failed linear solve. Define

\[
\mathscr D=(C_u+C_{1-u})C_u.
\]

The supplied coproduct tables imply

\[
\mathscr D G_{5,n}=0\qquad(49\le n\le54).
\]

Indeed \(C_uG_{5,n}\) is a linear combination of \(G_{4,26}\) and \(G_{4,27}\), and both satisfy \((C_u+C_{1-u})G_{4,n}=0\). In contrast, \(C_uY=\log u\), \(C_u\widetilde\Phi_6=C_{1-u}\widetilde\Phi_6=0\), so

\[
\mathscr D(Y\widetilde\Phi_6)=\widetilde\Phi_6,
\qquad
\boxed{\mathscr D(C_{y_u}h_3)=\frac18\widetilde\Phi_6\ne0.}
\]

Hence \(C_{y_u}h_3\) lies outside the entire six-dimensional odd Steinmann ladder span under constant coefficients. In particular it cannot simplify to a constant linear combination of the three physical \(O_i\). This is only a failure of that representation ansatz.

For sign analysis the extra term may help: after division by \(\sqrt\Delta\), it is \(Y\Phi_6/8\), a product of functions already proved nonnegative and completely monotone on \((0,1)^3\). Leaving the Steinmann function space when taking the logarithm therefore creates no obstruction to complete monotonicity. The exact script retains both the zero identity residual and the nonzero obstruction value.

## Reproduction

Run

```sh
WolframKernel -script research/six-point-complete-monotonicity/work/three-loop/coproduct.wl
```

The script extracts the nine first coproducts, the stated iterated odd coproducts, the unique ladder basis map, the amplitude and logarithm identity residuals, the logarithm span obstruction, and the algebraic prefactor derivative, retaining exact rational coefficients. Its output is [coproduct.json](three-loop/coproduct.json).

The input file was downloaded from `https://s3df.slac.stanford.edu/people/lance/Steinmann/hexagon_coproducts_5loops.m` on 2026-11-15. Its SHA-256 is `337fa11cb69400d82eafcd3318086198e6da4b151fdfcf7eb90e6aa6e1454b72`. The new algebraic deductions are pending independent review.

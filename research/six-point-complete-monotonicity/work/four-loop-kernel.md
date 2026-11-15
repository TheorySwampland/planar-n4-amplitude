# Four-loop bulk kernel extraction

Research date: 2026-11-15. The prescribed four-loop amplitude has a genuinely new odd weight-seven sector: cyclic physical and enveloping double-pentaladders, even supplemented by arbitrary products of lower-weight functions, do not span its odd first coproduct. A finite primitive coproduct witness proves this and survives in the actual support-three ordinary derivative. This note records that derivative, a source-normalized ladder decomposition with an explicit sixteen-term residual, and the resulting new-function requirement. It does not prove or refute four-loop amplitude complete monotonicity. The derivation has not been independently reviewed.

## Exact input and normalization

Use the unchanged ancillary file [hexagon_coproducts_5loops.m](three-loop/hexagon_coproducts_5loops.m) from the [official Steinmann amplitude repository](https://s3df.slac.stanford.edu/people/lance/Steinmann/index.html), accompanying [Caron-Huot, Dixon, McLeod and von Hippel, arXiv:1609.00669](https://arxiv.org/abs/1609.00669). Its header defines `euvw[L]` as the noncosmic BDS-like MHV coefficient in the coupling \(g^2=\lambda/(16\pi^2)\). Therefore

\[
\mathcal E^{(4)}=\frac1{16}\mathtt{euvw[4]},\qquad a=2g^2.
\]

The raw exact export [system-exact.json](four-loop-scan/system-exact.json) retains all 72 supplied weight-eight functions. The [extraction script](four-loop-kernel/extract.py) uses that export with exact rational arithmetic; [first-coproduct.json](four-loop-kernel/first-coproduct.json) records both source hashes, the amplitude vector, the inferred parity of every basis element, and all nine final-letter coproducts. It does not use the projected numerical system or a continuation of amplitude values.

The supplied basis has 225 weight-seven functions. Thirty are parity odd, \(G_{7,n}\) for \(196\le n\le225\). Each of the three odd first coproducts of \(\mathcal E^{(4)}\) uses 26 of these functions. The unusually large coefficient of \(G_{7,196}\) is a property of the source basis; its sign or magnitude alone has no invariant positivity meaning.

## Ordinary support-three derivative

Write \(C_sF=F^s\) for the final-letter coproduct, so \(dF=\sum_s(C_sF)d\log s\). Put

\[
\epsilon=1-u-v-w,\qquad
\Delta=\epsilon^2-4uvw,\qquad r=\sqrt\Delta,
\]

\[
F_u=C_{y_u}\mathcal E^{(4)},\quad
F_v=C_{y_v}\mathcal E^{(4)},\quad
F_w=C_{y_w}\mathcal E^{(4)},\qquad
H_i=-\frac{F_i}{r}.
\]

The source has the exact final-entry identity

\[
C_{1-u}\mathcal E^{(4)}=-C_u\mathcal E^{(4)},
\]

and its cyclic images. Thus

\[
-\partial_u\mathcal E^{(4)}
=-\frac{C_u\mathcal E^{(4)}}{u(1-u)}
+\frac\epsilon uH_u
+\frac{\epsilon+2w}{1-u}H_v
+\frac{\epsilon+2v}{1-u}H_w.
\]

Define the even-entry contribution

\[
B_u=-\frac{\partial_v\partial_w(C_u\mathcal E^{(4)})}{u(1-u)}.
\]

Ordinary differentiation then gives the exact target identity

\[
\boxed{
\begin{aligned}
-\mathcal E^{(4)}_{uvw}={}&B_u
+\frac{\epsilon H_{u,vw}-H_{u,v}-H_{u,w}}u\\
&+\frac{(\epsilon+2w)H_{v,vw}+H_{v,v}-H_{v,w}}{1-u}\\
&+\frac{(\epsilon+2v)H_{w,vw}-H_{w,v}+H_{w,w}}{1-u}.
\end{aligned}}
\tag{1}
\]

This is the sign required for the full-support three-variable sector of the four-loop CM claim. Complete monotonicity of \(-\mathcal E^{(4)}_{uvw}\) would give every target derivative with all three indices positive. The expression preserves the same scalar normalization of the odd functions used successfully at three loops, removing the explicit discriminant factors from the outer differential operator. This bulk question is separate from the stronger claim that every nonzero derivative has its required sign on the cube: [the four-loop boundary calculation](four-loop-line.md) refutes that stronger extension outside the target domain.

The independent ordinary-alphabet calculation in [ordinary.wl](four-loop-kernel/ordinary.wl) differentiates the actual amplitude three times, including derivatives of rational coefficients and of \(r\). It returns zero for the difference between that result and (1), recorded in [ordinary-summary.json](four-loop-kernel/ordinary-summary.json). The full expressions are retained as [ordinary-mixed.json](four-loop-kernel/ordinary-mixed.json) and [even-mixed.json](four-loop-kernel/even-mixed.json).

| Contribution | Weight and parity support | Number of basis functions |
| --- | --- | --- |
| \(-\mathcal E^{(4)}_{uvw}\) | Odd weight 7 | 28 |
| Same target | Even weight 6; odd weight 6 | 98; 13 |
| Same target | Even weight 5; odd weight 5 | 48; 6 |
| \(B_u\) | Odd weight 6; even weight 5; odd weight 5 | 13; 47; 6 |

The 28 highest-weight odd functions have indices \(196,\ldots,223\). This is an exact finite differential reduction, not a claim that these source-basis terms have separate signs. The rational-coefficient expansion retains apparent discriminant denominators; a useful kernel proof must regroup them with the functions, as at three loops.

## First ladder obstruction

The ladder comparison uses the \(a,b,c\) alphabet of [Caron-Huot, Dixon, von Hippel, McLeod and Papathanasiou, arXiv:1806.01361v2](https://arxiv.org/abs/1806.01361), whose source is retained in [omega.tex](two-loop/source/1806.01361v2/omega.tex). Its cyclic odd double-pentaladder space at weight seven has dimension nine. Here \(a=u/(vw)\), \(b=v/(uw)\), \(c=w/(uv)\), and \(m_u=(1-u)/u\), with cyclic analogues. In particular,

\[
C_b=-\frac12(C_u+C_{1-u}+C_w+C_{1-w}).
\]

Every odd function in the cyclic ladder space has

\[
C_aF=C_bF=C_cF=0.
\]

In contrast, direct extraction from the actual four-loop amplitude gives

\[
\boxed{[G_{6,100}]\,C_b C_{y_u}\mathcal E^{(4)}=-\frac1{512}.}
\tag{2}
\]

In the ordered odd weight-six basis \(G_{6,100},\ldots,G_{6,112}\), the entire nonzero coefficient vector is

\[
C_bF_u=\frac1{1024}
(-2,-2,2,-2,-2,2,-1,1,-1,1,-1,-1,1).
\]

The vector notation denotes the corresponding linear combination of these thirteen functions. Thus the odd first coproduct cannot be a constant linear combination of cyclic physical and enveloping double-pentaladders alone. This first obstruction by itself would not exclude additional products of lower-weight functions; the primitive witness below closes that distinction.

There is also a high-y-depth requirement:

\[
\boxed{C_{y_u}^{\,4}F_u=-\frac{25}{64}\widetilde\Phi_6\ne0.}
\tag{3}
\]

Since \(\widetilde\Phi_6\) has a one-y-letter symbol, (3) proves a genuine five-y-letter sector. Products of the scalar hexagon with weight-four even functions, or of the known odd weight-five functions with weight-two functions, cannot supply that sector by themselves. Higher odd ladders can supply five-y-letter terms, so this is a requirement on the decomposition rather than a separate non-ladder obstruction.

## Full-function ladder decomposition

[The finite ladder construction](four-loop-kernel/ladder-span.md) implements the source's complete indexed coproduct recursion and its \((1,1,1)\) boundary values through weight seven. It identifies the three functions

\[
\mathcal O^{(1)}_4,\qquad \mathcal O^{(2)}_2,\qquad\mathcal O^{(3)}_0
\]

in each cyclic orientation. All nine vectors have exact rank nine. The physical odd three-loop ladder is

\[
\mathcal O^{(3)}=\mathcal O^{(3)}_0
-\frac14\mathcal O^{(2)}_2+\frac18\mathcal O^{(1)}_4.
\]

The established physical-kernel theorem applies to this combination. It does not by itself supply separate signs for every indexed basis function.

Let \(L_{ir}\) denote these three indexed functions, with \(r=1,2,3\) in the displayed order, and \(i=1,2,3\) the orientations \((u,v;w),(v,w;u),(w,u;v)\). Matching the nine pivot coordinates \(G_{7,196},\ldots,G_{7,204}\) gives

\[
F_u=\sum_{i,r=1}^3 c_{ir}L_{ir}+R_u,
\qquad
(c_{ir})=\frac1{24064}
\begin{pmatrix}
1690&6572&24032\\
-1455&7512&-93904\\
-1267&6196&-69840
\end{pmatrix}.
\tag{4}
\]

Writing \(g_n=G_{7,n}\), the explicit residual is

\[
\begin{aligned}
48128R_u={}&-3098g_{205}-3051g_{206}-47g_{207}-1549g_{209}
+1502g_{210}-1737g_{211}\\
&-1549g_{212}+1502g_{213}-1737g_{214}-94g_{215}
+94g_{216}+94g_{217}\\
&+47g_{218}-94g_{219}+141g_{220}-47g_{222}.
\end{aligned}
\tag{5}
\]

Cyclic permutation gives corresponding identities for \(F_v,F_w\). The full exact vectors, projection convention, and source-normalized functions are retained in [ladder-map.json](four-loop-kernel/ladder-map.json) and [ladder-residual.m](four-loop-kernel/ladder-residual.m). The projection is a reproducible coordinate choice, not a positive or physically preferred decomposition. It isolates the finite new targets \(-R_i/r\) in (1), with all normalization constants fixed.

## Obstruction including every lower-weight product

Use \([A,B]=AB-BA\), with the rightmost operator acting first. Define

\[
\boxed{
\Lambda=[C_u,[C_{1-u},[C_{1-v},[C_{1-u},[C_v,[C_v,C_{y_w}]]]]]].
}
\tag{6}
\]

Every \(C_s\) is a derivation on the graded pure-function algebra, by the coproduct product rule. A commutator of derivations is a derivation, and \(\Lambda\) lowers weight by seven. It therefore annihilates every product of lower positive-weight functions totaling seven: it kills each factor separately. This includes zeta-valued products and is not restricted to a selected list of product candidates.

The exact certificate in [odd-structure.md](four-loop-kernel/odd-structure.md) gives

\[
\Lambda(L)=0\quad\text{for all }L\in\Omega_{{\rm cyc},7}^{\rm odd},
\qquad
\boxed{(\Lambda F_u,\Lambda F_v,\Lambda F_w)=\frac1{256}(-1,1,0).}
\tag{7}
\]

The vanishing holds on a ten-dimensional constraint-defined extension of the nine-dimensional ladder space. Hence \(F_u\) lies outside the sum of the cyclic ladder space and all lower-weight products. This is a constant-coefficient pure-function span statement; it does not exclude new integral transformations or more general functional representations.

The cyclic rotations of \(\Lambda\) give the rank-two matrix

\[
\frac1{256}
\begin{pmatrix}-1&1&0\\0&-1&1\\1&0&-1\end{pmatrix}.
\]

At least two independent new cyclic weight-seven classes are therefore required modulo the ladder and product subspace. In particular, adding arbitrary lower-loop amplitude products cannot eliminate the residual requirement in (4).

## Survival in the ordinary bulk target

The primitive certificate also acts on the weight-seven function sector of the exact ordinary derivative, holding its algebraic coefficients fixed. [odd-top.json](four-loop-kernel/odd-top.json) records

\[
\boxed{
\Lambda_7\!\left[-\mathcal E^{(4)}_{uvw}\right]
=-\frac{(u-v)\left[\epsilon(\epsilon+3w)+2uvw\right]}
{64\sqrt\Delta\,\Delta^2}.
}
\tag{8}
\]

Here \(\Lambda_7\) is this formal highest-weight projection, not an ordinary differential operator acting on rational prefactors. On \(P\), the square bracket is strictly positive. Thus the new sector survives for every \(u\ne v\); cyclic witnesses collectively detect every off-diagonal point. They vanish on the diagonal, so symmetric numerical diagnostics cannot reveal this structural obstruction.

The sign of (8) is not a derivative sign of the amplitude. It shows that the highest-weight functional requirement does not disappear after taking the actual support-three derivative. No amplitude counterexample follows from it.

## Next kernel requirement

Equation (1), with (4) and (5), is an exact finite starting point for a new kernel representation: three cyclic residuals \(-R_i/\sqrt\Delta\), known ladder combinations, and the explicit lower-weight term \(B_u\). The [all-order combined Mellin theorem](combined-mellin-family.md) proves CM of every correctly normalized combined even moment, including the fourth moment relevant to a weight-seven ladder sector. It cannot remove the new primitive sector detected by (6)–(8).

The next bulk task is a representation or differential recursion for these explicit residual classes, retaining their compensation with \(B_u\). Extending the three-loop ladder coefficients and multiplying positive lower-loop kernels cannot span the required pure functions. The residual is fully specified by the supplied coproducts and boundary values; its positivity and a suitable integral representation remain open.

The proposed two-parameter Mellin insertion on the three odd projective parameters has now been [excluded as a source of the missing classes](joint-mellin/identification.md): all three primitive witnesses vanish on its entire quartic family, including the raw positive representatives, while remaining nonzero on the amplitude. This exclusion includes arbitrary lower-weight products and uses the physical branch, not just a parameter-level dimension count.

The [conditional simplex repair](four-loop-simplex.md) shows why the separate pure-derivative cube failure does not obstruct the bulk strategy. It absorbs the finite bad boundary coefficients using the simplex condition. A successful representation of the actual bulk derivative would therefore address the remaining four-loop condition without imposing the false stronger pure-derivative cube theorem.

A concrete next candidate retains a physical rung together with a quadratic logarithmic insertion. Using the common measure of [hexagon-weight.md](hexagon-weight.md), let \(W_i\) be the three cyclic copies of the nonnegative physical weight \(W_1\), and let \(\ell_j\) be the three cyclic log ratios \(\log(\alpha_3/\alpha_5)\), \(\log(\alpha_1/\alpha_3)\), and \(\log(\alpha_5/\alpha_1)\). The nine raw kernels

\[
\mathcal K_{ij}=2\int d\mu_\alpha\,
\frac{W_i(\alpha)\,\ell_j(\alpha)^2}{F(\alpha;u,v,w)^3},
\qquad i,j=1,2,3,
\]

are CM scalar functions by the positive measure and affine denominator. Their expected pure weight is seven, but purity and their primitive images still require derivation. The physical weight supplies additional differential source terms, making the fixed witnesses above a useful first test before attempting an amplitude reconstruction. No dimension match or amplitude identification is asserted for this family.

# Lagrangian insertion route

Status: exact reduction and a candidate geometric reorganization, 2026-11-15. The signed logarithmic-CM sufficient condition considered below has subsequently been [refuted at three loops](../three-loop-mixed.md). A viable amplitude argument must retain the product terms in $a\partial_a\mathcal E=\mathcal E\mathcal K$, together with the **subtracted** insertion integral and independent cross-ratio derivatives.

## Exact normalization reduction

For a null Wilson loop, define the full coupling-dependent insertion observable

\[
F_n(x_0;x_1,\ldots,x_n;a)
=\pi^2\frac{\langle W_n\mathcal L(x_0)\rangle}{\langle W_n\rangle}.
\]

The Lagrangian-insertion relation is

\[
a\partial_a\log\langle W_n\rangle
=\int\frac{d^{4-2\epsilon}x_0}{i\pi^{2-\epsilon}}F_n(x_0;a).
\]

The insertion is finite for separated \(x_0\), but its final \(x_0\) integration is divergent and requires the displayed regulator. The reference derives this relation and identifies the final divergence with the Wilson-loop cusp divergence. A constant rescaling between \(a\) and a source's coupling leaves the Euler derivative \(a\partial_a\) unchanged. Here \(F_n(x_0;a)\) means the full observable expressed in the task's coupling, avoiding any ambiguous loop-index or prefactor conversion in individual ancillary conventions. [Chicherin–Henn–Trnka–Zhang, arXiv:2410.11456v1, section 2, equations (2.3)–(2.7)](https://arxiv.org/html/2410.11456v1#S2).

Choose the Wilson-loop BDS reference \(W_{6,\mathrm{BDS}}\), including its finite constants and regulator identification, so that

\[
R_6=\lim_{\epsilon\to0}
\left(\log\langle W_6\rangle-\log W_{6,\mathrm{BDS}}\right)
\]

is exactly the remainder in the authoritative problem, with vanishing adjacent-collinear limit. Define

\[
\begin{aligned}
\mathcal K(u,v,w;a)
={}&\lim_{\epsilon\to0}\left[
\int\frac{d^{4-2\epsilon}x_0}{i\pi^{2-\epsilon}}F_6(x_0;a)
-a\partial_a\log W_{6,\mathrm{BDS}}
\right]\\
&-\frac{a\gamma_K'(a)}8Y(u,v,w).
\end{aligned}
\]

Then, with the subtraction performed before taking the limit,

\[
\boxed{\mathcal K=a\partial_a\log\mathcal E.}
\]

This formula keeps the prescribed finite normalization. Writing \(\mathcal K=\sum_{L\ge1}a^L K_L\), a sufficient all-loop condition is

\[
(-1)^{L+|\alpha|}\partial^\alpha K_L\ge0
\qquad\text{on }P.
\]

Indeed, \((-1)^L[a^L]\log\mathcal E=(-1)^LK_L/L\), and the previously recorded positive Bell-polynomial closure then proves the desired amplitude statement. This is a sufficient route, not a replacement of the target by its logarithm.

For this amplitude the sufficient condition is false already at $L=3$, by the exact origin asymptotic in [the mixed-derivative note](../three-loop-mixed.md). The identity for $\mathcal K$ remains exact; positivity must be sought after including its multiplication by $\mathcal E$. The connected-graph discussion below is a candidate reorganization of those ingredients, not a claim that the false condition on $K_3$ can be recovered.

For derivatives involving two distinct cross ratios, the explicit \(Y\) term vanishes, since \(Y\) is a sum of three univariate functions. This removes one known finite term, but does not by itself remove the regulated BDS subtraction or justify differentiating under the divergent integral.

## Obstruction to killing the subtraction

The BDS-like reference depends only on adjacent two-particle invariants. One might therefore try to keep all six such invariants fixed while differentiating the insertion integral in \(u,v,w\). This cannot realize all three independent derivatives within generic physical four-dimensional six-point kinematics.

Let

\[
s_i=(p_i+p_{i+1})^2\quad(i=1,\ldots,6),\qquad
t_i=(p_i+p_{i+1}+p_{i+2})^2\quad(i=1,2,3).
\]

The nine cyclic invariants satisfy the four-dimensional relation

\[
\det(2p_i\cdot p_j)_{i,j=1}^{5}=0.
\]

They therefore supply only eight independent coordinates. After fixing six generic \(s_i\), only two independent directions remain. In contrast, the task requires three independent cross-ratio directions, with

\[
u=\frac{s_1s_4}{t_1t_3},\qquad
v=\frac{s_2s_5}{t_2t_1},\qquad
w=\frac{s_3s_6}{t_3t_2}.
\]

Thus a proof using this shortcut would need a justified extension away from the Gram hypersurface, or an explicit conformal frame and the associated subtraction derivatives. This dimension count is an obstruction to the proposed shortcut, not to the conjecture. The primary six-point insertion calculation states the nine-invariant description and its Gram reduction to eight; it also supplies only a symbol-level two-loop insertion, with the beyond-symbol completion left as a future step. Those missing terms matter for sign questions. [Carrôlo–Chicherin–Henn–Yang–Zhang, arXiv:2505.01245v1, sections 2.1 and 4](https://arxiv.org/html/2505.01245v1).

There is a second domain issue. Geometric positivity restricts the insertion line \(AB_0\) to the one-loop Amplituhedron region. The remaining Minkowski/Feynman integration contour is not that region. A proof needs a contour or Feynman-parameter representation whose measure and differentiated integrand have definite signs. A nondegenerate real Euclidean null polygon does not exist, so a naive Wick rotation with all external vertices kept real Euclidean cannot supply such a representation.

## Connected graph reorganization

The logarithmic integrand has the exact connected negative-geometry expansion

\[
\widetilde\Omega_L
=\sum_{G\ \mathrm{connected}}(-1)^{|E(G)|}\Omega_G.
\]

Each edge imposes \(\langle AB_iAB_j\rangle<0\), while individual loop lines obey the one-loop Amplituhedron conditions. At fixed \(L\), connected graphs can have both edge parities, so termwise positivity of the individual integrated geometries would not alone settle the sum. [Chicherin–Henn–Trnka–Zhang, equation (2.10)](https://arxiv.org/html/2410.11456v1#S2).

A potentially useful reorganization comes from the connected-graph identity in repulsive-gas cluster expansions. Let \(\chi_e\) be the indicator that a given pair of loop lines satisfies the negative inequality. A Penrose partition scheme partitions connected graphs into Boolean intervals \([T,R(T)]\) indexed by spanning trees. Therefore the elementary indicator-function identity is

\[
\begin{aligned}
\sum_{G\ \mathrm{connected}}(-1)^{|E(G)|}\prod_{e\in G}\chi_e
={}&(-1)^{L-1}\sum_{T\ \mathrm{tree}}
\prod_{e\in T}\chi_e
\prod_{e\in R(T)\setminus T}(1-\chi_e).
\end{aligned}
\]

Every term on the right has the same overall sign. The proof is finite: group the connected graphs into their Boolean intervals, factor out the \(L-1\) tree edges, and sum independently over each optional edge. The underlying tree-graph identity and its alternating-sign consequence for repulsive systems are given in [Scott–Sokal, *The repulsive lattice gas, the independent-set polynomial, and the Lovász local lemma*, section 2](https://people.maths.ox.ac.uk/~scott/Papers/lovasz.pdf).

At three loops an explicit example is

\[
\begin{aligned}
&\chi_{12}\chi_{13}+\chi_{12}\chi_{23}+\chi_{13}\chi_{23}
-\chi_{12}\chi_{13}\chi_{23}\\
&\hspace{1em}=\chi_{12}\chi_{13}(1-\chi_{23})
+\chi_{12}\chi_{23}+\chi_{13}\chi_{23}.
\end{aligned}
\]

The negative triangle term has become an extra **positive** mutual constraint in the first tree cell. This suggests studying mixed-sign tree cells instead of bounding the original negative triangle against the three chains.

The indicator identity is proved, but its desired physical consequence remains conditional. One needs:

* A canonical-form valuation on the resulting mixed-sign cells, with orientations and subdivisions under control, so that the indicator regrouping becomes a valid canonical-form identity.
* A sign-preserving integration representation for those forms on the actual Feynman contour, including the final insertion integration.
* A subtraction matching \(\mathcal K\) above, and a representation stable under every independent \(u,v,w\) derivative.

Canonical forms are not indicator densities, so the first displayed indicator sign must not be promoted directly to a sign of the physical loop integral. Likewise, scalar positivity of the regrouped result would not establish complete monotonicity. The advantage of the proposed reorganization is precise: it can remove the graph-edge parity cancellation before addressing the analytic and subtraction problems.

## Source record

The following version-locked author sources were downloaded from `https://arxiv.org/src/<id>` on 2026-11-15, retaining only the main TeX file:

* [2410.11456v1 source](source/insertion-2410.11456v1.tex).
* [2505.01245v1 source](source/insertion-2505.01245v1.tex).

No new numerical scan was performed. The useful next concrete calculation is the three-loop mixed-sign tree-cell canonical form with one insertion line frozen, followed by a search for a subtraction-compatible positive parameter representation. The six-point symbol-only insertion result cannot itself provide that certificate.

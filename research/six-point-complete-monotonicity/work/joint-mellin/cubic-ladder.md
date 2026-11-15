# Cubic candidate and the odd ladder space

Research date: 2026-11-15. The supplied cubic Horn-system candidate at Mellin index \((1,2)\) lies outside the six-dimensional cyclic odd ladder space at weight six. Its exact complementary representative is the single basis function \(-G[6,112]/32\). This is a finite comparison of the pure candidates; it does not fix the physical joint integral's homogeneous additions or exclude all lower-weight products. The derivation has not been independently reviewed.

Use the source-normalized weight-seven map in [ladder-span.md](../four-loop-kernel/ladder-span.md). The indexed recurrence

\[
(\mathcal O^{(L)}_k)^{m_u}=-\mathcal O^{(L)}_{k-1}
\]

constructs the weight-six families by taking \(-C_{m_u}\) of \(\mathcal O^{(1)}_4\) and \(\mathcal O^{(2)}_2\). For the other orientations use \(-C_{m_v}\) and \(-C_{m_w}\), respectively. These coproduct operators equal the supplied \(C_{1-u},C_{1-v},C_{1-w}\), so no alphabet approximation is involved.

Write \(h_n=G[6,n]\). For \((u,v;w)\) the two functions are

\[
A_1=\mathcal O^{(1)}_3(u,v,w)
=h_{100}-h_{103}-\frac12h_{106}+\frac12h_{109},
\]

\[
B_1=\mathcal O^{(2)}_1(u,v,w)=\frac14(h_{100}-h_{103}).
\]

Their cyclic partners are

\[
\begin{aligned}
A_2&=h_{101}-h_{104}-\frac12h_{107}+\frac12h_{110},&
B_2&=\frac14(h_{101}-h_{104}),\\
A_3&=h_{102}-h_{105}-\frac12h_{108}+\frac12h_{111},&
B_3&=\frac14(h_{102}-h_{105}).
\end{aligned}
\]

The six vectors have exact rank six. In particular, every vector in this cyclic ladder space has zero coefficient of \(h_{112}\).

Let \(T^{\rm cand}_{03},T^{\rm cand}_{12}\) denote the scalar candidates stored in [coefficient-0-3.m](coefficient-0-3.m) and [coefficient-1-2.m](coefficient-1-2.m); those files include a factor \(1/r\), with \(r=\sqrt\Delta\). Direct exact comparison gives

\[
\boxed{rT^{\rm cand}_{03}=-\frac18A_1,}
\]

\[
\boxed{rT^{\rm cand}_{12}
=-\frac3{16}A_1-\frac1{16}A_2+\frac1{16}A_3
-\frac1{32}G[6,112].}
\]

Thus adjoining the first candidate preserves rank six; adjoining the second raises the rank to seven. The residual is explicit, rather than a dimension-count inference. It identifies a concrete basis function whose lower-product status or positive integral representation can be investigated separately.

The physical joint coefficient may differ from its pure Horn candidate by homogeneous terms, including a possible multiple of \(\zeta_3\Phi_6\) before multiplication by \(r\). This note neither fixes those terms nor silently represents them inside the restricted supplied basis. The independent [cubic boundary analysis](cubic.md) constrains such additions. Comparison modulo all lower-weight products requires a separate primitive functional or exact product map.

[cubic-ladder.wl](cubic-ladder.wl) reproduces the six vectors and candidate residuals by rational coproduct algebra. [cubic-ladder.m](cubic-ladder.m) and [cubic-ladder.json](cubic-ladder.json) retain the exact matrices, ranks, coordinates, and residuals. Run from the repository root:

```sh
WolframKernel -script research/six-point-complete-monotonicity/work/joint-mellin/cubic-ladder.wl
```

The stronger [purity argument](purity.md) establishes uniform weight in an algebraic multiple-polylogarithm algebra for the original parameter family. It does not by itself identify that family with these particular Horn solutions or prove the required nine-letter alphabet closure.

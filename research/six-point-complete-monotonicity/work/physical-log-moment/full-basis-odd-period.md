# Odd period normalization diagnostic

Research date: 2026-11-15. A targeted check prompted by the new weight-six integrability residual finds no mismatch in the imported \(G_{\rm app}\) or \(K_1\) period terms. The adapter agrees with the primary appendix, including the placement of the swapped bracket. Independently, the physical soft-limit branch condition fixes exactly those same constants. The adapter and primary data are unchanged by this diagnostic.

## Primary formula

In [arXiv:1308.2276v2, appendix B](https://arxiv.org/html/1308.2276v2), retained as [R63.tex](source/1308.2276v2/README.md), equation B.24 contains the explicit term

\[
G_{\rm app}^{y_u}=\text{displayed HPL and log terms}-4\zeta_4.
\]

The \(K_1\) formulas in B.32 contain

\[
K_1^{y_u}=\text{displayed terms}+\zeta_4,
\]

\[
K_1^{y_v}=\left[\text{displayed terms}+3\zeta_4\right]
+(u\leftrightarrow w).
\]

Thus the explicit \(K_1^{y_v}\) constant is \(6\zeta_4\), since \(+3\zeta_4\) is inside the swapped bracket. The remaining component is \(K_1^{y_w}=K_1^{y_u}|_{u\leftrightarrow w}\). These are exactly the formulas in [full-basis-odd.py](full-basis-odd.py).

At \((1,1,1)\), all HPL arguments and ordinary logarithms vanish. The square in \(K_1^{y_u}\) additionally contributes \(2\zeta_2^2=5\zeta_4\). Therefore the full cofunction boundary values are

\[
G_{\rm app}^{y_i}(1,1,1)=-4\zeta_4,
\qquad K_1^{y_i}(1,1,1)=6\zeta_4.
\]

These total values must not be confused with the explicit constants written outside the HPL products.

The [arXiv history for 1308.2276](https://arxiv.org/abs/1308.2276) identifies v2, dated 5 December 2013, as its latest revision. The [history for 1509.08127](https://arxiv.org/abs/1509.08127) contains only v1. The retained 2015 paper describes its construction as extending the earlier weight-five basis; no alternative \(G_{\rm app},K_1\) period convention was found in that text. This history check is not a proof that every ancillary formula is error-free.

## Independent soft-limit condition

The 2015 source [NMHV4L.tex](source/1509.08127v1/README.md), in the paragraph and equation labelled `Fyuvanish`, imposes for an odd hexagon function

\[
F^{y_j}(y_i=1,y_j,y_k)=0,\qquad i\ne j.
\]

The corresponding soft corner is \(u\to1\), \(v,w\to0\). For the two required components \(y_v,y_w\), it fixes their period constants beyond the top integrability test. Use

\[
H_2(1)=\zeta_2,\quad H_3(1)=H_{2,1}(1)=\zeta_3,
\quad H_{3,1}(1)=\frac14\zeta_4,
\quad \zeta_2^2=\frac52\zeta_4.
\]

HPLs of the (u) variable vanish in this corner, while \(\log u\to0\). Terms vanishing with a cross ratio dominate any fixed power of its logarithm. The residual logarithms in the expressions below cancel explicitly.

For \(G_{\rm app}^{y_v}\), the nonconstant part tends to

\[
-2\left(\frac{\zeta_4}{4}+\frac{\zeta_4}{4}\right)
+\frac12(2\zeta_2)^2
=4\zeta_4.
\]

The branch condition therefore requires the term \(-4\zeta_4\).

For \(K_1^{y_w}\), use the first-component formula with \(u\leftrightarrow w\). The terms proportional to \(\zeta_3\log v\) and \(\zeta_3\log w\) cancel between the HPL-log terms and \(-2\zeta_3\log(uw/v)\). The square involving \(H_2^u+H_2^v+H_2^w-2\zeta_2\) vanishes. The remaining nonconstant contribution is

\[
-2\left(\frac{\zeta_4}{4}+\frac{\zeta_4}{4}\right)=-\zeta_4,
\]

so the required explicit constant is \(+\zeta_4\).

For \(K_1^{y_v}\), the nonconstant part of the first bracket vanishes in the soft corner. In its swapped bracket the \(\zeta_3\log w\) and \(\zeta_2\log^2w\) terms cancel, leaving

\[
-4\left(\frac{\zeta_4}{4}\right)-2\zeta_2^2=-6\zeta_4.
\]

Hence the two brackets must contribute \(+6\zeta_4\) in total, exactly the displayed \(+3\zeta_4\) in each.

## Consequence for the mismatch

Top integrability alone permits adding a constant multiple of \(\zeta_4\log y_i\) to these odd functions. Such a shift is not harmless here: it changes one of the soft-limit cofunctions by a nonzero constant and violates the physical branch condition above. The current \(G_{\rm app}\) and \(K_1\) normalization therefore has independent support beyond the adapter's internal integrability check.

A shift that repairs the new weight-six ancillary equations would need an explicit, consistently propagated alternative convention or a source correction. This diagnostic does not identify such a correction and does not authorize changing the lower functions solely to force the higher equations to close. The remaining weight-six mismatch must be tracked with these normalization facts retained.

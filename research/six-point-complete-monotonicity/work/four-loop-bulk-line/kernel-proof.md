# Radial kernel derivation

The proposed nine kernels are correct modulo \((a^2,b^2)\). This is an exact differential calculation from the ordinary \(d\log\) matrix in [ordinary.wl](../four-loop-kernel/ordinary.wl), with no amplitude evaluation or numerical continuation. [kernels.json](kernels.json) records the exact untruncated rational expressions, their four transverse sectors, and the source hash.

## Curve and branch

Set

\[
u=1-at,\qquad v=1-bt,\qquad w=1-t,
\qquad \epsilon=-2+(1+a+b)t.
\]

Direct substitution gives

\[
\Delta=t^2R^2,\qquad
R^2=(1-a-b)^2-4ab(1-t).
\]

For \(0<t<1\), choose \(\sqrt\Delta=tR\), with \(R\to1\) as \(a,b\to0\). In the quotient ring \(\mathbb Q(t)[a,b]/(a^2,b^2)\),

\[
R=1-a-b+2(t-1)ab,
\qquad
R^{-1}=1+a+b+(4-2t)ab.
\]

Squaring the first expression and multiplying the two expressions establish these formulas directly in the quotient ring.

## Chain rule

For each hexagon letter \(\ell\), its radial kernel is

\[
K_\ell=\frac{d}{dt}\log\ell
=-a\partial_u\log\ell-b\partial_v\log\ell-\partial_w\log\ell.
\]

The ordinary letters immediately give

\[
K_u=-\frac{a}{1-at},\qquad
K_v=-\frac{b}{1-bt},\qquad
K_w=-\frac1{1-t},
\qquad
K_{1-u}=K_{1-v}=K_{1-w}=\frac1t.
\]

For the first parity letter, contract the source matrix before setting either transverse parameter to zero. The identities

\[
\epsilon+2w=(a+b-1)t,\qquad
\epsilon+2v=(1+a-b)t
\]

give

\[
\begin{aligned}
K_{y_u}
&=-\frac{a\epsilon}{(1-at)tR}
-\frac{a+b-1}{tR}-\frac{1+a-b}{tR}\\
&=-\frac{a(1-a+b)}{(1-at)R}.
\end{aligned}
\]

Exchanging \(a,b\) gives \(K_{y_v}\). The remaining parity letter satisfies

\[
K_{y_w}=-\frac2{tR}-\frac{\epsilon}{(1-t)tR}
=\frac{1-a-b}{(1-t)R}.
\]

Thus the exact parity kernels, prior to transverse truncation, are

\[
\boxed{
K_{y_u}=-\frac{a(1-a+b)}{(1-at)R},\qquad
K_{y_v}=-\frac{b(1+a-b)}{(1-bt)R},\qquad
K_{y_w}=\frac{1-a-b}{(1-t)R}.}
\]

## Truncation

Substituting the displayed inverse root and removing every term divisible by \(a^2\) or \(b^2\) yields

| Letter | Radial kernel modulo \((a^2,b^2)\) |
| --- | --- |
| \(u\) | \(-a\) |
| \(v\) | \(-b\) |
| \(w\) | \(-1/(1-t)\) |
| \(1-u,1-v,1-w\) | \(1/t\) for each letter |
| \(y_u\) | \(-a-2ab\) |
| \(y_v\) | \(-b-2ab\) |
| \(y_w\) | \(1/(1-t)+2ab\) |

The JSON also decomposes each sector \(1,a,b,ab\) into the kernels \(1\), \(1/t\), and \(1/(1-t)\), with integer coefficient vectors in the specified nine-letter order. Symbolic reconstruction is exact.

## Boundary interpretation

The contraction is performed for nonzero \(a,b\), and removable factors are canceled before taking the transverse limit. For example, the term involving the \(v\) derivative of \(\log y_u\) contains \(b/(1-v)=1/t\); setting \(b=0\) before this cancellation would lose a finite contribution.

Similarly, \(\log(1-u)=\log a+\log t\) has radial derivative \(1/t\), since \(a\) is held fixed. Constants involving \(\log a\) or \(\log b\) disappear from the radial differential. Individual parity-letter logarithms can be singular or undefined on the boundary itself, so their naive boundary values do not define the restricted differential. Apply the kernels to the combined coproduct differential of the Euclidean function and retain its supplied function-level boundary conditions. The kernel derivation fixes no new integration constants.

This is an auxiliary expansion about the line \((1,1,1-t)\); it is not a pointwise evaluation in the original domain \(P\).

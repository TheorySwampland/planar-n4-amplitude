# Complete monotonicity of the physical odd ladder

Research date: 2026-11-15. The all-loop amplitude proposition remains unresolved. This note closes the separate physical odd-ladder kernel problem identified in [the three-loop reduction](three-loop.md).

## Result

For every fixed integer \(L\ge1\), the scalar-normalized physical odd ladder

\[
H_L(u,v,w)=-\frac{\mathcal O^{(L)}(u,v,w)}{\sqrt\Delta}
=-\partial_w\Omega^{(L+1)}(u,v,w)
\]

is completely monotone on the entire positive Euclidean octant. In particular, the previously missing weight-five kernel \(H_O=H_2\), and its cyclic orientations, satisfy every mixed-derivative sign.

The proof combines an exact Wilson-loop integral recursion, a simple composition law for its rational kinematic maps, and a positive Laplace representation. It is a fixed-loop statement and does not require convergence of a coupling expansion. The new argument is pending independent review.

This does not prove complete monotonicity of the full three-loop amplitude. Its derivative decomposition also contains a negative even contribution, and requires a domination or cancellation argument involving the ladder kernels. Positivity of the individual ladders alone does not resolve that remaining inequality.

## Exact source and normalization

The physical convention for \(\Omega^{(L)}\) and \(\mathcal O^{(L)}\) is that of Caron-Huot–Dixon–von Hippel–McLeod–Papathanasiou, [arXiv:1806.01361v2](https://arxiv.org/abs/1806.01361v2), source labels `OdefL` and `tPhi6def`. In particular,

\[
\mathcal O^{(L)}=\sqrt\Delta\,\partial_w\Omega^{(L+1)},
\qquad H_1=\Phi_6.
\]

The integral recursion is from He–Li–Tang–Yang, [arXiv:2012.13094v3](https://arxiv.org/abs/2012.13094v3), section 4.1, source labels `doublepentaladder7`, `rcdouble`, and `double1`. Its unchanged author source and retrieval hashes are preserved in [source](physical-ladder/source/README.md). The recursion is an identity of loop integrals, not merely a symbol relation.

There is a per-rung sign conversion between the displayed loop-integral conventions. It must be included before using the recursion as a positive measure. Denote the seven-point functions in the latter source by \(\Omega_N^{\rm WL}(u_1,u_2,u_3,u_4)\).

Take the soft limit of old leg 2, \(Z_2\in\operatorname{span}(Z_1,Z_3)\), so \(u_4=0\), and relabel

\[
(1,3,4,5,6,7)_{\rm old}\longmapsto(1,2,3,4,5,6)_{\rm new}.
\]

The cross ratios in the source become \((u_1,u_2,u_3)=(v,u,w)\) in the physical six-point convention. The first two arguments of the physical double pentaladder are symmetric, so this exchange does not change it.

The source's added rung carries the numerator \(\langle1457\rangle\), which becomes \(\langle1346\rangle=-\langle6134\rangle\). The physical added rung in equation (2.23) of arXiv:1806.01361v2 instead carries \(\langle6134\rangle\). The rung propagators become the same \(61\), \(34\), and bridge propagators. Endpoint numerators are independent of the number of inserted rungs; simultaneous parity conjugation does not change this parity-even ladder. Matching the common one-loop seed therefore gives

\[
\boxed{\quad
\Omega_N^{\rm WL}(v,u,w,0)=(-1)^{N-1}\Omega^{(N)}(u,v,w).
\quad}
\]

As ordinary real parameter measures,

\[
d\log(1+y)\,d\log\frac{1+x}{x}
=-\frac{dx\,dy}{x(1+x)(1+y)}.
\]

The per-rung convention change cancels this minus sign. Define the physical-sign seven-point extension \(\mathscr P_N=(-1)^{N-1}\Omega_N^{\rm WL}\). Its recursion has the positive measure

\[
d\mu(x,y)=\frac{dx\,dy}{x(1+x)(1+y)},\qquad x,y>0.
\]

The exact one-rung reduction to the canonical scalar hexagon is also exhibited below. This anchors the normalization directly and avoids an inference from the sign of an isolated formal \(d\log\).

## Kinematic map

Combining the two half-steps of `double1`, write the input as \((U,V,W,Q)\). One whole rung acts by

\[
\begin{aligned}
U'&=\frac{U[x(1+y)+y+Q]}{x(1+y)+U(y+Q)},\\
V'&=\frac{V(1+y)}{1+Vy},\\
W'&=\frac{x(1+y)W}{(1+Vy)[x(1+y)+U(y+Q)]},\\
Q'&=\frac{(y+Q)(x+1)}{x(1+y)+y+Q}.
\end{aligned}
\]

Thus

\[
\mathscr P_{N+1}(U,V,W,Q)
=\int d\mu(x,y)\,\mathscr P_N(U',V',W',Q').
\]

The one-loop seed, including its constants, is

\[
\begin{aligned}
\mathscr P_1(U,V,W,Q)={}&\log U\log V-\zeta_2
+\operatorname{Li}_2(1-U)+\operatorname{Li}_2(1-V)\\
&+\operatorname{Li}_2(1-Q)-\operatorname{Li}_2(1-UQ)
-\operatorname{Li}_2(1-VQ)+\operatorname{Li}_2(1-W).
\end{aligned}
\]

At \(Q=0\), this is the physical one-loop seed
\(\log U\log V+\operatorname{Li}_2(1-U)+\operatorname{Li}_2(1-V)+\operatorname{Li}_2(1-W)-2\zeta_2\).
Only its last term depends on \(W\), and

\[
-\partial_W\mathscr P_1=\frac{\log(1/W)}{1-W}.
\]

## Composition law

Start at \((U_0,V_0,W_0,Q_0)=(u,v,w,0)\) and introduce \(L\) pairs of positive rung parameters \((x_j,y_j)\). Define parameter-only quantities by

\[
A_0=B_0=Q_0=0,
\]

\[
r_j=\frac{y_j+Q_{j-1}}{x_j(1+y_j)},\qquad
A_j=A_{j-1}+(1+A_{j-1})r_j,
\]

\[
B_j=B_{j-1}+(1+B_{j-1})y_j,\qquad
Q_j=\frac{(y_j+Q_{j-1})(x_j+1)}{x_j(1+y_j)+y_j+Q_{j-1}}.
\]

Then \(A_j,B_j\ge0\), \(0\le Q_j<1\), and direct composition gives

\[
\boxed{
U_j=\frac{u(1+A_j)}{1+uA_j},\qquad
V_j=\frac{v(1+B_j)}{1+vB_j},\qquad
W_j=\frac{w}{(1+uA_j)(1+vB_j)}.
}
\]

For example, the local \(U\) transformation is \(U'=U(1+r)/(1+Ur)\). Composing it with \(U=u(1+A)/(1+uA)\) replaces \(A\) by \(A+(1+A)r\). The two denominators in the \(W\) transformation cancel the preceding denominators and give the stated product. The \(Q\) map never involves the cross ratios, and its denominator exceeds its numerator by \(x(1-Q)>0\).

The independence of \(A_j,B_j,Q_j\) from \(u,v,w\) is the essential feature. Generic rational substitutions do not preserve complete monotonicity, but this particular composition leaves only two positive affine factors in the differentiated seed.

## Scalar odd-ladder representation

Define the positive logarithmic divided difference

\[
k(q,w)=\frac{\log(q/w)}{q-w},\qquad k(w,w)=\frac1w.
\]

Applying the full-function recursion \(L\) times and differentiating only the \(W_L\)-dependent seed term gives

\[
\boxed{
H_L(u,v,w)=\int_{(0,\infty)^{2L}}
\left[\prod_{j=1}^L d\mu(x_j,y_j)\right]
k\!\left((1+uA_L)(1+vB_L),w\right).
}
\]

No univariate or zeta-valued derivative term was discarded: all other seed terms are exactly independent of the original \(w\). The representation applies to the actual physical odd ladder, with the normalization conversion already included.

At \(L=1\), \(A=y/[x(1+y)]\), \(B=y\), and the positive change of parameters gives

\[
d\mu=\frac{dA\,dB}{A+B+AB}.
\]

Thus

\[
H_1=\int_0^\infty\!\int_0^\infty
\frac{k((1+uA)(1+vB),w)}{A+B+AB}\,dA\,dB=\Phi_6.
\]

The last equality follows by reciprocating the two original parameters in the reduced Feynman representation of \(\Phi_6\). It fixes both the sign and the overall factor of the recursion in the physical convention.

For the needed weight-five kernel, the formula uses two rungs. Explicitly,

\[
A_1=\frac{y_1}{x_1(1+y_1)},\quad B_1=y_1,\quad
Q_1=\frac{y_1(x_1+1)}{x_1(1+y_1)+y_1},
\]

\[
A_2=A_1+(1+A_1)\frac{y_2+Q_1}{x_2(1+y_2)},\qquad
B_2=y_1+y_2+y_1y_2.
\]

Substituting these into the boxed integral is an explicit four-parameter representation of \(-\mathcal O^{(2)}/\sqrt\Delta\).

## Positive Laplace kernel

For arbitrary positive \(X,Y,w\), there is an elementary identity

\[
\boxed{
k(XY,w)=\int_0^\infty\!\int_0^\infty\!\int_0^\infty
\frac{da\,db\,d\sigma}{\sigma}
\exp\!\left[-Xa-Yb-\sigma-\frac{wab}{\sigma}\right].
}
\]

To prove it, set \(b=\sigma t\), integrate \(a\) and \(\sigma\), and obtain

\[
\int_0^\infty\frac{dt}{(X+wt)(1+Yt)}
=\frac{\log(XY/w)}{XY-w}.
\]

Every step has a nonnegative integrand and is justified by Tonelli. The coincident case \(XY=w\) follows by continuity. This is a joint Laplace representation in \(X,Y,w\), not just a univariate Stieltjes representation in their product.

Take \(X=1+uA_L\), \(Y=1+vB_L\). The final representation for the odd ladder has the positive kinematics-independent measure

\[
\left[\prod_jd\mu_j\right]\frac{da\,db\,d\sigma}{\sigma}e^{-a-b-\sigma}
\]

and the kinematic exponential

\[
\exp\!\left[-uA_La-vB_Lb-w\frac{ab}{\sigma}\right].
\]

Consequently every \((-1)^{i+j+k}\partial_u^i\partial_v^j\partial_w^k\) inserts the nonnegative factor
\((A_La)^i(B_Lb)^j(ab/\sigma)^k\). All derivative orders have the required sign.

## Finiteness and differentiation

At any fixed loop order, the source's full Euclidean loop integral is finite. One can justify the initial \(w\) derivative without assuming a uniform endpoint estimate for a differentiated \(d\log\) integrand. Subtract the exact recursion at two positive values \(w_1<w_2\). The seed difference is negative and equals the integral of the positive kernel \(k(q,w)\) from \(w_1\) to \(w_2\). Tonelli therefore gives

\[
\Omega^{(L+1)}(u,v,w_1)-\Omega^{(L+1)}(u,v,w_2)
=\int_{w_1}^{w_2}H_L(u,v,t)\,dt.
\]

The left side is finite. Since the candidate integral is nonincreasing in \(w\), its value at any positive \(w\) is bounded by its finite average over a preceding compact interval. Thus the positive integral is finite everywhere in the positive octant, and the displayed relation identifies the derivative.

For all further kinematic derivatives, use the positive Laplace representation. On a compact positive box, the polynomial factors from any fixed derivative are bounded by a constant times the same exponential evaluated at a strictly smaller positive point. The dominating integral is finite by the preceding argument. This proves smoothness and permits arbitrary differentiation under the integral.

As a consistent exact corner value, the line formula in arXiv:1806.01361v2 gives

\[
H_L(1,1,1)=(4L-2)\zeta_{2L},\qquad L\ge1.
\]

For example, \(H_1(1,1,1)=2\zeta_2\) and \(H_2(1,1,1)=6\zeta_4\). The complete-monotonicity proof rests on the full positive kernel, not on these special values.

## Consequence for the amplitude route

Both types of normalized odd kernels in the exact three-loop decomposition now have complete-monotonicity proofs: the enveloping kernels \(-P_i/\sqrt\Delta\) from [the Mellin-density argument](ladder-kernel.md), and the physical kernels \(-\mathcal O_i^{(2)}/\sqrt\Delta\) proved here.

The remaining three-loop task is to retain the physical odd contribution when combining it with the negative even sector. The established origin obstruction to absorbing that negative term into the enveloping sector alone is unaffected. This note provides the previously missing physical kernel and a family of exact positive representations that can support the required quantitative comparison.

A complementary [six-dimensional scalar-graph construction](physical-ladder/scalar-graph-candidate.md) gives another manifestly CM ladder family. Its equality with the physical odd ladder is still unproved in that route. It is preserved as a potentially useful dimension-shift or graph-building interpretation; the theorem above does not depend on that identification or its exploratory numerical evidence.

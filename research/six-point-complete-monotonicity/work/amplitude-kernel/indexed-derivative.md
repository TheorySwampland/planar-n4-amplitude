# Mixed derivative of the indexed even ladder

This is a new calculation for the full author-defined indexed function A=Ω_2^(2), not for an arbitrary primitive modulo a w-independent function. The source is [arXiv:1806.01361v2](https://arxiv.org/abs/1806.01361v2), the recursive coproduct equations labelled `Omega space` and `Omega space remaining`, together with the coordinate derivatives in Appendix A.

The source is preserved with provenance under [the two-loop source record](../two-loop/source/README.md). This derivation is pending independent review.

## Result

Write r=√Δ, H=H_P=−P/r, and A_w=−H. Then the original homogeneous ladder operator also annihilates this indexed function:

\[
\boxed{
\left[uv\partial_{uv}+uw\partial_{uw}+vw\partial_{vw}
-w\partial_w(1-w)\partial_w\right]A=0.}
\]

Equivalently,

\[
\boxed{A_{uv}=\frac w{uv}\left[H+uH_u+vH_v-(1-w)H_w\right].}
\]

The Mellin-index drifts and the κ terms cancel exactly; dropping them before calculation would not justify the result.

## Notation

Let ε=1−u−v−w, c=1−u−v, d=log(u/v), and

\[
f_n=-\sum_{j=0}^{\lfloor n/2\rfloor}\frac{d^{n-2j}}{(n-2j)!}\Omega^{(j)}(1,1,w),
\]

\[
\kappa_n=f_n+(1-w)\partial_wf_{n+1},\qquad
\widetilde\kappa_n=-f_n+(1-w)\partial_wf_{n+1}.
\]

Thus ∂d f_n=f_(n−1) and v∂v f_n=−f_(n−1). Define

\[
\mathcal D_1=w[u(1-u)\partial_u+v(1-v)\partial_v-c(1-w)\partial_w+c].
\]

Use J1=[s]J_s for the centered first Mellin coefficient. The established normalization is O_1^(1)=−2rJ1 and P=O_2^(1)=−rH.

## Exact drift cancellation

Set E=Ω_2^(1), T=tildeΩ_(e,2)^(1), and M=A^{m_u}. The recursive source equations give

\[
\mathcal D_1H=E-4f_4.
\]

The z-coordinate derivative of P gives an additional first-order identity. Since

\[
P^{m_u}=2rJ_1,\quad P^{m_v}=-2rJ_1,\quad
P^{y_u}-P^{y_v}=4(1-w)f_{5,w},
\]

and z∂z r=(v−u)r/2,

\[
\boxed{
u(1-u)H_u-v(1-v)H_v-w(u-v)H_w-(u-v)H
=4J_1-4f_{5,w}.}
\]

Introduce a_u=ε+2uw, a_v=ε+2vw. Ordinary differentiation of A gives

\[
A_u=\frac{-M-\tfrac12a_uH}{u(1-u)},
\quad
A_{uv}=\frac{-M_v+\tfrac12H-\tfrac12a_uH_v}{u(1-u)}.
\]

The indexed recurrences, including all κ contributions, give

\[
M_v=\frac{\kappa_4+\tfrac12T+a_vJ_1}{v(1-v)}
-\frac E{2v}+2\partial_v\widetilde\kappa_5.
\]

To obtain this expression, substitute A^{m_u}=−Ω_1^(2)+W_2^(2)/2+2 tildeκ5; the intermediate Ω_0^(2) and W_1^(2) terms cancel between ∂vΩ_1^(2) and ∂vW_2^(2)/2. The remaining lower-loop even source is E.

The ordinary w derivative of P expresses T in scalar variables:

\[
T=-\frac12\Delta H_w-\frac14\Delta_wH
-\frac{c+w}{2w}E+\frac{2c}{w}f_4+2(u-v)f_{5,w}.
\]

Substitute these equations into Auv, use E=D1H+4f4, and eliminate the antisymmetric first derivative with the boxed z identity. The difference from the claimed homogeneous expression reduces to

\[
A_{uv}-\frac w{uv}[H+uH_u+vH_v-(1-w)H_w]
=\frac{2[-f_4+(1-w)f_{5,w}+v\partial_v\widetilde\kappa_5]}{uv(u-1)}.
\]

The numerator is zero because

\[
v\partial_v\widetilde\kappa_5=f_4-(1-w)f_{5,w}.
\]

The apparent restrictions u≠1,v≠1 are removed by Euclidean continuation.

## Common Mellin kernel

Use the established centered family

\[
J_s=\frac{(u/v)^s}{B(s)}\int (X/Y)^s\frac{K(X,Y;w)}D\,dX\,dY,
\quad D=1+uX+vY,\quad B(s)=\Gamma(1+s)\Gamma(1-s).
\]

Because (u∂u+v∂v)(u/v)^s=0,

\[
A_{uv}=\frac{4w}{uv}[s^2]\frac{(u/v)^s}{B(s)}
\int (X/Y)^s\left[\frac K{D^2}-(1-w)\frac{K_w}D\right]dX\,dY.
\]

This is an exact common-kernel formula; the sign should be analyzed after coefficient extraction, not by deleting the normalization B(s).

## Positive face formula

The exact face moment identity yields

\[
A_{uv}(u,v,1)=\frac4{uv}[s^2]F_s(u)F_{-s}(v),
\quad
F_s(u)=\int_0^1\frac{z^s\,dz}{u+(1-u)z}.
\]

Indeed F_s(u)=u^sL_s(u), where the old face function L_s(u)=∫₀¹a^s/[1−(1−u)a]^(1+s)da, using z=ua/[1−(1−u)a]. Therefore

\[
\boxed{
A_{uv}(u,v,1)=\frac2{uv}\int_0^1\!\int_0^1
\frac{\log^2(z/t)}{[u+(1-u)z][v+(1-v)t]}\,dz\,dt.}
\]

This is CM in u,v for all u,v>0. Since A_w=−H,

\[
\boxed{
A_{uv}(u,v,w)=A_{uv}(u,v,1)+\int_w^1H_{uv}(u,v,t)\,dt.}
\]

Thus Auv is CM in all three variables for u,v>0 and 0<w<1. This statement concerns the mixed derivative of A; it does not assert positivity of the undifferentiated indexed function.

## Two new tilde derivatives

Let Vop=−u(1−u)∂u−v(1−v)∂v+c(1−w)∂w. Write H_O=−O^(2)/r, H_P=−P/r, and Q=O_0^(2)=O^(2)+P/4.

For any even tilde function with the relevant final entries,

\[
T_w=-\frac W{2w}-\frac{T^{m_w}}{w(1-w)}
+\frac2rT^{y_u}+\frac\epsilon{wr}T^{y_w}.
\]

For the physical tildeΩ_e^(3), the exact Catalan-weighted coproducts are T^{mw}=0, T^{yu}=T^{yv}=Q/4, T^{yw}=O^(2)/2, and W=VopΩ^(3). Hence

\[
\boxed{\partial_w\widetilde\Omega_e^{(3)}
=-\frac{Vop\,\Omega^{(3)}}{2w}-\frac c{2w}H_O-\frac18H_P.}
\]

For T=tildeΩ_(e,2)^(2), the source gives T^{mw}=κ5+tildeκ5, T^{yu}=T^{yv}=P/2+Q, T^{yw}=P/2, and W=Vop A−2(κ5+tildeκ5). The κ terms combine to −2f6,w, giving

\[
\boxed{\partial_w\widetilde\Omega_{e,2}^{(2)}
=-\frac{Vop\,A}{2w}-2f_{6,w}-2H_O-H_P-\frac c{2w}H_P.}
\]

Both identities are whole-function derivative identities; no boundary constant contributes.

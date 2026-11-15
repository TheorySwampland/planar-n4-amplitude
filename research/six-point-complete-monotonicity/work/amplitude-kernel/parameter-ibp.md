# Parameter integration by parts

This is an alternative exact organization of [the common amplitude kernel](../amplitude-kernel.md). It moves kinematic derivatives onto the common ordered-parameter weight. No sign theorem for the resulting full density is claimed.

Let

\[
H(u,v,w)=\int_0^\infty\!\int_0^\infty \rho(A,B)\,
k((1+uA)(1+vB),w)\,dA\,dB,
\]

where \(\rho\) is either \(\rho_W=W/(A+B+AB)\) or \(\rho_m=m/(A+B+AB)\). Define commuting parameter operators

\[
D_A\rho=-\partial_A(A\rho),\qquad
D_B\rho=-\partial_B(B\rho).
\]

Because \(u\partial_uk=A\partial_Ak\) and \(v\partial_vk=B\partial_Bk\), integration by parts gives

\[
uH_u=\int D_A\rho\,k,\qquad
vH_v=\int D_B\rho\,k,\qquad
uvH_{uv}=\int D_AD_B\rho\,k.
\]

The required boundary terms vanish. At a parameter axis, the extra parameter multiplying the weight suppresses its logarithmic endpoint behavior. At infinity, the divided difference decays by one inverse power, up to logarithms. The mixed derivatives of the weights retain locally integrable logarithmic bounds at the joint corner. These facts also follow from the established absolute Mellin-moment bounds on compact positive kinematic sets.

Define

\[
T=(1-u)D_A+(1-v)D_B-u-v,
\]

\[
Q=(1-u)D_A^2+(1-v)D_B^2+D_AD_B
+(1-2u)D_A+(1-2v)D_B-u-v.
\]

The operator \(\mathscr R\) in the amplitude note then has the exact form

\[
\boxed{
\mathscr R[H]
=\frac1{2uv}\int Q\rho\,k
-\frac{1-w}{2uv}\int T\rho\,k_w.
}
\]

To derive it, first write

\[
\mathscr M[H]=\frac w{uv}\int\left[(1+D_A+D_B)\rho\,k-(1-w)\rho\,k_w\right],
\]

then apply the definition of \(\mathscr R\), retaining the derivatives of the explicit \((uv)^{-1}\) factor. The coefficient of \(D_AD_B\rho\) simplifies from \(2-u-v-(1-u-v)\) to one.

For the full ladder primitive, put \(\rho_t=\rho_W+3\rho_m\). Its integral part is therefore

\[
\mathcal L_{uvw}-\frac3{16}\sum_{\rm cyc}f_{6,uvw}
=\sum_{\rm cyc}\frac1{16uv}
\int\left\{
\left[3D_AD_B(\rho_W+\rho_m)-Q\rho_t\right]k
+(1-w)T\rho_t\,k_w
\right\}dA\,dB.
\]

The explicit mixed second derivative of \(\rho_m\) cancels between the two terms in the square bracket. The remaining coefficient of \(k\) can be written

\[
2D_AD_B\rho_W
+(u-1)A^2\partial_A^2\rho_t+(u-2)A\partial_A\rho_t
+(v-1)B^2\partial_B^2\rho_t+(v-2)B\partial_B\rho_t.
\]

The coefficient of \(k_w\) is

\[
T\rho_t=-2\rho_t-(1-u)A\partial_A\rho_t-(1-v)B\partial_B\rho_t.
\]

All these weights are elementary after using

\[
W_A=\frac{\log((A+B+AB)/A)}{1+A},\qquad
W_B=\frac{\log((A+B+AB)/B)}{1+B},\qquad
W_{AB}=\frac1{A+B+AB},
\]

and

\[
m_A=-\frac{\log(B/A)}A,\quad
m_B=\frac{\log(B/A)}B,\quad m_{AB}=-\frac1{AB}.
\]

This organization is intended for combining the complete cyclic weights and the explicit counterterm. It does not discard the normalization subtraction in \(m\), and it does not establish pointwise positivity of the new density.

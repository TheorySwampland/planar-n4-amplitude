# Cyclic projective density

Research date: 2026-11-15. This calculation combines all three orientations before testing a pointwise sign. The direct density in the common projective measure is negative at an interior parameter point, including at target-domain kinematics. This excludes a direct positivity proof from that displayed density. It does not refute the integrated amplitude inequality. The new algebra awaits independent review.

## Kinematic operator in one measure

Use the projective polynomial $F$ and measure in [the common hexagon note](../hexagon-weight.md), and write

\[
p=\partial_uF=\alpha_4\alpha_6,\qquad
q=\partial_vF=\alpha_2\alpha_4,\qquad
r=\partial_wF=\alpha_2\alpha_6.
\]

The letter $q$ here is a Feynman monomial, not the product argument of the two-parameter kernel. In the orientation $(u,v,w)$ define

\[
W_1=W(\alpha_4/\alpha_3,\alpha_4/\alpha_5),
\qquad m_1=\frac12\log^2(\alpha_3/\alpha_5)-\zeta_2.
\]

The physical and enveloping scalars are $H=2\int W_1/F^3$ and $P_s=8\int m_1/F^3$. Expanding the exact operator $\mathscr R$ in [the amplitude kernel](../amplitude-kernel.md) gives, for any smooth scalar $h$,

\[
\begin{aligned}
2uv\mathscr R[h]={}&u^2(1-u)h_{uu}+v^2(1-v)h_{vv}+uvh_{uv}\\
&+u(2-3u)h_u+v(2-3v)h_v-(u+v)h\\
&-(1-w)\bigl[u(1-u)h_{uw}+v(1-v)h_{vw}-(u+v)h_w\bigr].
\end{aligned}
\]

Since $\partial_uF^{-3}=-3pF^{-4}$ and $\partial_u\partial_vF^{-3}=12pqF^{-5}$, the corresponding parameter polynomial is

\[
\begin{aligned}
Q_1={}&12\bigl[u^2(1-u)p^2+v^2(1-v)q^2+uvpq\\
&\hspace{2.6em}-(1-w)\{u(1-u)pr+v(1-v)qr\}\bigr]\\
&-3F\bigl[u(2-3u)p+v(2-3v)q+(u+v)(1-w)r\bigr]
-(u+v)F^2.
\end{aligned}
\]

Put $A_1=36uvpq-Q_1$ and $B_1=12uvpq-Q_1$. The other orientations follow by the cyclic permutation of both kinematics and parameter monomials and by the weights already listed in the common-measure note.

## Full cyclic numerator

Let $\epsilon=1-u-v-w$, and retain the elementary boundary subtraction

\[
C_{\rm e}=C_{\rm b}+\frac1{16uvw}\sum_{\rm cyc}\frac{K_u}{1-u}.
\]

Then the exact primitive formula and the scalar part of $C$ combine to

\[
\boxed{
\mathcal E^{(3)}_{uvw}
=\frac2{16uvw}\int d\mu_\alpha\,
\frac{\mathcal D(\alpha;u,v,w)}{F^5}-C_{\rm e},
}
\]

\[
\boxed{
\mathcal D=\sum_{\rm cyc}w\,[W_1A_1+3m_1B_1]-\epsilon F^2.
}
\]

All cyclic terms here share the same parameter point and denominator. The factor $3m_1$ includes the Mellin normalization subtraction. The formula uses the previously proved differentiation and logarithmic-moment domination; it does not require a new endpoint integration by parts.

## Interior negative point

Take $u=v=w=x$, $0<x<1/3$, and $\alpha_i=1$ for every $i$. This is an interior point of the projective section $\alpha_4=1$. Now

\[
F=6+3x,\qquad p=q=r=1,\qquad
W_1=W_2=W_3=W_*:=2\log^2 2+\operatorname{Li}_2(1/4),
\qquad m_i=-\zeta_2.
\]

Direct substitution gives

\[
B_1=B_2=B_3=B_*=6x(34-15x-x^2)>0,
\qquad A_i=B_*+24x^2.
\]

Consequently

\[
\boxed{
\mathcal D(\boldsymbol 1;x,x,x)
=3x\bigl[W_*(B_*+24x^2)-3\zeta_2B_*\bigr]
-(1-3x)(6+3x)^2<0.
}
\]

The sign has an elementary bound independent of numerical polylogarithm evaluation. From the defining positive integral,

\[
W_*\le\int_0^1\!\int_0^1\frac{da\,db}{a+b}=2\log2<2.
\]

Also $B_*>168x$ for $0<x<1/3$, so

\[
\frac{B_*+24x^2}{B_*}<\frac{22}{21},
\qquad
W_*\frac{B_*+24x^2}{B_*}<\frac{44}{21}<3<3\zeta_2.
\]

The bracket is strictly negative, and the remaining scalar term is nonpositive. Continuity gives an open negative parameter neighborhood. Diagonal points with $0<x<1/4$ belong to $P$, so this obstruction occurs inside the original kinematic domain.

This is stronger than testing three separate rung measures at unrelated parameter corners: cyclic combination in the common measure does not remove the negative density. A further parameter integration, normalized Mellin transformation, or a rearrangement with retained boundary terms may still give a positive representation of the same function. In particular, this observation does not decide the improved $\mathcal I_\eta-C_{\rm eff}$ separation, which already performs an essential integration before testing signs.

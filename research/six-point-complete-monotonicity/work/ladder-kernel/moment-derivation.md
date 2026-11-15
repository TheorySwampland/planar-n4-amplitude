# Centered Mellin moment for the odd enveloping ladder

This derivation concerns \(P=\mathcal O_2^{(1)}=-G_{5,49}\). It establishes the exact source equation for the centered Mellin representation. Boundary uniqueness and its positivity consequence are supplied in [the route note](../ladder-kernel.md). The argument is new research and remains pending independent review.

Let

\[
D=1+uX+vY,\quad q=\frac{(1+X)(1+Y)}{XY},\quad
K=\frac{\log(q/w)}{XY(q-w)},\quad
I_s=\int_0^\infty\!\int_0^\infty (X/Y)^s\frac K D\,dX\,dY,
\]

and B(s)=πs/sin(πs). The centered, normalized family is

\[
H_s=(u/v)^s I_s/B(s).
\]

The prefactor (u/v)^s is essential. Without it, the first-order differential equation contains the additional term ws(u−v)I_s.

## Differential operator

Use

\[
\mathscr D_1=w\{u(1-u)\partial_u+v(1-v)\partial_v
 -(1-u-v)(1-w)\partial_w+(1-u-v)\}.
\]

The source relations in arXiv:1806.01361v2 imply

\[
\mathscr D_1\left(-P/\sqrt\Delta\right)=S_P,
\qquad S_P=P^{y_w}=\Omega_2^{(1)}-4f_4.
\]

This follows from the appendix identity for x∂x+y∂y, since P^{a,b,c,m_w}=0 and P^{m_u}+P^{m_v}=0. Equality of P^{y_u} and P^{y_v} is not required.

The k-index recurrences give explicitly

\[
\Omega_0^{(1)}=A_2(u)+A_2(v),\quad
\Omega_1^{(1)}=2\{\operatorname{Li}_3(-m_u)-\operatorname{Li}_3(-m_v)\},
\quad\Omega_2^{(1)}=4\{A_4(u)+A_4(v)\},
\]

where m_x=(1−x)/x and A_n(x)=−Li_n(−m_x). For the k=2 formula, set r=(log m_u+log m_v)/2 and z=log m_v−log m_u. The recurrences give ∂zΩ_k^(1)=Ω_(k−1)^(1), k≥1, and ∂r²Ω_2^(1)=4Ω_0^(1). Integration fixes the formula up to an affine function of r, which vanishes by the u=v→1 boundary condition.

Thus, with d=log(u/v),

\[
S_P=4[A_4(u)+A_4(v)-f_4(u,v,w)],
\]

\[
f_4=\frac{d^4}{24}
 +\frac{d^2}{2}[2\zeta_2-\operatorname{Li}_2(1-w)]
 +H_{2,2}(1-w)-2\zeta_2\operatorname{Li}_2(1-w)+6\zeta_4.
\]

## Parameter integration by parts

Write k(q,w)=log(q/w)/(q−w), so K=k/(XY), and define

\[
C_s(u,v)=\int_0^\infty\!\int_0^\infty
 \frac{X^sY^{-s}}{D(1+X)(1+Y)}\,dX\,dY,
\]

\[
J_s(w)=\int_0^\infty\!\int_0^\infty
 X^{s-2}Y^{-s-2}\,\partial_q k(q,w)\,dX\,dY.
\]

Integration by parts in X,Y, using qk_q+wk_w=−k and k_q+k_w=−1/(qw), gives

\[
\mathscr D_1I_s=ws(u-v)I_s+wJ_s+(1-u-v)C_s.
\]

The centered prefactor cancels the first term, because the vector-field part of D1 sends log(u/v) to v−u:

\[
\mathscr D_1H_s=\frac{e^{sd}}{B(s)}[wJ_s+(1-u-v)C_s].
\]

All integrations by parts are valid first in a sufficiently small real strip around s=0 with positive u,v,w; endpoint terms vanish by power counting. Identities then continue analytically near s=0.

## Evaluation of C_s

Distinguish the analytic-index function of an argument m,

\[
\mathcal A_s(m)=\int_0^1 t^{-s-1}\log(1+mt)\,dt
 =-\sum_{k\ge0}s^k\operatorname{Li}_{k+2}(-m).
\]

Direct X integration and t=vY give

\[
\frac{(1-u-v)e^{sd}}{B(s)}C_s
=\frac1s\int_0^\infty t^{-s}[(1+t)^s-u^s]
 \left[\frac1{v+t}-\frac1{1-u+t}\right]dt.
\]

The piece containing (1+t)^s, after t=(1-y)/y and one elementary integration by parts, is

\[
\frac1s\log\frac{1-u}{v}
+\mathcal A_s(m_v)-\mathcal A_s(n_u),\qquad n_u=\frac u{1-u}.
\]

The remaining beta integral is

\[
-\frac{B(s)}{s^2}\left[e^{sd}-n_u^s\right].
\]

Euler reflection gives the elementary inversion identity

\[
\mathcal A_s(n)+\mathcal A_{-s}(1/n)
=\frac{B(s)n^s-1-s\log n}{s^2}.
\]

For example, differentiating both sides with respect to log n reduces the identity to ∫₀∞ t^(−s)/(1+t)dt=π/sin(πs); the constant follows at n=1 by the alternating-zeta generating series. Combining these expressions proves

\[
\boxed{
\frac{(1-u-v)e^{sd}}{B(s)}C_s
=\mathcal A_{-s}(m_u)+\mathcal A_s(m_v)
 +\frac{1+sd-e^{sd}B(s)}{s^2}.}
\]

## Evaluation of J_s from the complete (1,1,w) line

At u=v=1, integrating X first and substituting Y=a/(1−a) gives

\[
\frac{I_s(1,1,w)}{B(s)}
=\frac1{s^2}\int_0^\infty\frac{dt}{w+t}
\left[B(s)\,{}_2F_1(1+s,1-s;1;-t)-\frac1{1+t}\right].
\]

The Gauss Stieltjes identity

\[
\int_0^\infty\frac{{}_2F_1(a,b;1;-t)}{w+t}\,dt
=\Gamma(a)\Gamma(b)\,{}_2F_1(a,b;2;1-w),\quad a+b=2,
\]

holds for a,b close to 1. A proof takes Mellin transforms in w. Both sides have transform Γ(z)²Γ(a−z)Γ(b−z)/[Γ(a)Γ(b)] in the common strip 0<Re z<min(Re a,Re b). Consequently

\[
\frac{I_s(1,1,w)}{B(s)}
=\frac{B(s)^2\,{}_2F_1(1+s,1-s;2;1-w)-L(w)}{s^2},
\quad L(w)=\frac{-\log w}{1-w}.
\]

The hypergeometric equation gives

\[
\mathscr D_1\frac{I_s(1,1,w)}{B(s)}
=\frac{1-B(s)^2\,{}_2F_1(-s,s;1;1-w)}{s^2}.
\]

Moreover, direct beta integration gives C_s(1,1)/B(s)=[B(s)−1]/s². The IBP identity therefore implies

\[
\boxed{\frac{wJ_s(w)}{B(s)}
=\frac{B(s)-B(s)^2\,{}_2F_1(-s,s;1;1-w)}{s^2}.}
\]

## Matching the pure source

Combining the boxed formulas,

\[
\mathscr D_1H_s
=\mathcal A_{-s}(m_u)+\mathcal A_s(m_v)
 +\frac{1+sd-e^{sd}B(s)^2\,{}_2F_1(-s,s;1;1-w)}{s^2}.
\]

The source's exact line formula is

\[
\Omega(1,1,w,g^2)
=-\left(\frac{\pi g}{\sinh\pi g}\right)^2{}_2F_1(ig,-ig;1;1-w).
\]

Since f_n=−Σ_i d^(n−2i)Ω^(i)(1,1,w)/(n−2i)!, the last fraction equals −Σ_(k≥0)s^k f_(k+2). Therefore

\[
\mathscr D_1H_s
=\sum_{k\ge0}s^k[(-1)^kA_{k+2}(u)+A_{k+2}(v)-f_{k+2}].
\]

In particular,

\[
\boxed{\mathscr D_1\bigl(4[s^2]H_s\bigr)=S_P.}
\]

This proves the desired source equation exactly. The resulting scalar formula is

\[
4[s^2]H_s
=2\int\frac{K}{D}\log^2\frac{uX}{vY}\,dX\,dY-4\zeta_2\Phi_6.
\]

The same derivation proves the complete (1,1,w) boundary identity: 4[s²]H_s(1,1,w)=−4Ω^(3)_w(1,1,w), which equals −P(1,1,w)/sqrtΔ in the source's branch convention.

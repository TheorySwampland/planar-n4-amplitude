# Scalar odd-ladder kernel

Research date: 2026-11-15. The full all-loop amplitude proposition remains unresolved. This route studies the exact odd ladder combinations in [the three-loop coproduct decomposition](three-loop.md), without revisiting the established two-loop theorem.

## Result

For the enveloping ladder \(P=\mathcal O_2^{(1)}=-G_{5,49}\), the scalar normalization

\[
H_P=-\frac{P}{\sqrt\Delta}
\]

has a positive integral representation that proves complete monotonicity in all three variables throughout the positive Euclidean octant. The corresponding cyclic statements hold for \(P_2,P_3\). An intermediate representation also shows the stronger Stieltjes property in its third argument \(w\) for fixed positive \(u,v\).

Subsequent work [proved complete monotonicity of every physical scalar odd ladder](physical-ladder.md), including the weight-five ladder \(-\mathcal O^{(2)}/\sqrt\Delta\). The full three-loop derivative still includes a negative even contribution; positivity of separate odd terms alone does not finish the amplitude argument.

The new identities below are pending independent review. Their physical input is the exact ladder-space differential system of [arXiv:1806.01361v2](https://arxiv.org/abs/1806.01361v2), preserved with provenance in [the two-loop source archive](two-loop/source/README.md), and the scalar hexagon kernel already derived in [the two-loop note](two-loop.md).

## Centered Mellin representation

Use

\[
D=1+uX+vY,\qquad q=\frac{(1+X)(1+Y)}{XY},\qquad
K(X,Y;w)=\frac{\log(q/w)}{XY(q-w)}.
\]

Define, for \(s\) in a sufficiently small strip about zero,

\[
I_s(u,v,w)=\int_0^\infty\!\int_0^\infty
\left(\frac XY\right)^s\frac{K(X,Y;w)}{D}\,dX\,dY,
\]

\[
B(s)=\Gamma(1+s)\Gamma(1-s)=\frac{\pi s}{\sin\pi s},\qquad
J_s(u,v,w)=\left(\frac uv\right)^s\frac{I_s(u,v,w)}{B(s)}.
\]

The exact identification is

\[
\boxed{\quad -\frac{P(u,v,w)}{\sqrt\Delta}=4[s^2]J_s(u,v,w).\quad}
\]

Equivalently,

\[
H_P=2\int\frac K D\log^2\frac{uX}{vY}\,dX\,dY-4\zeta_2\Phi_6.
\]

The last expression by itself is a difference of positive terms and does not prove positivity. Integrating out one parameter before extracting the coefficient resolves that subtraction.

The factor \((u/v)^s\) is essential. Omitting it gives the right value on the symmetric locus but wrong transverse derivatives. Such an uncentered expression cannot be used to infer a failure of complete monotonicity for \(P\).

## Exact identification

Introduce the scalar first-order operator

\[
\mathscr D_1=w\left[u(1-u)\partial_u+v(1-v)\partial_v
-(1-u-v)(1-w)\partial_w+(1-u-v)\right].
\]

The source equations `Omega space`, `Omega space remaining`, and the appendix identity for \(x\partial_x+y\partial_y\) imply

\[
\mathscr D_1H_P=P^{y_w}
=4[A_4(u)+A_4(v)-f_4(u,v,w)],
\qquad A_4(x)=-\operatorname{Li}_4(1-1/x),
\]

where, with \(d=\log(u/v)\),

\[
f_4=\frac{d^4}{24}
+\frac{d^2}{2}[2\zeta_2-\operatorname{Li}_2(1-w)]
+H_{2,2}(1-w)-2\zeta_2\operatorname{Li}_2(1-w)+6\zeta_4.
\]

[The source-equation derivation](ladder-kernel/moment-derivation.md) evaluates \(\mathscr D_1J_s\) by parameter integration by parts and beta integrals. With \(m_x=(1-x)/x\) and

\[
\mathcal A_s(m)=\int_0^1t^{-s-1}\log(1+mt)\,dt
=-\sum_{k\ge0}s^k\operatorname{Li}_{k+2}(-m),
\]

the result is

\[
\mathscr D_1J_s
=\mathcal A_{-s}(m_u)+\mathcal A_s(m_v)
+\frac{1+sd-e^{sd}B(s)^2{}_2F_1(-s,s;1;1-w)}{s^2}.
\]

Its \(4[s^2]\) coefficient is exactly the displayed source for \(H_P\). Thus their difference satisfies the homogeneous equation \(\mathscr D_1R=0\).

Here is a boundary uniqueness argument that does not assume vanishing at a collinear endpoint. Set

\[
d_u=1-(1-\lambda)u,\quad d_v=1-(1-\lambda)v,\quad
\mu_\lambda=\frac{\lambda}{d_ud_v},
\]

\[
U_\lambda=\frac{\lambda u}{d_u},\qquad
V_\lambda=\frac{\lambda v}{d_v},\qquad
W_\lambda=1-\frac{\lambda(1-w)}{d_ud_v}.
\]

These are the characteristics of the vector-field part of \(\mathscr D_1\), with \(\lambda=e^\tau\). For a homogeneous solution,

\[
\mu_\lambda R(U_\lambda,V_\lambda,W_\lambda)=R(u,v,w).
\]

Work first in the open subset \((u,v,w)\in(0,1)^3\) with \(\Delta<0\). The quadratic

\[
F_\lambda=d_ud_v-\lambda(1-w)
\]

has positive leading coefficient \(uv\) and discriminant \(\Delta<0\), so it is positive for every \(\lambda\ge1\). The characteristic remains in the positive octant and tends to \((1,1,1)\) as \(\lambda\to\infty\), while \(\mu_\lambda\to0\).

Both scalar functions are bounded near that point. For the Mellin integral, local domination follows from positive parameters and their integrable logarithmic moments. For the ladder, this is the usual Euclidean regularity of an odd hexagon function after division by its parity factor \(\sqrt\Delta\); the source's regular solution and its line formulas select this branch. Therefore \(R=0\) in that open subset. Real-analytic continuation of the scalar functions across the removable \(\Delta=0\) locus establishes the identity on the connected positive Euclidean octant, including \(P\).

This argument makes its regularity input explicit. A solution with an unphysical singularity at \((1,1,1)\) would not satisfy the same uniqueness condition.

## Positive Stieltjes representation

The scalar kernel has the positive form

\[
K(X,Y;w)=\int_0^\infty
\frac{dt}{(w+t)[(1+X)(1+Y)+tXY]}.
\]

In \(J_s\), rescale \(x=uX\), \(y=vY\). The centering factor becomes \((x/y)^s\), and

\[
J_s=\frac1{B(s)}\int_0^\infty\!\int_0^\infty\!\int_0^\infty
\frac{(x/y)^s\,dt\,dx\,dy}
{(w+t)(1+x+y)[(u+x)(v+y)+txy]}.
\]

For fixed \(x,t\), define

\[
A=1+x,\quad C=v(u+x),\quad E=u+(1+t)x,
\quad a=\frac xA,\quad b=\frac{xE}{C}.
\]

The beta integral over \(y\) cancels the normalization \(B(s)\):

\[
J_s=\int_0^\infty\!\int_0^\infty
\frac{a^s-b^s}{s(w+t)(C-AE)}\,dt\,dx.
\]

Writing \(Z_\theta=a+\theta(b-a)>0\), the divided power becomes a positive integral,

\[
\boxed{
J_s=\int_0^\infty\!\int_0^\infty\!\int_0^1
\frac{x\,Z_\theta^{s-1}}{AC(w+t)}\,d\theta\,dx\,dt.
}
\]

The apparent coincidence singularity at \(a=b\) has disappeared. Extracting the coefficient gives

\[
\boxed{
H_P(u,v,w)
=2\int_0^\infty\!\int_0^\infty\!\int_0^1
\frac{x\log^2Z_\theta}{AC\,Z_\theta\,(w+t)}\,d\theta\,dx\,dt.
}
\]

The integrand is nonnegative. It also makes every signed \(w\) derivative nonnegative, because \(w\) occurs only in \((w+t)^{-1}\). Differentiation is justified locally by bounding \((w+t)^{-1}\) on compact positive \(w\) intervals and using the finite undifferentiated logarithmic moment.

The arguments \(Z_\theta\) depend on \(u,v\), so this intermediate representation does not make their derivative signs manifest. Returning to the original affine Feynman parameters resolves that issue.

## Complete monotonicity in every variable

Use the scalar-hexagon Feynman representation of arXiv:1104.2787v1, equation (7), in the same conformal gauge as equation (8), and fix \(\alpha_4=1\). The centered moment has the exact lift

\[
J_s=\frac{2}{B(s)}\int_{\alpha_1,\alpha_2,\alpha_3,\alpha_5,\alpha_6>0}
\left(\frac{\alpha_3}{\alpha_5}\right)^sF^{-3}\,
d\alpha_1d\alpha_2d\alpha_3d\alpha_5d\alpha_6.
\]

The ratio \(\alpha_3/\alpha_5\) is unchanged by the projective rescaling used in the reduced hexagon kernel. It becomes \(x/y\), and then \(uX/(vY)\), so this is precisely the centered family above.

Set

\[
x=\alpha_3,\quad y=\alpha_5,\quad
A=\alpha_1+\alpha_6,\quad B_0=\alpha_1+\alpha_2,
\]

\[
C=\alpha_1+v\alpha_2+u\alpha_6+w\alpha_2\alpha_6.
\]

Then

\[
F=xy+Ax+B_0y+C.
\]

The normalization \(B(s)\) must still be handled before extracting even coefficients. The following elementary Mellin-density identity does so.

For \(c>0\), define

\[
M_p(s,c)=\frac1{B(s)}\int_0^\infty\!\int_0^\infty
\frac{(\xi/\eta)^s}{(\xi\eta+\xi+\eta+c)^p}\,d\xi\,d\eta.
\]

At \(p=2\), integrate \(\eta\) using a beta integral:

\[
M_2(s,c)=\int_0^\infty
\frac{1}{(\xi+1)(\xi+c)}
\left[\frac{\xi(\xi+1)}{\xi+c}\right]^s\,d\xi.
\]

The substitution \(r=\xi(\xi+1)/(\xi+c)\) is strictly increasing from zero to infinity. Its positive inverse is

\[
\xi=\frac{r-1+d}{2},\qquad d=\sqrt{(r-1)^2+4rc},
\]

and its Jacobian yields

\[
\boxed{
M_2(s,c)=\int_0^\infty r^s\rho_2(r,c)\,dr,
\qquad \rho_2(r,c)=\frac{2}{d(1+r+d)}.
}
\]

The function \(\rho_2(r,c)\) is CM in \(c\). For completeness, it has the positive Laplace representation

\[
\rho_2(r,c)=\frac{2}{\sqrt\pi}\int_0^\infty\!\int_0^\infty
\sigma^{-1/2}
\exp\!\left[-(1+r)t-\sigma(r-1)^2-4r\sigma c-\frac{t^2}{4\sigma}\right]
\,d\sigma\,dt.
\]

This follows from integrating \(e^{-(1+r)t}e^{-dt}/d\), using the elementary Gaussian-Laplace representation of \(e^{-dt}/d\). Differentiation in \(c\) only inserts powers of \(-4r\sigma\).

Since \(\partial_cM_2=-2M_3\),

\[
M_3(s,c)=\int_0^\infty r^s\rho_3(r,c)\,dr,
\]

\[
\rho_3=-\frac12\partial_c\rho_2
=\frac{2r(1+r+2d)}{d^3(1+r+d)^2}.
\]

Thus \(\rho_3\), too, is nonnegative and CM in \(c\). More generally,
\(\rho_p=(-\partial_c)^{p-2}\rho_2/(p-1)!\) gives a nonnegative density for every integer \(p\ge2\).

In the original integral rescale \(x=B_0\xi\), \(y=A\eta\), and put \(c=C/(AB_0)\). The final representation is

\[
J_s=2\int_{\alpha_1,\alpha_2,\alpha_6,r>0}
\frac{(rB_0/A)^s}{(AB_0)^2}\,
\rho_3\!\left(r,\frac{C}{AB_0}\right)
\,dr\,d\alpha_1d\alpha_2d\alpha_6.
\]

Taking \(4[s^2]\) gives the desired positive CM kernel:

\[
\boxed{
H_P(u,v,w)=4\int_{\alpha_1,\alpha_2,\alpha_6,r>0}
\frac{\log^2(rB_0/A)}{(AB_0)^2}\,
\rho_3\!\left(r,\frac{\alpha_1+u\alpha_6+v\alpha_2+w\alpha_2\alpha_6}{AB_0}\right)
\,dr\,d\alpha_1d\alpha_2d\alpha_6.
}
\]

Every factor outside \(\rho_3\) is nonnegative and independent of the kinematics. Its argument is affine in \(u,v,w\), with nonnegative coefficients. Since \(\rho_3\) is CM in that argument, the boxed integrand is CM in all three variables. Positive integration proves the result.

Differentiation under the integral is justified locally at every positive point. One may use the displayed Laplace density: on a compact set bounded below by positive \(u_0,v_0,w_0\), every polynomial factor from differentiation is bounded by a constant times the exponential at a strictly smaller positive point. That dominating integral is finite by the convergent Mellin representation with an integrable logarithmic moment. Equivalently, in the original affine Feynman integral, each derivative inserts \(\alpha_6/F\), \(\alpha_2/F\), or \(\alpha_2\alpha_6/F\), bounded by \(u^{-1}\), \(v^{-1}\), or \(w^{-1}\). The Mellin parameter can be kept in a small common strip around zero on such compact sets. These bounds justify all derivative orders and coefficient extraction.

The same positive density proves an infinite mathematical family:

\[
[s^{2m}]J_s
=\frac{2}{(2m)!}\int
\frac{\log^{2m}(rB_0/A)}{(AB_0)^2}\rho_3(r,c)\,dr\,d\alpha_1d\alpha_2d\alpha_6
\]

is CM on the positive octant for every \(m\ge0\). This statement concerns the explicitly defined Mellin family. Only the identifications at \(m=0\) with \(\Phi_6\) and at \(m=1\) with \(-P/(4\sqrt\Delta)\) are used here; no higher physical-ladder identification or all-loop amplitude conclusion is assumed.

## Physical odd ladder

The direct characteristic approach below is retained as an explored route with its original endpoint and source-sign gaps. The separate [positive Wilson-loop recursion](physical-ladder.md) now proves the physical kernel theorem without relying on those missing steps.

An alternative [face kernel](ladder-kernel/face-moment.md) gives a simple product of affine denominators for $J_s(u,v,1)$. It is retained as a reusable boundary mechanism; the preceding density argument already proves the stronger result for arbitrary positive $w$.

For \(H_L=-\mathcal O^{(L)}/\sqrt\Delta\), the same source gives

\[
\mathscr D_1H_L=\Omega^{(L)}.
\]

Along the preceding characteristics, the exact finite-cutoff Green identity is

\[
H_L(u,v,w)
=\mu_\eta H_L(U_\eta,V_\eta,W_\eta)
+\int_\eta^1\frac{\Omega^{(L)}(U_\lambda,V_\lambda,W_\lambda)}{F_\lambda}\,d\lambda,
\qquad0<\eta<1.
\]

For a starting point in \(P\), this segment stays in \(P\), since

\[
1-U_\lambda-V_\lambda-W_\lambda
=\mu_\lambda[1-u-v-w+2uv(1-\lambda)]>0,
\qquad \Delta(U_\lambda,V_\lambda,W_\lambda)=\mu_\lambda^2\Delta.
\]

Passing to \(\eta=0\) requires a boundary estimate: the boundary term equals \(-\mathcal O^{(L)}(U_\eta,V_\eta,W_\eta)/\sqrt\Delta\). Logarithmic growth of the pure odd function does not imply that this tends to zero. Furthermore, pointwise positivity of \(\Omega^{(2)}\) along the flow has not been established by the two-loop amplitude theorem, and this rational change of variables does not automatically preserve complete monotonicity. These are substantive gaps in this physical-ladder route.

## Diagnostic

[moment-diagnostic.py](ladder-kernel/moment-diagnostic.py) implements a small, reproducible floating-point check of the centered moment. Run it with

```sh
uv run research/six-point-complete-monotonicity/work/ladder-kernel/moment-diagnostic.py
```

At \((u,v,w)=(0.1,0.1,0.1)\), the 320-node quadrature gives \(H_P=267.934996828812\) and \(uv\partial_u\partial_vH_P=13.021751286485\). The separately continued author basis gives \(267.934996828848\) and \(13.021751286487\), respectively. The small difference is consistent with the quadrature's finite parameter cutoff; these figures are not interval certificates. The exact identification rests on the differential equation and regularity argument above.

The initial uncentered moment gave a negative mixed derivative at this point. The discrepancy was resolved by deriving the missing \((u/v)^s\) factor, not by interpreting that diagnostic as a counterexample to the actual ladder or amplitude.

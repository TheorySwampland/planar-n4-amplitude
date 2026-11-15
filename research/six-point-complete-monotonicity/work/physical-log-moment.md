# Physical rung with a logarithmic moment

Research date: 2026-11-15. The physical-rung logarithmic family has an exact inhomogeneous Horn source that is absent from the excluded pure-quartic scalar-hexagon ansatz. Differentiating the rung weight produces rational factors multiplying a logarithm of a parameter sum; its quadratic Mellin coefficient is therefore a concrete cubic-log source candidate. This note does not identify that source with $G[6,112]$, establish purity, or match a four-loop primitive coproduct. It is a bounded construction and first-source calculation for the next bulk-sector candidate.

## Family and normalization

Use the projective polynomial and measure in [hexagon-weight.md](hexagon-weight.md). Fix the physical orientation

\[
A=\frac{\alpha_4}{\alpha_3},\qquad B=\frac{\alpha_4}{\alpha_5},\qquad
W(A,B)=\int_0^A\!\int_0^B\frac{da\,db}{a+b+ab}.
\]

Its zero-moment scalar kernel is the exact physical ladder

\[
H_2=-\frac{\mathcal O^{(2)}}{\sqrt\Delta}
=2\int d\mu_\alpha\frac{W(A,B)}{F^3}.
\]

For any parameter weight $f(A,B)$ define

\[
\mathcal J_f(s,t)=
\frac2{\Gamma(1+s)\Gamma(1+t)\Gamma(1-s-t)}
\int d\mu_\alpha\,
\frac{\alpha_1^s\alpha_3^t\alpha_5^{-s-t}f(A,B)}{F^3}.
\tag{1}
\]

Thus $\mathcal J_W(0,0)=H_2$. The generator is initially defined in a sufficiently small common Mellin neighborhood. The logarithmic growth of $W$ at infinity and its vanishing at a parameter axis leave a neighborhood of convergent exponent deformations; the same parameter estimates control its derivatives $A W_A$ and $B W_B$. Equivalently, one may keep finite positive projective cutoffs during parameter scaling and pass to the limit with these convergent moments. The gamma factor in (1) is kinematics independent and is retained throughout.

Choose the three cyclic logarithms

\[
\ell_1=\log(\alpha_3/\alpha_5),\quad
\ell_2=\log(\alpha_1/\alpha_3),\quad
\ell_3=\log(\alpha_5/\alpha_1).
\]

For the current physical orientation, the three proposed raw quadratic moments are

\[
K_{1j}=2\int d\mu_\alpha\frac{W(A,B)\ell_j^2}{F^3}.
\]

They are obtained on the three rays

\[
(s,t)=(0,\sigma),\quad(\sigma,-\sigma),\quad(-\sigma,0),
\]

respectively. On each ray the normalization is $\Gamma(1+\sigma)\Gamma(1-\sigma)$, so the exact relation is

\[
\boxed{
K_{1j}=2[\sigma^2]\mathcal J_W\big|_{\text{ray }j}+2\zeta_2H_2.
}
\tag{2}
\]

Cycling the physical rung gives the remaining $K_{ij}$. The raw $K_{ij}$ are globally CM by their nonnegative parameter weights and the affine dependence of $F$ on $u,v,w$. This fact alone supplies no purity or primitive-span identification. The normalized coefficient in (2) is a difference of CM functions and is not assigned a sign here.

## Inhomogeneous projective Euler identity

Temporarily restore the nine edge coefficients exactly as in [the joint differential derivation](joint-mellin/differential.md), and keep the exponent vector

\[
\nu=(1+s,1,1+t,1,1-s-t,1).
\]

Define weight derivatives $E_A=A\partial_A$ and $E_B=B\partial_B$. Parameter scaling gives

\[
\sum_{e\ni i}\theta_e\mathcal J_f
=-\nu_i\mathcal J_f-\mathcal J_{\alpha_i\partial_i f}.
\tag{3}
\]

For a weight depending only on $A,B$,

\[
\alpha_3\partial_3 f=-E_Af,\qquad
\alpha_5\partial_5 f=-E_Bf,\qquad
\alpha_4\partial_4 f=(E_A+E_B)f,
\]

and the other three derivatives vanish. Solving the six Euler equations yields

\[
\begin{aligned}
\theta_{13}\mathcal J_f&=(\theta_u-s-t)\mathcal J_f+\mathcal J_{E_Af},\\
\theta_{15}\mathcal J_f&=(\theta_v+t)\mathcal J_f+\mathcal J_{E_Bf},\\
\theta_{35}\mathcal J_f&=(\theta_w+s)\mathcal J_f,\\
\theta_{14}\mathcal J_f&=-(1+\theta_u+\theta_v)\mathcal J_f-\mathcal J_{E_Af+E_Bf},\\
\theta_{36}\mathcal J_f&=-(1+\theta_u+\theta_w)\mathcal J_f,\\
\theta_{25}\mathcal J_f&=-(1+\theta_v+\theta_w)\mathcal J_f.
\end{aligned}
\tag{4}
\]

All kinematic Euler operators commute with the weight derivatives. Unlike the unweighted joint family, two fixed-edge operators now have explicit nonzero sources. This is a full-function identity from the parameter integral, not a choice of coproduct constants.

## First exact source equation

The toric box identities are unchanged by a parameter weight: the inserted edge monomials still agree pointwise. Write $L_u(s,t),L_v(s,t),L_w(s,t)$ for the three homogeneous Horn operators in [the joint-family equation](joint-mellin/differential.md). Substituting (4) into the three box identities gives

\[
\boxed{
L_u(s,t)\mathcal J_f
=-\theta_u\mathcal J_{E_Af}
+u(1+\theta_u+\theta_w)\mathcal J_{E_Af+E_Bf},
}
\tag{5a}
\]

\[
\boxed{
L_v(s,t)\mathcal J_f
=-\theta_v\mathcal J_{E_Bf}
+v(1+\theta_v+\theta_w)\mathcal J_{E_Af+E_Bf},
}
\tag{5b}
\]

\[
\boxed{L_w(s,t)\mathcal J_f=0.}
\tag{5c}
\]

For example, the first box is $\partial_{13}\partial_{46}=\partial_{14}\partial_{36}$. Its left side contains $\theta_u\mathcal J_{E_Af}$, whereas its right side contains $u(1+\theta_u+\theta_w)\mathcal J_{E_Af+E_Bf}$. Keeping both terms fixes the signs in (5a). There is no corresponding source in the third box, because its two fixed matching edges and its odd edge have no surviving weight derivative in (4).

For $f=W$, the source weights are explicitly

\[
E_AW=\frac{A}{1+A}\log\frac{A+B+AB}{A},\qquad
E_BW=\frac{B}{1+B}\log\frac{A+B+AB}{B}.
\]

In homogeneous parameters this becomes

\[
\boxed{
E_AW=\frac{\alpha_4}{\alpha_3+\alpha_4}
\log\frac{\alpha_3+\alpha_4+\alpha_5}{\alpha_5},
\qquad
E_BW=\frac{\alpha_4}{\alpha_5+\alpha_4}
\log\frac{\alpha_3+\alpha_4+\alpha_5}{\alpha_3}.
}
\tag{6}
\]

The weight-two dilogarithmic rung has therefore differentiated to a rational factor times one logarithm. At quadratic Mellin degree, (6) supplies rational factors times cubic logarithmic weights, together with the explicit gamma-normalization terms. The logarithm of $\alpha_3+\alpha_4+\alpha_5$ is not a polynomial in the two odd-parameter ratio logarithms of the excluded joint-quartic ansatz.

For any of the three rays, if $Q$ denotes either source weight in (6),

\[
[\sigma^2]\mathcal J_Q
=\int d\mu_\alpha\frac{Q\ell_j^2}{F^3}
-2\zeta_2\int d\mu_\alpha\frac{Q}{F^3}.
\tag{7}
\]

Thus (5) and (7) retain the full normalization and provide the first concrete source for all nine proposed raw moments. They also show why the previous homogeneous Horn exclusion for the pure quartic family does not automatically exclude this family.

The complementary [weighted kinematic Mellin transform](physical-log-moment/mellin-transform.md) now fixes the branch independently of a differential ansatz. It equals the unweighted exact gamma product multiplied by the Dirichlet expectation $\mathbb E[W(r/p,r/q)]$, with parameters $(a+s+t,b-t,1-a-b)$. The additional rung factor retains the physical normalization and all branch constants; its endpoint convergence and parameter derivatives are controlled on strict Mellin substrips. This does not yet evaluate the source families in (6)–(7), reduce the Dirichlet factor to polygamma functions, or identify a pure coproduct component.

## Remaining primitive test

The source (6) has the expected logarithmic degree to contribute a weight-six pure source if the physical-log candidate is pure of weight seven after multiplication by $\sqrt\Delta$. Its parameter form is more general than a cubic polynomial in the odd ratio logarithms. It has not been reduced by integration by parts to the normalized joint-cubic family, and no coefficient of $G[6,112]$ has been inferred from its appearance.

In particular, $L_u,L_v,L_w$ are ordinary kinematic differential operators, whereas $C_a,C_b,C_c$ and the seven-step primitive witness are operators on the graded pure-function coproduct. Equations (5) do not identify a $C_b$ component without the intermediate pure-function representation. Positivity of the raw integral also does not imply that representation.

The next useful calculation is therefore a reduction or pure-basis identification of the explicit source family $\mathcal J_{E_AW}$ and $\mathcal J_{E_BW}$ through quadratic Mellin degree, with the constants in (7) retained. A successful identification could feed the inhomogeneous equations into the same exact primitive test already used for the excluded quartic ansatz. If this source carries the required new degree-six class, that would be concrete evidence for a relevant degree-seven image; if it does not, the failure would give a sharper exclusion of this weighted family.

No large differential solve, numerical scan, or primitive-image claim is part of the present assessment. The established result is the explicit new source system (5)–(7).

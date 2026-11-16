# Physical rung with a logarithmic moment

Research date: 2026-11-15. The physical-rung logarithmic family has exact source equations, a closed third-order equation, and uniform purity over an algebraic MPL alphabet. Its raw square moments are globally CM. Both first moments are now excluded from the complete physical first-entry weight-six hexagon space, already at maximal-symbol level. This does not distinguish nonphysical first entries from a broader alphabet, or determine a four-loop primitive match. The new derivations await independent review.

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

The independent [uniform-weight proof](physical-log-moment/purity.md) now establishes that $\sqrt\Delta[s^pt^q]\mathcal J_W$ is pure of weight $5+p+q$ over an algebraic MPL alphabet. Its three simple-pole integrations retain the same quadratic denominator and conic as the unweighted family; the rung adds a linear intermediate letter. This proves purity without assuming the supplied basis is complete, but does not identify the final alphabet with the nine hexagon letters.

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

## Evaluated source and closed equation

The complementary [weighted kinematic Mellin transform](physical-log-moment/mellin-transform.md) fixes the branch independently of a differential ansatz. It equals the unweighted exact gamma product multiplied by the Dirichlet expectation $\mathbb E[W(r/p,r/q)]$, with parameters $(a+s+t,b-t,1-a-b)$.

The [Dirichlet reduction](physical-log-moment/dirichlet-source.md) now evaluates both source factors exactly. Writing $A=a+s+t$, $B=b-t$, $C=1-a-b$, $T=1+s$, and $\mathfrak D(x,y)=[\psi(y)-\psi(x)]/(y-x)$, it gives

\[
\widehat{\mathcal J_{E_AW}}=\widehat{\mathcal J}\,C\mathfrak D(B,T),
\qquad
\widehat{\mathcal J_{E_BW}}=\widehat{\mathcal J}\,C\mathfrak D(A,T).
\]

These divided differences have no pole at coincident arguments. The note gives their complete normalized quadratic derivatives and an exact one-dimensional source integral involving only the already identified joint moments of degree at most two. It also evaluates the full rung factor in polygammas at $s=0$ and supplies convergent differentiated series when $s$ varies. No multidimensional source expectation remains unevaluated.

The [auxiliary Horn closure](physical-log-moment/source-horn.md) converts these transforms into a finite differential system. Their difference gives a source identity with the gamma terms retained. [Finite source elimination](physical-log-moment/elimination.md) then removes both unknown sources from the weighted equation. With $U=u\partial_u$, $V=v\partial_v$, $W=w\partial_w$, $X=u(1+U+W)$, and $Y=v(1+V+W)$,

\[
\boxed{
(1+s)[(Y-V)L_u+(U-X)L_v]\mathcal J_W
=(UV-UY-VX)(1+U+V)
[\partial_t+\psi(1+t)-\psi(1-s-t)]\mathcal J.
}
\]

Together with $L_w\mathcal J_W=0$, this supplies finite constraints on all quadratic weighted moments using the unweighted moments through cubic degree. The cancellation of an intermediate Euler factor is proved on the physical branch by a strict Mellin growth bound; it is not a formal division by an operator with an ignored kernel. The [integral reflection](physical-log-moment/reflection.md) supplies further exact symmetry constraints under $(u,v,t)\mapsto(v,u,-s-t)$.

## Remaining primitive test

The source (6) has a parameter form more general than a cubic polynomial in the odd ratio logarithms. Its reduction now produces the known joint cubic family in the closed equation, but no coefficient of $G[6,112]$ in the physical weighted kernel has been inferred merely from that appearance. The individual auxiliary source functions already exceed the two old pure weight-four directions at zero Mellin degree; they cannot simply be placed in that restricted basis.

In particular, $L_u,L_v,L_w$ are ordinary kinematic differential operators, whereas $C_a,C_b,C_c$ and the seven-step primitive witness are operators on the graded pure-function coproduct. Equations (5) do not identify a $C_b$ component without the intermediate pure-function representation. Positivity of the raw integral also does not imply that representation.

The next useful calculation is a controlled function-space identification of the weighted moments from the closed equations and their physical Mellin branch data, including all product and normalization terms. A successful identification can feed the same exact primitive test already used for the excluded quartic ansatz. The closed equations are necessary constraints and do not by themselves fix every homogeneous solution or establish completeness of a chosen pure basis.

The first [bounded identification test](physical-log-moment/identification.md) verifies the physical zero moment exactly and exhibits a nonzero cubic primitive projection in the known source combination. Both first moments nevertheless fail the supplied thirteen-dimensional odd weight-six ansatz and its minimal period extension. These failures do not cover general products of kinematic logarithms and lower-weight functions. They therefore do not exclude the weighted family or prove that it is impure; a larger product space and the physical branch comparison remain necessary.

The [explicit product extension](physical-log-moment/product-space.md) was excluded by an exact differential certificate. The larger [complete published hexagon basis](physical-log-moment/source-extension.md), with all 122 physical weight-six directions, has now been tested as well. The [full-function matrix](physical-log-moment/full-basis-fit.md) has rank 121 and either augmented rank 122; its left certificate is nonzero on both sources. The [maximal-symbol matrix](physical-log-moment/full-basis-symbol-fit.md) has rank 115 and either augmented rank 116. Therefore neither omitted supplied-basis products nor period-only additions within the complete physical first-entry class can repair the mismatch.

The complete adapter needed an [apparent $Q_{\rm ep}$ source period correction](physical-log-moment/full-basis-period.md), fixed by the finite boundary and all imported integrability equations. That issue is recorded separately and the original sources are unchanged. The maximal-symbol exclusion is independent of the correction, since it is proportional to $\zeta_4$.

The conclusion does not exclude a nine-letter representation with nonphysical first entries or other lower algebraic-MPL terms. It also does not rule out cancellations among a larger family of quadratic kernels. No such cancellation or higher-degree physical projection has been established, so no quadratic basis escalation follows from the current results.

The [two-source quotient calculation](physical-log-moment/full-basis-combination.md) further proves that no nonzero constant combination of $h_{10}$ and $h_{01}$ for this fixed rung orientation has a physical first-entry symbol. Its two exact witnesses give the identity matrix on the two sources. In particular, the centered first moment fails as well. The obstruction cannot be removed by choosing another Mellin tangent or changing a kinematics-independent normalization; cancellations in even moments or between distinct rung orientations are separate, untested possibilities.

The [fixed-rung ray theorem](physical-log-moment/ray.md) separately excludes identifying the aligned quadratic moment with any same-orientation indexed weight-seven ladder combination. Its exact Stieltjes density has a different threshold order, even though [the highest origin logarithms](physical-log-moment/aligned.md) match one such combination. The established degree-zero seed is the physical Catalan combination. Higher fixed-rung moments must be determined from their own integral and differential system, without assuming an indexed-ladder normalization.

The [full coupled-source branch theorem](physical-log-moment/branch-source.md) supplies explicit homogeneous lifts of base kinematic weight at most four and a sixteen-dimensional homogeneous tuple space. This can control primitive ambiguities once a candidate satisfies the full source block. It does not turn a fit to $D_3+L_w$ alone into an integral identity. [Aligned origin data](physical-log-moment/branch-origin.md) fix complete physical leading-power polynomials through the first aligned moment, including zeta terms. The logarithmic homogeneous lift has its own [first-entry basis obstruction](physical-log-moment/branch-log-identification.md), so it must not be silently restricted to the old function class.

No primitive-image claim for this weighted family is part of the present assessment. The established result is its positive raw kernel, exact source evaluation, finite auxiliary closure, and source-free third-order equation with controlled physical normalization.

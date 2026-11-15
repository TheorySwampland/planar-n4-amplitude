# Physical Mellin–Barnes branch

Research date: 2026-11-15. The joint parameter integral has an exact triple kinematic Mellin transform. It fixes the eight local Horn branches and their constants, so the differential equations alone need not choose the physical branch. The derivation does not by itself identify the new moments with an amplitude basis. It awaits independent review.

## Transform

Use $\mathcal J_{s,t}$ from [the joint construction](../joint-mellin.md), and put

\[
\delta=(s+t,-t,-s),\qquad
D(s,t)=\prod_{i=1}^3\Gamma(1-\delta_i)
=\Gamma(1+s)\Gamma(1+t)\Gamma(1-s-t).
\]

For sufficiently small real $s,t$, choose real $a,b,c$ satisfying

\[
a>\max(0,-s-t),\quad b>\max(0,t),\quad c>\max(0,s),
\qquad a+b,a+c,b+c<1.
\]

Then the absolutely convergent transform is

\[
\boxed{
\begin{aligned}
&\int_{u,v,w>0}u^{a-1}v^{b-1}w^{c-1}
\mathcal J_{s,t}(u,v,w)\,du\,dv\,dw\\
&=\frac{
\Gamma(a)\Gamma(a+s+t)\Gamma(b)\Gamma(b-t)
\Gamma(c)\Gamma(c-s)
\Gamma(1-a-b)\Gamma(1-a-c)\Gamma(1-b-c)
}{D(s,t)}.
\end{aligned}}
\]

The same identity holds in the corresponding complex strips by analytic continuation and absolute domination.

## Direct beta derivation

Fix $\alpha_4=1$ and write $x=\alpha_1$, $y=\alpha_3$, $z=\alpha_5$, $A=\alpha_2$, $B=\alpha_6$. The affine polynomial is

\[
F=F_0+uB+vA+wAB,
\qquad F_0=xy+yz+zx+x+yB+zA.
\]

Integrating the three kinematic variables first gives

\[
\frac{\Gamma(a)\Gamma(b)\Gamma(c)\Gamma(3-a-b-c)}2
B^{-a-c}A^{-b-c}F_0^{a+b+c-3}.
\]

The factor two in the defining projective hexagon cancels the displayed denominator. The next two beta integrals have exponents $1-b-c$ and $1-a-c$. They give the additional factor

\[
\frac{\Gamma(1-b-c)\Gamma(1-a-c)\Gamma(1+c)}
{\Gamma(3-a-b-c)}
z^{b+c-1}y^{a+c-1}
[x(1+y+z)+yz]^{-1-c}.
\]

Include the original weight $x^s y^t z^{-s-t}$. Integration over $x$ produces

\[
\frac{\Gamma(1+s)\Gamma(c-s)}{\Gamma(1+c)}
(1+y+z)^{-1-s}(yz)^{s-c}.
\]

The remaining powers are $y^{a+s+t-1}z^{b-t-1}$. Their Dirichlet integral equals

\[
\frac{\Gamma(a+s+t)\Gamma(b-t)\Gamma(1-a-b)}{\Gamma(1+s)}.
\]

All intermediate gamma factors cancel as indicated, proving the transform with exactly the original $D(s,t)$ normalization. For real exponents in the stated strip all integrands are nonnegative, so Tonelli applies before evaluating them.

## Mellin–Barnes representation

Invert the transform and write $u_1=u,u_2=v,u_3=w$. With vertical contours satisfying $\Re z_i<\min(0,\Re\delta_i)$ and $\Re(1+z_i+z_j)>0$,

\[
\boxed{
\mathcal J_{s,t}
=\frac1{D(s,t)}\int
\prod_{i=1}^3\left[\frac{dz_i}{2\pi i}
u_i^{z_i}\Gamma(-z_i)\Gamma(\delta_i-z_i)\right]
\prod_{i<j}\Gamma(1+z_i+z_j).
}
\]

Stirling bounds give exponential decay on these contours. In particular, the absolute gamma factor has the damping $\exp[-\pi\sum_i|\Im z_i|-\frac\pi2\sum_{i<j}|\Im z_i+\Im z_j|]$, up to powers. The inverse representation therefore converges for positive cross ratios and a fixed smaller Mellin neighborhood. It is the branch defined by the positive projective integral.

## Eight origin branches

For generic nonzero $\delta_i$ near zero, let $\epsilon\in\{0,1\}^3$ and $\rho_i=\epsilon_i\delta_i$. The poles at $z_i=\rho_i+n_i$ give

\[
\mathcal J_{s,t}=\sum_{\epsilon\in\{0,1\}^3}
C_\epsilon(s,t)\prod_i u_i^{\rho_i}\,
\mathcal F_\epsilon(u,v,w),
\]

\[
\boxed{
C_\epsilon=
\frac{\prod_i\Gamma((1-2\epsilon_i)\delta_i)
\prod_{i<j}\Gamma(1+\rho_i+\rho_j)}{D(s,t)},
}
\]

\[
\mathcal F_\epsilon
=\sum_{n_1,n_2,n_3\ge0}
\frac{\prod_{i<j}(1+\rho_i+\rho_j)_{n_i+n_j}}
{\prod_i(1+\rho_i)_{n_i}(1+\rho_i-\delta_i)_{n_i}}
\prod_i u_i^{n_i}.
\]

Since $\rho_i$ is either zero or $\delta_i$, one denominator factor for each $i$ is $n_i!$. The recurrence of this series is exactly the [Horn system](differential.md). There is no undetermined bivariate or constant term in its physical coefficients $C_\epsilon$.

These series converge in a common origin neighborhood. At zero parameters the absolute coefficients are bounded by $4^{n_1+n_2+n_3}$, using three binomial-coefficient bounds. Small parameter shifts add only polynomial growth on compact parameter sets. Thus $|u_i|<1/4$ is a sufficient local convergence domain. The apparent poles at $\delta_i=0$ cancel in the sum; the original integral is analytic in $s,t$ there.

At each fixed total Mellin degree $m$, expansion through the removable parameter singularities gives a convergent normal-crossing power-log series with logarithmic degree at most $m+3$. The coefficient of every positive kinematic power is determined by the Horn recurrence. Differentiation a fixed finite number of times is justified on compact subsets of the punctured origin polydisk by the same geometric bounds. This supplies controlled branch data, rather than a value-only asymptotic.

## Compact leading-power formula

Set $P=\prod_i\Gamma(1+\delta_i)$, $A=P/D$, $B_i=\Gamma(1+\delta_i)\Gamma(1-\delta_i)$, and $e_i=u_i^{\delta_i}$. Because $\sum_i\delta_i=0$, the leading-power part simplifies to

\[
\boxed{
\mathcal J_{s,t}\big|_{\rm LP}
=\frac{A(1-\sum_i B_i e_i)
+P\sum_{i<j}e_ie_j-D e_1e_2e_3}
{\delta_1\delta_2\delta_3}.
}
\]

All removable limits are understood jointly. Expanding the ordinary log-gamma series gives exact finite zeta-valued log polynomials at every fixed Mellin order. [origin.py](origin.py) preserves the fifteen coefficients through total degree four in [origin.json](origin.json). It cancels the parameter poles algebraically before extracting coefficients.

At degree zero it reproduces the complete scalar-hexagon leading power,

\[
\mathcal J_{0,0}\big|_{\rm LP}
=-\log u\log v\log w-\zeta_2(\log u+\log v+\log w).
\]

For a useful new cubic boundary datum, set $u=v=w=x$ and $L=\log x$. Then

\[
\begin{aligned}
[s^2t]\mathcal J_{s,t}\big|_{\rm LP}
={}&-\frac18\zeta_2L^4+\frac32\zeta_3L^3
-\frac34(\zeta_2^2+\zeta_4)L^2+6\zeta_2\zeta_3L\\
&-\frac12\zeta_2^3-\frac32\zeta_2\zeta_4-3\zeta_3^2.
\end{aligned}
\]

The same holds for $[st^2]$. In particular this joint cubic direction is not a constant multiple of $\zeta_3\Phi_6$ plus the old cubic rays: the old cubic rays vanish on the diagonal, while $\zeta_3\Phi_6$ has logarithmic degree three there and the new coefficient has a nonzero degree-four term. General lower-weight products are not excluded by this observation alone.

The complete Mellin–Barnes data are available to fix any homogeneous freedom left by a pure-basis differential ansatz. Primitive identification modulo lower products can also use the [homogeneous branch classification](branch-class.md).

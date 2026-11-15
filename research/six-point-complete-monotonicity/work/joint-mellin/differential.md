# Differential equation for the joint Mellin family

Research date: 2026-11-15. The joint projective Mellin integral obeys the three exact homogeneous Horn equations below. Their derivation uses parameter scaling and toric identities before any purity assumption, so it controls the actual full function and its gamma normalization. These equations provide a finite necessary-condition test for representing the degree-four coefficients in the supplied pure weight-seven basis. They do not alone prove purity or identify a new primitive class.

## Parameter and coefficient convention

Use the family $\mathcal J(s,t;u,v,w)$ in [the candidate definition](../joint-mellin.md). Its projective exponents are

\[
(\nu_1,\nu_2,\nu_3,\nu_4,\nu_5,\nu_6)
=(1+s,1,1+t,1,1-s-t,1),
\qquad \sum_i\nu_i=6.
\]

To derive the equations, temporarily give all nine edges of the Feynman polynomial independent coefficients:

\[
\begin{aligned}
F_c={}&A\alpha_1\alpha_3+B\alpha_3\alpha_5+C\alpha_5\alpha_1
+D\alpha_1\alpha_4+E\alpha_3\alpha_6+F\alpha_5\alpha_2\\
&+U\alpha_4\alpha_6+V\alpha_2\alpha_4+W\alpha_2\alpha_6.
\end{aligned}
\tag{1}
\]

The letter $F$ without a subscript in (1) denotes an edge coefficient only; it is not the effective counterterm or the whole polynomial. The physical section is $A=B=C=D=E=F=1$, $(U,V,W)=(u,v,w)$. Let $\theta_A=A\partial_A$, and similarly for every coefficient. The kinematic Euler operators after restriction are $\theta_u=u\partial_u$, $\theta_v=v\partial_v$, and $\theta_w=w\partial_w$.

## Exact Euler identity

Scaling one projective integration parameter changes all incident edge coefficients. The exponent sum $\sum\nu_i=6$ equals the total homogeneous degree of $F_c^3$, so the change of projective section introduces no additional factor. The full integral therefore satisfies

\[
\sum_{e\ni i}\theta_e\mathcal J=-\nu_i\mathcal J.
\tag{2}
\]

For example, $\theta_A+\theta_C+\theta_D=-1-s$ on the integral, while $\theta_D+\theta_U+\theta_V=-1$. Solving all six Euler equations gives

\[
\boxed{
\begin{aligned}
\theta_A&=\theta_U-s-t,&
\theta_B&=\theta_W+s,&
\theta_C&=\theta_V+t,\\
\theta_D&=-1-\theta_U-\theta_V,&
\theta_E&=-1-\theta_U-\theta_W,&
\theta_F&=-1-\theta_V-\theta_W.
\end{aligned}}
\tag{3}
\]

These are operator identities acting on the family, not substitutions for independent coefficient variables. They remain valid inside polynomials in the commuting Euler operators. They can be derived directly in a general positive projective section, then restricted to $\alpha_4=1$; there is no unrecorded endpoint flux.

## Toric identity and Horn equation

The three parameter-monomial equalities

\[
(\alpha_1\alpha_3)(\alpha_4\alpha_6)
=(\alpha_1\alpha_4)(\alpha_3\alpha_6),
\]

\[
(\alpha_1\alpha_5)(\alpha_2\alpha_4)
=(\alpha_1\alpha_4)(\alpha_2\alpha_5),
\]

\[
(\alpha_3\alpha_5)(\alpha_2\alpha_6)
=(\alpha_3\alpha_6)(\alpha_2\alpha_5)
\]

give exact differential identities before integration:

\[
\partial_A\partial_U\mathcal J=\partial_D\partial_E\mathcal J,
\quad
\partial_C\partial_V\mathcal J=\partial_D\partial_F\mathcal J,
\quad
\partial_B\partial_W\mathcal J=\partial_E\partial_F\mathcal J.
\tag{4}
\]

Indeed every second coefficient derivative multiplies the original integrand by $12$ times the corresponding product of edge monomials and changes the denominator to $F_c^5$. Substitute (3) into (4), and then take the physical coefficient section. The result is

\[
\boxed{
\left[\theta_u(\theta_u-s-t)
-u(1+\theta_u+\theta_v)(1+\theta_u+\theta_w)\right]\mathcal J=0,
}
\tag{5a}
\]

\[
\boxed{
\left[\theta_v(\theta_v+t)
-v(1+\theta_u+\theta_v)(1+\theta_v+\theta_w)\right]\mathcal J=0,
}
\tag{5b}
\]

\[
\boxed{
\left[\theta_w(\theta_w+s)
-w(1+\theta_u+\theta_w)(1+\theta_v+\theta_w)\right]\mathcal J=0.
}
\tag{5c}
\]

The gamma prefactor in the definition of $\mathcal J$ is independent of the kinematic and temporary edge coefficients. Thus it passes through (2)–(5) unchanged. In particular, these equations apply directly to the centered normalized family; no rescaling by a kinematic power has been silently made.

All parameter derivatives are legitimate in a smaller joint Mellin neighborhood. With every edge coefficient in a compact positive box, the ratio of an edge monomial to $F_c$ is bounded by the reciprocal of that edge coefficient. Hence any fixed coefficient derivative is dominated by the original convergent Mellin integral at a nearby point. The scaling identity likewise compares absolutely convergent projective integrals. The derivation does not rely on a numerically fitted equation.

## Mellin-degree recursion

Write

\[
\mathcal J(s,t)=\sum_{p,q\ge0}s^pt^qJ_{pq},
\]

and let $\mathscr L_u,\mathscr L_v,\mathscr L_w$ denote the three operators in (5) at $s=t=0$. Coefficient extraction gives the exact degree-lowering system

\[
\boxed{
\mathscr L_uJ_{pq}=\theta_u(J_{p-1,q}+J_{p,q-1}),\qquad
\mathscr L_vJ_{pq}=-\theta_vJ_{p,q-1},\qquad
\mathscr L_wJ_{pq}=-\theta_wJ_{p-1,q}.
}
\tag{6}
\]

A negative Mellin index means zero. Every source for total Mellin degree four is therefore a first kinematic derivative of degree-three data, with fixed signs and no free coefficient. The old rays constrain linear combinations of each degree, but do not in themselves determine all joint coefficients.

For a proposed pure representation, set $T_{pq}=\sqrt\Delta\,J_{pq}$ on a fixed branch. The exact pure-basis test is obtained by substituting $J_{pq}=T_{pq}/\sqrt\Delta$ into all three equations (6), including derivatives of the algebraic prefactor. A representation with constant coefficients in a supplied weight-$(p+q+3)$ odd basis must satisfy these rational identities. Discarding the derivatives of $1/\sqrt\Delta$ would test a different function.

This creates a finite algebraic necessary-condition test at each Mellin degree. An inconsistent ansatz would exclude that supplied basis representation. A consistent ansatz would still need its full-function constants and physical integral branch fixed before a primitive coproduct is identified.

## Local branch information

The origin indicial equations from (5) are

\[
\rho_u(\rho_u-s-t)=0,\qquad
\rho_v(\rho_v+t)=0,\qquad
\rho_w(\rho_w+s)=0.
\]

The corresponding candidate local exponents lie in

\[
\{0,s+t\}\times\{0,-t\}\times\{0,-s\}.
\tag{7}
\]

For example, the branch analytic at the origin and normalized to one has the exact formal coefficients

\[
\boxed{
\sum_{i,j,k\ge0}
\frac{(1)_{i+j}(1)_{i+k}(1)_{j+k}}
{(1-s-t)_i(1+t)_j(1+s)_k\,i!j!k!}
u^iv^jw^k.
}
\tag{8}
\]

Substituting its coefficient ratios proves (8) directly. The actual Euclidean integral is not this branch alone: already $J_{00}=\Phi_6$ has logarithmic origin behavior. At $s=t=0$ the exponents in (7) coalesce, so logarithmic solutions are essential. Neither (8) nor the indicial roots determine the gamma-valued connection coefficients of the physical integral.

These equations are therefore a controlled differential starting point. No assertion that their arbitrary local solution has the amplitude first-entry condition, the ladder final-entry condition, or a particular uniform transcendental weight is made.

## Local necessary condition

[The local-structure derivation](local-structure.md) eliminates the principal symbols of (5). On the nonzero kinematic torus, their common nonzero characteristic directions lie on

\[
(1-u)(1-v)(1-w)\Delta=0.
\]

No Mellin-dependent characteristic divisor appears. The generic nonregular unit-coordinate exponents are $-s-t$, $t$, and $s$ at $u=1$, $v=1$, and $w=1$, respectively. The actual positive-parameter integral is analytic there and selects the regular branch. At a generic interior leading Landau point, the fixed five-dimensional projective saddle and denominator power three give exponent $-1/2$ in $\Delta$ independently of $s,t$; the Mellin weight only changes the analytic critical-point factor. Thus the usual $\sqrt\Delta$ normalization passes this local necessary test.

These observations supply no quick local obstruction to purity. They are weaker than a canonical logarithmic differential system and do not determine $C_a,C_b,C_c$ or the seven-step primitive functional. The exact equations (6), together with the physical boundary data from the integral, are the available input to that finite pure-basis test.

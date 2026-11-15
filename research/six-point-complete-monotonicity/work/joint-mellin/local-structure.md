# Joint Mellin Horn system and local structure

This note gives the exact kinematic system for the joint Mellin lift and analyzes its characteristic divisors and local exponents. It supplies a triangular PDE for its quartic coefficients. It does not establish purity, final-entry conditions, or a nonzero new primitive image.

## Exact Horn system

Let J=J_(s,t) be the normalized projective integral in the joint-Mellin assessment, and θu=u∂u, θv=v∂v, θw=w∂w. The system is

\[
\boxed{[\theta_u(\theta_u-s-t)-u(\theta_u+\theta_v+1)(\theta_u+\theta_w+1)]J=0,}
\]

\[
\boxed{[\theta_v(\theta_v+t)-v(\theta_u+\theta_v+1)(\theta_v+\theta_w+1)]J=0,}
\]

\[
\boxed{[\theta_w(\theta_w+s)-w(\theta_u+\theta_w+1)(\theta_v+\theta_w+1)]J=0.}
\]

For a direct parameter derivation, restore the nine coefficients zij multiplying αiαj on the nonzero edges 13,14,15,24,25,26,35,36,46. The propagator indices are

\[
(\nu_1,\ldots,\nu_6)=(1+s,1,1+t,1,1-s-t,1),\qquad\sum_i\nu_i=6.
\]

Parameter integration by parts gives the six Euler equations Σ_(j adjacent i) zij∂zij I=−νi I. The three binomial identities

\[
\partial_{13}\partial_{46}I=\partial_{14}\partial_{36}I,\quad
\partial_{24}\partial_{15}I=\partial_{25}\partial_{14}I,\quad
\partial_{35}\partial_{26}I=\partial_{36}\partial_{25}I
\]

hold directly because the inserted parameter monomials coincide. The invariant variables are

\[
u=\frac{z_{13}z_{46}}{z_{14}z_{36}},\quad
v=\frac{z_{24}z_{15}}{z_{25}z_{14}},\quad
w=\frac{z_{35}z_{26}}{z_{36}z_{25}}.
\]

In the gauge z46=u,z24=v,z26=w and all other coefficients one, the Euler operators on the fixed edges act as

\[
\theta_{13}=\theta_u-s-t,\quad
\theta_{15}=\theta_v+t,\quad
\theta_{35}=\theta_w+s,
\]

\[
\theta_{14}=-1-\theta_u-\theta_v,\quad
\theta_{25}=-1-\theta_v-\theta_w,\quad
\theta_{36}=-1-\theta_u-\theta_w.
\]

Substitution in the box identities gives the displayed Horn system. The gamma normalization is independent of kinematics and therefore does not change it.

For reference, the restored raw period has prefactor

\[
I(\{z_{ij}\})=
\frac{z_{13}^{-s-t}z_{15}^{t}z_{35}^{s}}{z_{14}z_{25}z_{36}}
J_{s,t}(u,v,w).
\]

This records exactly how the external conformal weights are deformed.

## Characteristic-divisor calculation

The principal symbols are independent of s,t:

\[
\sigma_u=\xi_u^2-u(\xi_u+\xi_v)(\xi_u+\xi_w),
\]

with the analogous two expressions for v,w. On the kinematic torus uvw≠0, their common nonzero characteristic directions occur precisely on the candidate divisor

\[
(1-u)(1-v)(1-w)\Delta=0,
\qquad \Delta=(1-u-v-w)^2-4uvw.
\]

Here is an explicit elimination, including the apparent unit-coordinate components. In the chart ξw=1, put a=ξu and b=ξv. The third symbol gives b=1/[w(a+1)]−1. After clearing denominators the first two become

\[
p=w(1-u)a^2+u(w-1),
\]

\[
q=w(w-v)a^2+2w(w-1)a+(w-1)(v+w-1).
\]

Their exact resultant in a is

\[
\operatorname{Res}_a(p,q)=w^2(w-1)^2\Delta.
\]

For w≠0, the excluded denominator a+1 cannot vanish in the original third symbol. The chart ξw=0 adds the directions (1,0,0) at u=1 and (0,1,0) at v=1. At w=1 the direction (0,0,1) is present directly. Away from these loci and Δ=0 there is no nonzero common principal direction.

Thus no new finite characteristic divisor is introduced by the joint Mellin parameters. In ordinary rather than Euler coordinates, u=0,v=0,w=0 must of course also be included, as must the relevant divisors at infinity. The calculation concerns the common characteristic set of the three displayed equations; it does not assert that every component is an actual singularity of the selected Euclidean solution. In particular, its unit-coordinate singularities are apparent for that solution.

## Coordinate-divisor exponents

At a generic point of u=0, the first Horn equation has indicial factor λ(λ−s−t). The possible normal exponents are

\[
u=0:\quad 0,\ s+t;\qquad
v=0:\quad 0,\ -t;\qquad
w=0:\quad 0,\ -s.
\]

Expanding these Mellin-dependent powers at (s,t)=(0,0) generates logarithms of physical cross ratios, as expected. At intersections of divisors one must use the full coupled Horn system; these are generic single-divisor exponents only.

For the unit-coordinate divisors, the other two equations constrain the coefficient of a nonregular branch. Let J∼(1−u)^λh(v,w) with λ≠0 at generic u=1. The v and w equations imply

\[
(\theta_v+\theta_w+1)h=0.
\]

The u equation then reduces to λ(λ+s+t)=0. Accordingly,

\[
u=1:\quad 0,\ -s-t;\qquad
v=1:\quad 0,\ t;\qquad
w=1:\quad 0,\ s.
\]

The original positive-parameter Euclidean integral is analytic at every positive u,v,w, including the unit-coordinate surfaces, in a common small Mellin neighborhood. Its continuation therefore selects the regular branch there; the nonregular Mellin-dependent branches cannot be added arbitrarily. This condition is genuine boundary information for reconstruction from the PDE.

## Generic discriminant exponent

The leading interior Landau exponent is independent of s,t. In the homogeneous six-parameter formulation, a generic Δ=0 leading Landau point is a null direction of the quadratic Feynman polynomial. On a projective chart, the nondegenerate transverse Hessian has five variables. The Mellin weight is analytic and nonzero at a generic critical point with all αi≠0. The local singular period consequently has the form

\[
\int\frac{\text{analytic weight}\ d^5q}{(\delta+Q_2(q))^3}
\sim\delta^{5/2-3}=\delta^{-1/2},
\]

where δ is a local defining coordinate for Δ=0. The sum of propagator indices remains six, so the Mellin deformation changes the analytic critical-point weight but not this exponent. Multiplication by √Δ therefore removes the same leading algebraic factor as in the undeformed hexagon.

This is the generic nondegenerate leading-Landau branch, not a claim that the physical Euclidean period diverges on Δ=0: on that sheet the scalar integral is regular. Degenerate boundary Landau points are governed by the coordinate-divisor analysis instead.

## Triangular system for Mellin coefficients

Let J_(a,b)=[s^a t^b]J_(s,t), and denote the three zero-parameter Horn operators by Lu0,Lv0,Lw0. Coefficient extraction gives

\[
\boxed{
L_{u0}J_{a,b}=\theta_u(J_{a-1,b}+J_{a,b-1}),
\quad
L_{v0}J_{a,b}=-\theta_vJ_{a,b-1},
\quad
L_{w0}J_{a,b}=-\theta_wJ_{a-1,b}.}
\]

A negative Mellin index means zero and J00=Φ6. This is a closed, exact triangular kinematic PDE: the homogeneous operator is unchanged at every Mellin degree, while each new source uses degree one lower.

For example, the quartic mixed coefficient obeys

\[
L_{u0}J_{2,2}=\theta_u(J_{1,2}+J_{2,1}),\quad
L_{v0}J_{2,2}=-\theta_vJ_{2,1},\quad
L_{w0}J_{2,2}=-\theta_wJ_{1,2}.
\]

Similarly,

\[
L_{u0}J_{3,1}=\theta_u(J_{2,1}+J_{3,0}),\quad
L_{v0}J_{3,1}=-\theta_vJ_{3,0},\quad
L_{w0}J_{3,1}=-\theta_wJ_{2,1}.
\]

These equations can be used to reconstruct the candidate quartic functions or test a proposed pure basis. They must be accompanied by the Euclidean regularity conditions and the full-function boundary data; a symbol-level solution or a single arbitrary constant is not a substitute for those data.

## Purity assessment

The system presents no immediate alphabet or fractional-exponent obstruction to the desired pure lift: its characteristic divisors are the usual rational/discriminant divisors, its coordinate exponents are linear in the Mellin parameters, and the generic leading discriminant exponent stays −1/2.

These necessary features do not establish a canonical dlog system or the final-entry constraints for √ΔJ_(a,b). The Horn equations are second order and describe scalar periods, including branches not selected by the physical integral. A rational first-order reduction and a graded basis transformation, or a direct coproduct derivation, is still needed to prove uniform weight and purity. In particular, the triangular quartic equations above should be treated as exact input to that calculation, not as a completed primitive-span test.

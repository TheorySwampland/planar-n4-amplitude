# Holonomic closure and low-weight homogeneous lift for the weighted source

This note strengthens the existing finite source equations by imposing the missing contiguity equations on the divided-digamma sources themselves. With the source-difference identity retained, it classifies the complete homogeneous weighted block in the nonnegative power-log class and gives explicit weight-at-most-four lifts. It does not identify the weighted physical coefficient with a particular supplied basis vector.

Research date: 2026-11-15. The actual weighted branch belongs to this class by [the Mellin pole analysis](branch-origin.md). The unweighted eight-solution theorem used below is [the joint branch classification](../joint-mellin/branch-class.md). It is applied only after the additional source equations reduce the common source to that unweighted system, never directly to the weaker pair $D_3+L_w$.

## Notation

Let J=J_(s,t) be the known unweighted joint family. Write U=u∂u, V=v∂v, W=w∂w,

\[
C=1+U+V,\quad D_u=1+U+W,\quad D_v=1+V+W,
\]

\[
E=1+s+t+V,\qquad F=1-t+U,
\quad X=uD_u,\quad Y=vD_v.
\]

Use Lu,Lv,Lw for the unweighted Horn operators. To avoid the earlier auxiliary-name collision, denote the ORIGINAL weighted sources by

\[
S_A=J_{E_AW},\qquad S_B=J_{E_BW}.
\]

Their kinematic Mellin transforms are j C_D D(B_D,T) and j C_D D(A_D,T), where

\[
A_D=a+s+t,\ B_D=b-t,\ C_D=1-a-b,\ T=1+s,
\quad D(x,T)=\frac{\psi(T)-\psi(x)}{T-x}.
\]

Here j is the exact unweighted gamma-product transform. The operators C,E,F have Mellin symbols CD,T−BD,T−AD, respectively.

## Additional divided-digamma contiguity

Define ZA,ZB by their physical inverse Mellin transforms

\[
\widehat Z_A=jD(B_D,T),\qquad \widehat Z_B=jD(A_D,T).
\]

The exact additional equations are

\[
\boxed{L_uZ_A=0,\qquad L_wZ_A=0,\qquad L_v(EZ_A)=-VJ,}
\]

\[
\boxed{L_vZ_B=0,\qquad L_wZ_B=0,\qquad L_u(FZ_B)=-UJ.}
\]

The first two equations in each row are new constraints on the Euler primitives ZA,ZB, not just on EZ_A or FZ_B.

For the derivation, a shift in the Mellin variable a or c leaves D(BD,T) unchanged, so the unweighted gamma shift proves LuZA=LwZA=0. The b shift uses

\[
(T-x-1)D(x+1,T)=(T-x)D(x,T)-\frac1x.
\]

Together with the gamma-product shift this gives

\[
[(E-1)L_v+V(V+t)]Z_A=-VJ.
\]

The operator on the left is exactly LvE, because (E−1)v=vE. Interchanging the a and b roles gives the second row. These are ordinary differential identities on the physical Mellin strip and then by analytic continuation.

## Closed equations for the original sources

The original sources are SA=CZA and SB=CZB. Define the shifted Horn operators

\[
L_u^+=U(U-s-t)-u(C+1)D_u=L_u-X,
\]

\[
L_v^+=V(V+t)-v(C+1)D_v=L_v-Y.
\]

The exact intertwining identities are

\[
L_u^+C=CL_u,\qquad L_v^+C=CL_v,\qquad L_wC=CL_w.
\]

Therefore the original sources satisfy the finite coupled system

\[
\boxed{L_u^+S_A=0,\quad L_wS_A=0,\quad L_v^+(ES_A)=-CVJ,}
\]

\[
\boxed{L_v^+S_B=0,\quad L_wS_B=0,\quad L_u^+(FS_B)=-CUJ.}
\]

Operator order in the third equation matters: E or F acts first. This form introduces no unknown second weight derivative.

One must also retain the exact source-difference relation

\[
\boxed{ES_A-FS_B=C\nabla_tJ,
\qquad \nabla_t=\partial_t+\psi(1+t)-\psi(1-s-t).}
\]

The weighted function H obeys

\[
L_uH=(X-U)S_A+XS_B,\qquad
L_vH=YS_A+(Y-V)S_B,\qquad L_wH=0.
\]

Together these equations are a closed differential system driven only by known unweighted data.

## Why the added equations are holonomic information

The old relation EZ_A=GA, without differential equations on ZA, permits an arbitrary v^(−1−s−t) function of u,w in its homogeneous Euler kernel. The added LuZA=LwZA=0 restrict that freedom to a finite two-variable system. On a generic kinematic open set the principal equations are σu=σw=ξvσv=0, where σi are the three unweighted Horn symbols. If ξv≠0 they reduce to all three Horn symbols; if ξv=0, a nonzero common direction requires u=1, w=1, or u+w=1. Thus outside the usual Horn divisors and these additional apparent loci, the characteristic fiber is zero-dimensional. The B-source has the exchanged statement. This gives a generically holonomic closure, not merely two equations with functional freedom.

For the physical comparison the stronger normal-crossing power-log classification below is more useful than a generic-rank count.

## Power-log inverse uniqueness

Work coefficientwise at s=t=0 in the class

\[
f=\sum_{i,j,k\ge0}u^iv^jw^k p_{ijk}(\log u,\log v,\log w),
\]

with a convergent expansion and bounded logarithmic degree. Euler operators 1+V, 1+U, and C=1+U+V are invertible on this class. For example,

\[
(1+V)^{-1}f(u,v,w)=\int_0^1 f(u,\rho v,w)d\rho,
\]

\[
C^{-1}f(u,v,w)=\int_0^1 f(\rho u,\rho v,w)d\rho.
\]

These integrals converge termwise and preserve nonnegative integer powers and finite logarithmic degree. Uniqueness also follows algebraically because n+1 plus a nilpotent logarithmic derivative is invertible on every polynomial block. Negative-power solutions such as v⁻¹g(u,w) are excluded by the stated class, not silently set to zero.

If J and ∇tJ are fixed, take the difference of two solutions of the complete weighted system. Set the differences of those driving terms to zero. The source-difference identity and invertibility of C imply

\[
(1+V)Z_A=(1+U)Z_B=:g.
\]

The new source equations show that g solves all three zero-parameter unweighted Horn equations. Hence, using the exact eight-solution origin classification,

\[
g=\sum_{S\subseteq\{u,v,w\}}c_S h_S,
\qquad h_S=\mathfrak d_S\Phi_6,
\quad \mathfrak d_i=(\mathsf M_i-1)/(2\pi i).
\]

The hS are independent: their leading polynomials are the multiaffine monomials obtained from −log u log v log w−ζ2(log u+log v+log w). A zero leading polynomial forces every higher power coefficient to vanish by the invertible positive-power Horn recurrence.

Thus the COMMON source freedom has eight constants, not two unrelated eight-dimensional spaces. Each source is recovered uniquely as

\[
S_A=C(1+V)^{-1}g,\qquad S_B=C(1+U)^{-1}g.
\]

## Explicit logarithmic lift of the common source

In the original positive parameter integral define

\[
f_{\log}(A,B)=\log(1+A)+\log(1+B),
\qquad
H_{\log}=2\int d\mu_\alpha\frac{f_{\log}(A,B)}{F^3},
\]

where A=α4/α3 and B=α4/α5. Its weight derivatives are

\[
E_Af_{\log}=\frac A{1+A},\qquad
E_Bf_{\log}=\frac B{1+B},\qquad
E_AE_Bf_{\log}=0.
\]

Under the last Dirichlet integral these factors are r/(p+r) and r/(q+r). Their expectations at zero Mellin parameters are CD/(1−b) and CD/(1−a). Consequently Hlog has sources

\[
S_A^{\log}=C(1+V)^{-1}\Phi_6,\qquad
S_B^{\log}=C(1+U)^{-1}\Phi_6,
\]

and its common source g is exactly Φ6. The weighted toric identities hold for every parameter weight, so Hlog together with these sources satisfies the complete HOMOGENEOUS weighted block above: its driving J and ∇tJ in the source closure are zero, while Φ6 is the independently chosen common homogeneous source.

The construction extends to the analytic parameter family

\[
H_{\log}(s,t)=\frac2{D(s,t)}\int d\mu_\alpha
\frac{\alpha_1^s\alpha_3^t\alpha_5^{-s-t}f_{\log}}{F^3}.
\]

Its common source is J(s,t), and its divided sources are E⁻¹J,F⁻¹J. This supplies analytic parameter-dependent homogeneous lifts for propagating lower-degree differences.

For an independent exact branch record, at zero Mellin parameters

\[
\widehat H_{\log}=j(a,b,c;0,0)
[\pi\cot(\pi a)+\pi\cot(\pi b)].
\]

This follows from the Dirichlet expectation of log(1−p)+log(1−q)−log p−log q and the digamma reflection identity. Its leading logarithmic term is

\[
H_{\log}|_{\rm top}=
\frac12(t_u^2t_v+t_ut_v^2)t_w,
\qquad t_i=-\log u_i.
\]

The Mellin poles lie on the same integer power families, with increased logarithmic orders; the lift belongs to the required power-log class.

## Complete homogeneous block basis

Apply each of the eight commuting local monodromies to Hlog and its two sources. Their common sources are precisely hS. Subtracting the corresponding linear combination from any homogeneous weighted block kills g and therefore kills both sources by the Euler inverse uniqueness just proved. The remaining H solves all three unweighted Horn equations and is a constant combination of the hS.

Thus the complete homogeneous block has the explicit sixteen-dimensional basis

\[
\boxed{
\{(\mathfrak d_SH_{\log},\mathfrak d_SS_A^{\log},\mathfrak d_SS_B^{\log})\}_{S}
\ \cup\ \{(h_S,0,0)\}_{S}.}
\]

Independence follows first by projecting onto the common source g, and then from independence of the source-free hS. This classification concerns full triples, not H alone. The leading polynomial of H alone need not fix its two source components.

In particular, source leading polynomials have degree at most three, and H leading polynomials have degree at most four. There is no allowed log²u log²v term in H at leading power: its second u derivative would have a quadratic v logarithm, whereas the source derivative is at most linear in that logarithm. The explicit lifts are stronger information than this degree bound.

## Weight of the logarithmic lift

The nonconstant kinematic weight bound is an actual integration statement, not an inference from leading logarithms. After the same three elementary integrations used for the unweighted joint family, the insertion becomes

\[
\log(1+x)+\log(1+y)-\log x-\log y.
\]

The remaining rational denominator is exactly (x+1+y)(p1x+p0) from the established joint reduction. The x integration has simple poles and adds one weight; the new insertion adds only the x-letter −1 in addition to the old letters. The y-polynomials created by its pairwise differences include p0−p1, which is linear in y. The sole quadratic denominator remains R=p0−(1+y)p1, with the same conic discriminant D(η). Partial fractions therefore still produce only the prefactor D(η)⁻¹/². The final conic rationalization converts √Δ dη/√D into a dlog, exactly as in the joint purity proof.

It follows that √ΔHlog is a pure algebraic multiple polylogarithm of weight four. More generally the degree-m coefficient of √ΔHlog(s,t) has weight m+4. No assertion of nine-letter hexagon-alphabet closure is needed for this low-weight bound. Since √Δ is single-valued near the origin,

\[
\sqrt\Delta\,\mathfrak d_SH_{\log}
\text{ has nonconstant weight at most }4-|S|,
\]

and √ΔhS has nonconstant weight at most 3−|S|, up to period factors from finite monodromy.

This supplies explicit low-weight homogeneous functions for primitive comparisons. To conclude that a weighted physical coefficient and a pure PDE candidate have the same higher primitive class, one must still retain the graded physical leading constants and propagate any lower-degree differences using the analytic lift families above. The degree bound alone would not have justified that conclusion; the sixteen explicit lifts do.

## Primitive comparison with a verified full block

Suppose a candidate triple $(\widetilde H,\widetilde S_A,\widetilde S_B)$ satisfies the complete equations above through total Mellin degree $N$, with the driving functions $J$ and $\nabla_tJ$ fixed to their actual integral branches. Suppose also that its graded functions have the expected weights: after multiplication by $\sqrt\Delta$, the degree-$m$ weighted coefficient has weight $m+5$. The actual family has this purity grading by [the weighted integration proof](purity.md), and its normal-crossing physical branch is fixed by the exact Mellin transform.

At the first degree where the two full blocks differ, their difference is a constant linear combination of the sixteen displayed homogeneous triples. To propagate that correction rather than discard it, multiply the corresponding analytic monodromy families $H_{\log}(s,t)$ and $J(s,t)$ by a homogeneous polynomial in $s,t$ of that first differing degree. Each such family solves the homogeneous full block: the logarithmic lift has common source $J(s,t)$ but zero *driving* source, and the unweighted lift has both weighted sources zero. Subtracting this correction cancels the whole degree while preserving the equations at subsequent degrees. Repeat finitely through degree $N$.

If a correction begins at degree $m$, its degree-$N$ kinematically varying factor has weight at most $4+N-m$ for the logarithmic lift, or $3+N-m$ for the unweighted lift. Its constant has the complementary positive weight $m+1$ or $m+2$, respectively. Thus every propagated correction is a proper lower-weight product, even if a zero-degree source ambiguity invisible in $H(0,0)$ is retained. Matching the physical leading polynomials determines those constants when a full normalized identity is needed; it is not necessary for the primitive conclusion.

Consequently every primitive commutator of length $N+5$ annihilates the difference in the degree-$N$ weighted coefficient. In particular, a full-block candidate at the first and second Mellin degrees has the same primitive weight-six and weight-seven images as the actual physical integral. The nonconstant weights of the explicit ambiguity functions are too small to survive those commutators.

This is conditional on verification of the **complete source block**, including the extra source contiguity equations and the source-difference relation. Passing only the eliminated equation and $L_w$ does not meet the hypothesis. If a driving unweighted moment is itself used only modulo an unknown lower-weight correction, that correction must first be propagated through the driven block; it cannot be silently declared zero. The exact unweighted Mellin branch is available to avoid that ambiguity.

All derivations here are new and pending independent review. No numerical fitting or basis completeness assumption enters the closure or branch classification.

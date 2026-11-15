# Three-loop cancellation

Research date: 2026-11-15. The full amplitude conjecture remains unresolved. This continuation uses the proved CM scalar kernels from [ladder-kernel.md](ladder-kernel.md) and [physical-ladder.md](physical-ladder.md), and the established exact reduction in [three-loop-mixed.md](three-loop-mixed.md). The new results are pending independent review.

The known enveloping contribution is itself CM on the simplex, but it cannot absorb the negative even contribution. A proposed constant comparison between the physical and enveloping kernels also fails, already at the level of their values in an anisotropic origin limit. These obstructions identify compensation that a successful amplitude representation must retain.

## Positive component

Write

\[
H_{P_i}=-P_i/\sqrt\Delta,\qquad
H_{O_i}=-\mathcal O_i^{(2)}/\sqrt\Delta,
\qquad S=\{u,v,w>0:u+v+w<1\}.
\]

The exact triple derivative is

\[
\partial_{uvw}\mathcal E^{(3)}=B_u+T_O+T_P,
\]

\[
T_P=\frac3{64}L_t\sum_iH_{P_i},\qquad
T_O=\frac18\left[(L_t-\tfrac12L_w)H_{O_1}
+(L_t-\tfrac12L_u)H_{O_2}+(L_t-\tfrac12L_v)H_{O_3}\right],
\]

with the operators and \(B_u\) defined in the preceding mixed-derivative note. In particular,

\[
L_tH=\left[1+\frac{1-v-w}{u}\right]H_{vw}
+\frac1u(-H_v-H_w).
\]

**Derived component theorem.** \(T_P\) is CM on all of \(S\), including every further mixed derivative. Indeed \(H_{P_i}\) is CM on the positive octant; so are its signed derivatives. The factors \(u^{-1}\) and \(1+(1-v-w)/u\) are CM on \(S\). For the latter, \(1-v-w\) is nonnegative, has nonpositive first derivatives, and has zero higher derivatives. The result follows from closure under sums and products. This is derivative-stable positivity, not merely a pointwise sign.

The physical odd contribution has a related local result. Write each \(L_t-L_j/2\) as coefficients multiplying \(H_{vw},-H_v,-H_w\). All those coefficients are CM on \(S\cap\{u<1/2\}\). For example, for \(L_t-L_w/2\) they are

\[
C=\frac12+\frac{1-v-w}{u}+\frac{w-v}{2(1-u)},\qquad
A_-=\frac1u-\frac1{2(1-u)},\qquad
A_+=\frac1u+\frac1{2(1-u)}.
\]

Both \(A_\pm\) are CM for \(0<u<1/2\), as follows directly from their differentiated geometric series. For \(n\ge1\),

\[
\frac{(-1)^n}{n!}\partial_u^nC
=\frac{1-v-w}{u^{n+1}}
+\frac{(-1)^n(w-v)}{2(1-u)^{n+1}}>0,
\]

using \(1-v-w>u\), \(|w-v|<1-u\), and \(u<1/2\). The mixed derivatives involving \(v\) or \(w\) reduce to signed derivatives of \(A_\pm\), and second derivatives in \(v,w\) vanish. The other operator coefficients follow by exchange or are manifestly CM. Hence \(T_O\), in this chosen first-coordinate organization, is CM on that patch. Every point of \(S\) permits choosing its smallest coordinate as the first coordinate. This does not remove the remaining \(B_u\) term.

## Exact origin polynomial

Put \(t_u=-\log u\), with cyclic notation. Let \(G_{W,n}^{\mathrm{top}}\) be the homogeneous degree-\(W\) logarithmic part at total power zero. Since \(y_i=u_i\) times a holomorphic unit at the origin, the exact coproduct system gives

\[
G_{W,n}^{\mathrm{top}}
=-\frac1W\sum_{i=u,v,w}t_i
\left[(C_i+C_{y_i})G_{W,n}\right]^{\mathrm{top}},
\qquad G_{0,1}^{\mathrm{top}}=1.
\]

This is Euler's identity applied to the homogeneous logarithmic polynomial. It determines its coefficients exactly, without any numerical boundary transport. [leading.wl](three-loop-cancellation/leading.wl) implements this finite recursion in the existing author basis.

For the scalar hexagon and the first orientation of the two scalar weight-five kernels it gives

\[
\Phi_6^{\mathrm{top}}=t_ut_vt_w,
\]

\[
\boxed{
H_{P_1}^{\mathrm{top}}
=t_ut_vt_w\left[\frac23(t_u^2+t_v^2)-t_ut_v\right],
\qquad
H_{O_1}^{\mathrm{top}}=\frac14t_u^2t_v^2t_w.
}
\]

The other two orientations follow by cyclic permutation. Division by \(\sqrt\Delta=1+O(u,v,w)\) does not alter these total-power-zero polynomials.

The convergent logarithmic power-series argument in [the origin analysis](three-loop-mixed.md#differentiated-remainder) applies to these finite-weight functions as well. Along \((u,v,w)=(x^a,x^b,x^c)\) for fixed positive \(a,b,c\), lower logarithmic degrees are \(O(t^4)\) at weight five, while positive-power terms are exponentially smaller in \(t=-\log x\), up to bounded logarithmic powers. Thus the leading signs below are rigorous asymptotic statements, not extrapolations from a finite scan.

## Insufficient enveloping contribution

On the positive diagonal \(u=v=w=x\), the exact origin polynomials give

\[
B_u(x,x,x)\sim-\frac{t^3}{8x^3},\qquad
T_P(x,x,x)\sim\frac{t^3}{16x^3}.
\]

For \(T_P\), the leading term is

\[
\frac3{64uvw}\partial_{t_v}\partial_{t_w}
\sum_iH_{P_i}^{\mathrm{top}},
\]

whose diagonal coefficient is \(t^3/16\). Therefore

\[
\boxed{B_u(x,x,x)+T_P(x,x,x)\sim-\frac{t^3}{16x^3}<0.}
\]

The error consists of lower logarithmic degrees at order \(x^{-3}\) and power corrections of order \(x^{-2}(1+t)^6\), so it cannot change the sign for sufficiently small \(x\). The entire known positive enveloping sector is quantitatively insufficient to absorb the negative even contribution.

The physical sector supplies the missing compensation:

| Contribution | Leading diagonal coefficient multiplying \(t^3/x^3\) |
| --- | ---: |
| \(B_u\) | \(-1/8\) |
| \(T_P\) | \(1/16\) |
| \(T_O\) | \(3/16\) |
| \(\partial_{uvw}\mathcal E^{(3)}\) | \(1/8\) |

This table is consistent with the actual amplitude's required positive sign near the origin.

## Failure of constant kernel comparison

The proposed strengthening \(H_{O_1}\ge H_{P_1}/4\) is false on \(P\), despite positive sampled jets at symmetric points. From the exact leading polynomials,

\[
\left(H_{O_1}-\frac14H_{P_1}\right)^{\mathrm{top}}
=-\frac16t_ut_vt_w(t_u^2-3t_ut_v+t_v^2).
\]

On the path \((u,v,w)=(x^4,x,x)\), which lies in \(P\) for all sufficiently small \(x>0\),

\[
\boxed{H_{O_1}(x^4,x,x)-\frac14H_{P_1}(x^4,x,x)
\sim-\frac{10}{3}t^5<0.}
\]

More generally, along \((x^a,x^b,x^c)\),

\[
\frac{H_{O_1}}{H_{P_1}}
\longrightarrow
\frac{3ab}{4(2a^2-3ab+2b^2)}.
\]

The ratio tends to zero as \(a/b\to\infty\). Thus there is no constant \(\eta>0\) such that \(H_{O_1}\ge\eta H_{P_1}\) throughout \(P\). The cyclic-sum comparison also fails for every fixed positive constant: its leading polynomials are

\[
\sum_iH_{O_i}^{\mathrm{top}}
=\frac14t_ut_vt_w\sum_{i<j}t_it_j,
\]

\[
\sum_iH_{P_i}^{\mathrm{top}}
=t_ut_vt_w\left[\frac43\sum_i t_i^2-\sum_{i<j}t_it_j\right],
\]

and their ratio tends to zero when one logarithm is much larger than the other two. These failures concern comparisons between two positive CM kernels, not the CM property of either kernel or of the amplitude.

## Reduced quarter-bound target

Even provisionally replacing every \(H_{O_i}\) by \(H_{P_i}/4\) in the exact differential organization would leave the known-kernel expression

\[
R_u=B_u+\frac1{64}\left[
(5L_t-L_w)H_{P_1}+(5L_t-L_u)H_{P_2}+(5L_t-L_v)H_{P_3}
\right].
\]

Its leading diagonal term is also negative:

\[
\boxed{R_u(x,x,x)\sim-\frac{t^3}{48x^3}.}
\]

The complete leading polynomial multiplying \((uvw)^{-1}\) is

\[
\frac{t_u}{96}
\left(4t_u^2-12t_ut_v+9t_v^2-12t_ut_w+9t_w^2\right).
\]

It is essential to differentiate in independent variables before setting them equal. In particular \(\partial_{t_v}\partial_{t_w}H_{P_2}^{\mathrm{top}}\) vanishes on the diagonal, although the diagonal value of \(H_{P_2}^{\mathrm{top}}\) is \(t^5/3\). A radial derivative of that value would give the wrong comparison.

## First Mellin moment

The negative even contribution can be expressed more concretely using the centered Mellin family \(J_s\) of [ladder-kernel.md](ladder-kernel.md). Write \(J_1=[s]J_s\), rather than a loop coefficient. The exact first-moment identifications are

\[
\boxed{
\frac{G_{4,26}}{\sqrt\Delta}=-2J_1(u,v,w),\qquad
\frac{G_{4,27}}{\sqrt\Delta}=2J_1(w,u,v),
}
\]

and the three cyclic first moments sum to zero. These are signed logarithmic moments; no uniform positivity is asserted for them.

To derive the first identity, the exact coproduct table gives

\[
C_{y_w}G_{4,26}=2(G_{3,1}-G_{3,4}-G_{3,5}+G_{3,8}-G_{3,10}).
\]

Using the explicit weight-three functions, this equals

\[
2\left[A_3(v)-A_3(u)-\frac{d^3}{6}
-d\bigl(2\zeta_2-\operatorname{Li}_2(1-w)\bigr)\right],
\quad d=\log(u/v),\quad A_3(x)=-\operatorname{Li}_3(1-1/x).
\]

This is precisely \(2[s]\mathscr D_1J_s\) in the already derived Mellin source equation. Therefore \(-G_{4,26}/\sqrt\Delta\) and \(2J_1\) satisfy the same first-order equation. The same bounded Euclidean regularity and characteristic uniqueness argument used for the second moment identifies them. Cyclic permutation gives the second identity and the linear relation between the three moments.

For example, the non-elementary part of \(B_u\) becomes

\[
2aJ_1(u,v,w)-2bJ_1(w,u,v)-c\,J_0(u,v,w),
\qquad J_0=\Phi_6,
\]

\[
a=\frac{\epsilon+2u(1-u+v)}{32u(1-u)\Delta},\quad
b=\frac{\epsilon+2u(1-u+w)}{32u(1-u)\Delta},
\]

\[
c=\frac{2\epsilon+u(v+w)+2vw}
{32uvw(1-u)(1-v)(1-w)}.
\]

The rest of \(B_u\) consists of the twelve explicit weight-three \(K\) functions, with rational coefficients in [the saved mixed derivative](three-loop-mixed/mixed.json). This converts its odd weight-four terms into linear logarithmic moments under the same positive density that gives the quadratic logarithmic moments \(H_P\). It is a concrete starting point for combining the moment integrand with the physical rung integral. The negative asymptotic comparisons above show why the physical measure cannot be replaced by a fixed constant multiple of the second moment.

## Even ladder reconstruction

A finite exact change of basis also removes all odd weight-five functions and all odd weight-four functions from the remaining triple-derivative term. Define the cyclic combination

\[
\mathcal L=\frac1{16}\sum_{\rm cyc}\Omega_2^{(2)}
-\frac18\sum_{\rm cyc}\widetilde\Omega_{\rm e}^{(3)}
-\frac3{32}\sum_{\rm cyc}\widetilde\Omega_{{\rm e},2}^{(2)}.
\]

The subscripts refer to the enveloping basis of arXiv:1806.01361v2; \(\widetilde\Omega_{\rm e}^{(3)}\) is the physical three-loop even mixed-numerator ladder. The exact identity is

\[
\boxed{
\partial_{uvw}\mathcal E^{(3)}
=\partial_{uvw}\mathcal L
-\frac1{16uvw}\left[
\sum_{\rm cyc}\frac{K_u}{1-u}+\epsilon\Phi_6
\right],
}
\]

\[
K_u=G_{3,1}-G_{3,3}+4G_{3,4}
=\frac{t_u^3}{6}+\frac{t_u}{2}\log^2(v/w)+2\zeta_2t_u
+H_{101}(1-u)+H_{111}(1-u)+4A_3(u).
\]

The cyclic copies use \(G_{3,5},G_{3,7},G_{3,8}\) and \(G_{3,9},G_{3,11},G_{3,12}\). Every term in the square bracket is positive on \(S\). Its sign in the amplitude identity is negative. There are no discriminant denominators and no new functions in this counterterm: only the scalar hexagon, elementary logarithms, and univariate HPLs remain. The later [counterterm proof](amplitude-counterterm.md) establishes CM of the complete subtracted function, and [the common-kernel calculation](amplitude-kernel.md) integrates its rational rung terms exactly. Complete monotonicity of the full difference is still not established.

For transparency, the physical maps used in the calculation include

\[
\Omega^{(3)}\equiv\frac{G_{6,82}+G_{6,85}+2G_{6,88}}{16},
\qquad
\Omega_2^{(2)}\equiv-\frac{G_{6,82}+G_{6,85}}4,
\]

where each equivalence is modulo functions independent of \(w\), hence exact for all full-support derivatives, and

\[
\widetilde\Omega_{\rm e}^{(3)}
=\frac{-G_{6,77}-G_{6,81}+G_{6,88}+G_{6,91}}{16}.
\]

The longer exact enveloping vector is [tilde-indexed.m](three-loop-cancellation/tilde-indexed.m). The ladder coproduct constraints determine the first two representatives up to functions independent of \(w\). For the physical mixed-numerator ladder, they leave four freedoms; the boundary condition \(\widetilde\Omega_{\rm e}^{(3)}(1,1,w)=0\) fixes the remaining coefficients using Taylor orders \(0,2,4\). For the indexed ladder the corresponding boundary condition is \(\widetilde\Omega_{{\rm e},2}^{(2)}(1,1,w)=6\Omega^{(3)}(1,1,w)\). Its correction to the particular solution is \(4(G_{6,69}+G_{6,71}-G_{6,73})-40G_{6,2}\), whose full-support derivatives vanish. These facts fix the derivative identity without any unresolved boundary constant.

[primitive.wl](three-loop-cancellation/primitive.wl) constructs the cyclic action from the exact coproduct matrices and boundary values through weight six, assembles the combination, and differentiates the residual. The residual's three first-\(y\) coproducts vanish, but it is not a function with zero full-support derivative: the explicit scalar-hexagon term above survives. This illustrates why vanishing final-\(y\) coproducts alone are insufficient to discard a remainder.

## Finite coefficient obstruction

A separate finite calculation rules out one natural uniform-coefficient ansatz. Consider the cyclic sums of the six even families

\[
\Omega^{(3)},\quad\widetilde\Omega_{\rm e}^{(3)},\quad
\Omega_2^{(2)},\quad\widetilde\Omega_{{\rm e},2}^{(2)},\quad
\widetilde\Omega_{{\rm e},0}^{(3)},\quad\widetilde\Omega_{{\rm e},4}^{(1)}.
\]

In the basis \((O_1,O_2,O_3,P_1,P_2,P_3)\), define a linear functional on their \(y_u\) coproducts by

\[
\Lambda=\operatorname{coeff}_{P_1}
-\frac32\operatorname{coeff}_{P_2}
+\frac18\operatorname{coeff}_{O_2}.
\]

The source's ladder coproduct recursions give the six nonnegative values

\[
\Lambda=(0,1/8,1/2,0,0,1),
\]

whereas \(\Lambda(-F_u)=-1/64\). Hence \(-\mathcal E^{(3)}\) cannot be a nonnegative constant combination of these six cyclic families plus a residual whose three final-\(y\) coproducts vanish. This is only an obstruction to the specified coefficient cone. It does not exclude a representation involving different kernels, kinematic coefficients, signed cancellation, or more general residual terms.

## Reproduction

Run

```sh
WolframKernel -script research/six-point-complete-monotonicity/work/three-loop-cancellation/leading.wl
```

[leading.json](three-loop-cancellation/leading.json) records the exact origin polynomials and finite separating-functional calculation. The calculation uses the unchanged author coproduct file already preserved in `work/three-loop/`; it does not perform numerical function evaluation. The normal-crossing expansion supplies the asymptotic error control, as explained above.

The finite even-ladder reconstruction is reproduced separately by

```sh
WolframKernel -script research/six-point-complete-monotonicity/work/three-loop-cancellation/primitive.wl
```

It writes the exact cyclic matrices, [primitive-ladder.m](three-loop-cancellation/primitive-ladder.m), [primitive-residual.m](three-loop-cancellation/primitive-residual.m), and [primitive-mixed.m](three-loop-cancellation/primitive-mixed.m). The latter is the compact lower-weight counterterm displayed above. No new generic basis was constructed; the calculation only changes coordinates in the existing finite author basis.

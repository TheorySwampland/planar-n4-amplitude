# Weighted-moment identification constraint

Research date: 2026-11-15. This note gives an exact finite relation between the physical-rung source functions and the already identified joint cubic family. It also records the first bounded pure-basis tests of the resulting closed differential equations. The physical zero moment satisfies the equations exactly. Both first moments fail the bare supplied odd weight-six ansatz and its minimal period extension. This is a restricted ansatz failure, not a purity theorem or an exclusion of the positive weighted family; general kinematic products have not been included. The derivation awaits independent review.

## Physical family and seed

Use the gamma-normalized family \(H(s,t)=\mathcal J_W(s,t)\) from [physical-log-moment.md](../physical-log-moment.md), with

\[
W(A,B)=\int_0^A\!\int_0^B\frac{da\,db}{a+b+ab},
\qquad A=\alpha_4/\alpha_3,\quad B=\alpha_4/\alpha_5.
\]

Write \(h_{pq}=[s^pt^q]H\), \(j_{pq}=[s^pt^q]\mathcal J\) for the unweighted joint family, and \(r=\sqrt\Delta\). The physical seed is

\[
\boxed{h_{00}=-\frac{\mathcal O^{(2)}}r
=\frac{-G_{5,49}+G_{5,53}+G_{5,54}}{4r}.}
\]

Here \(\mathcal O^{(2)}=\mathcal O^{(2)}_0-\mathcal O^{(1)}_2/4\). No equality between a nonzero fixed-rung logarithmic moment and an indexed \(\Omega\)-space function is imposed. Indeed, [the exact line-density argument](ray.md) excludes every bare same-orientation indexed representation of the quadratic ray, despite the necessary highest-log match in [aligned.md](aligned.md).

## Finite source relation

Let \(\mathcal A=\mathcal J_{E_AW}\), \(\mathcal B=\mathcal J_{E_BW}\), with the exact source weights defined in the family note. Put \(U=\theta_u\), \(V=\theta_v\), \(W_\theta=\theta_w\), and \(C=1+U+V\). The [Dirichlet source transform](dirichlet-source.md) gives

\[
\widehat{\mathcal A}=\widehat{\mathcal J}\,
\frac{\mathsf C}{T-\mathsf B}\bigl[\psi(T)-\psi(\mathsf B)\bigr],
\qquad
\widehat{\mathcal B}=\widehat{\mathcal J}\,
\frac{\mathsf C}{T-\mathsf A}\bigl[\psi(T)-\psi(\mathsf A)\bigr],
\]

where \(\mathsf A=a+s+t\), \(\mathsf B=b-t\), \(\mathsf C=1-a-b\), and \(T=1+s\) in kinematic Mellin variables \(a,b,c\). Consequently

\[
(T-\mathsf B)\widehat{\mathcal A}
-(T-\mathsf A)\widehat{\mathcal B}
=\mathsf C\,[\psi(\mathsf A)-\psi(\mathsf B)]\widehat{\mathcal J}.
\]

The exact gamma product obeys

\[
\partial_t\log\widehat{\mathcal J}
=\psi(\mathsf A)-\psi(\mathsf B)-\psi(1+t)+\psi(1-s-t).
\]

Since Mellin transformation sends \(U,V\) to \(-a,-b\), inversion proves

\[
\boxed{
(1+s+t+V)\mathcal A-(1-t+U)\mathcal B
=C\,\nabla_t\mathcal J,
\qquad
\nabla_t=\partial_t+\psi(1+t)-\psi(1-s-t).
}
\tag{1}
\]

This is a full integral identity with the normalization retained. In particular the first coefficient is \(1+s+t+V\), including both Mellin parameters.

Through quadratic degree,

\[
\psi(1+t)-\psi(1-s-t)
=\zeta_2(s+2t)+\zeta_3(s^2+2st)+O((s,t)^3).
\]

Thus, for \(p+q=2\), the right-hand coefficient of (1) is \(C R_{pq}\), where

\[
R_{pq}=(q+1)j_{p,q+1}
+\zeta_2(j_{p-1,q}+2j_{p,q-1})
+\zeta_3(j_{p-2,q}+2j_{p-1,q-1}).
\tag{2}
\]

Negative indices mean zero. The left-hand coefficient is

\[
(1+V)\mathcal A_{pq}-(1+U)\mathcal B_{pq}
+\mathcal A_{p-1,q}+\mathcal A_{p,q-1}+\mathcal B_{p,q-1}.
\]

Equation (2) exhibits the known joint cubic functions in an exact weighted source combination. It does not identify either source separately with a particular coproduct entry of \(H\).

## Primitive information in the source

The [joint branch-class proof](../joint-mellin/branch-class.md) and [cubic primitive certificate](../joint-mellin/cubic-primitive.md) establish

\[
\Lambda_6(rj_{12})=\Lambda_6(rj_{21})=-\frac58,
\qquad \Lambda_6(rj_{03})=0.
\]

For a pure function \(T\), the highest-function-weight part of \(rC(T/r)\) is

\[
\left[1-\frac{u\Delta_u+v\Delta_v}{2\Delta}\right]T
=\frac{\epsilon(1-w)}\Delta T,
\qquad \epsilon=1-u-v-w.
\]

The remaining terms differentiate \(T\) and lower its function weight. Therefore the degree-six primitive projection of the source in (2) is

\[
\Lambda_6\bigl[(rCR_{02})_{\rm weight\ 6}\bigr]=0,
\]

\[
\boxed{
\Lambda_6\bigl[(rCR_{11})_{\rm weight\ 6}\bigr]
=-\frac{5\epsilon(1-w)}{4\Delta},
\qquad
\Lambda_6\bigl[(rCR_{20})_{\rm weight\ 6}\bigr]
=-\frac{5\epsilon(1-w)}{8\Delta}.
}
\]

This is a formal projection of the identified source, with algebraic coefficients fixed. It does not apply the primitive derivation as an ordinary differential operator, prove purity of the weighted moment, or determine its degree-seven primitive image. It does show that the new cubic class enters the source system concretely rather than by a parameter-dimension analogy.

## Closed equations and zero-moment identity

The [finite elimination](elimination.md) combines (1) with the weighted Horn equations. Define

\[
X=u(1+U+W_\theta),\quad Y=v(1+V+W_\theta),\quad
K=UV-UY-VX,
\]

\[
D_0=(Y-V)L_u(0,0)+(U-X)L_v(0,0),
\quad D_s=U(V-Y),\quad D_t=2UV-VX-UY.
\]

Then \(D_3(s,t)=D_0+sD_s+tD_t\), and the actual integral satisfies

\[
(1+s)D_3(s,t)H=KC\nabla_t\mathcal J,
\qquad L_w(s,t)H=0.
\tag{3}
\]

The elimination note justifies the canceled Euler factor using the physical integral's growth; it is not discarded from a generic differential ansatz without a boundary condition.

[closed-degree-one.wl](closed-degree-one.wl) substitutes the correct physical seed and the established \(j_{01}=-G_{4,26}/(2r)\). It gives the exact identities

\[
D_0h_{00}=KCj_{01},\qquad
KC\Phi_6=UV\Phi_6.
\]

The first is recorded in [closed-zero-residual.m](closed-zero-residual.m), with residual zero. The first-moment equations are

\[
\begin{aligned}
D_0h_{10}&=KC(j_{11}+\zeta_2j_{00})-(D_0+D_s)h_{00},\\
D_0h_{01}&=KC(2j_{02}+2\zeta_2j_{00})-D_th_{00},\\
L_wh_{10}&=-W_\theta h_{00},\qquad L_wh_{01}=0.
\end{aligned}
\tag{4}
\]

All source terms, including the explicit periods, are retained.

## Bounded source-basis failure

[The necessary-equation calculation](necessary.md) solves \(L_w\) exactly in the supplied thirteen-dimensional odd weight-six basis. For \(rh_{01}\), the homogeneous space is

\[
\operatorname{span}\{G_{6,100},G_{6,103},G_{6,106},G_{6,109}\}.
\]

For \(rh_{10}\), an explicit particular vector is added to the same four-dimensional space. The exact exchange symmetry reduces the aligned homogeneous space to two differences, but no nonzero indexed-ray value is imposed.

Adding the closed equation (4) gives the following exact coefficient-system ranks:

| Ansatz or diagnostic | Active parameter rank | Augmented rank | Outcome for both first moments |
| --- | --- | --- | --- |
| Supplied odd \(G_6\) basis after the full \(L_w\) constraint | 4 | 5 | Inconsistent |
| Same basis, with only the explicit \(\zeta_2\) symbol removed from the source | 4 | 5 | Inconsistent |
| Supplied basis plus \(\zeta_2G_{4,26}/r\) and \(\zeta_2G_{4,27}/r\), imposing both equations | 6 | 7 | Inconsistent |

The additional \(\zeta_3\Phi_6\) direction is homogeneous for both operators and cannot change the last rank mismatch. The middle row is an algebraic diagnostic, not a physically renormalized family: the constants inside each source-basis function remain unchanged.

The bare systems and exact expressions are preserved in [closed-degree-one.json](closed-degree-one.json) and `closed-degree-one-S10.m`, `closed-degree-one-S01.m`. The explicit-period diagnostic is [degree-one-split.json](degree-one-split.json). The minimal period extension is [degree-one-period.json](degree-one-period.json), reproduced by [degree-one-period.wl](degree-one-period.wl).

These are coefficientwise tests in the specified source-function ansatz. They do not include general kinematic products such as a logarithm times an odd weight-five function, an even weight-two function times an odd weight-four function, or an even weight-three function times the scalar hexagon. The supplied basis is not generally closed under these products. Their exact shuffle relations and any additional pure classes must be controlled before using a larger ansatz. No inference that the weighted integral is impure or irrelevant to the amplitude follows from the current failure.

## Next finite step

The next useful extension is the full lower-product space at weight six, with the physical source equations and normalization unchanged. The period-only extension is insufficient. A successful larger fit would still require an integral-to-basis branch argument for the weighted system; the unweighted eight-monodromy theorem cannot simply be assumed for the new inhomogeneous equations.

The physical top-log constraints supplied by the Mellin transform have not been used to fix the four free coefficients here. Such a fit would constrain the bare ansatz but could be altered by the kinematic products just described. The current result stops at an exact source identity, a verified physical seed, explicit finite necessary spaces, and a precisely scoped failure of the two smallest ansätze. It supplies no weighted quadratic primitive-span identification or four-loop CM conclusion.

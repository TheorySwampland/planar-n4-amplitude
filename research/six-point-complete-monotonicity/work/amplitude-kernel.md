# Common kernel for the three-loop amplitude derivative

Research date: 2026-11-15. This note derives an exact common-parameter representation for the full even-ladder combination in [the cancellation analysis](three-loop-cancellation.md). It keeps all lower-weight counterterms and does not replace the amplitude by a positive component.

The representation now proves CM of the full amplitude triple derivative on the unit cube. Its raw cyclic density is signed, so its rational part is first integrated exactly. Both resulting terms, $\mathcal I_\eta$ and $-C_{\rm eff}$, have complete CM proofs: the first uses a combined Mellin Laplace density, and the second uses uniform cyclic moment domination with exact finite remainder certificates. The [full three-loop theorem](three-loop-cm.md) adds the face and line results and the value bound. The new derivations remain pending independent review.

## Full-function derivative target

Retain precisely the problem's coupling convention. Let

\[
\mathcal L=\frac1{16}\sum_{\rm cyc}\Omega_2^{(2)}
-\frac18\sum_{\rm cyc}\widetilde\Omega_{\rm e}^{(3)}
-\frac3{32}\sum_{\rm cyc}\widetilde\Omega_{{\rm e},2}^{(2)}.
\]

The established exact identity is

\[
\mathcal E^{(3)}_{uvw}=\mathcal L_{uvw}-C,
\qquad
C=\frac1{16uvw}\left[\sum_{\rm cyc}\frac{K_u}{1-u}+\epsilon\Phi_6\right],
\quad\epsilon=1-u-v-w,
\]

where

\[
K_u=\frac{t_u^3}{6}+\frac{t_u}{2}\log^2(v/w)+2\zeta_2t_u
+H_{101}(1-u)+H_{111}(1-u)+4A_3(u),
\]

\[
t_u=-\log u,\qquad A_3(u)=-\operatorname{Li}_3(1-1/u).
\]

Every function used below has its physical or enveloping normalization fixed in arXiv:1806.01361v2. In particular, whole-function coproduct relations are used before differentiating. An arbitrary representative modulo a \(w\)-independent bivariate function would not suffice for the intermediate formulas involving \(\partial_{uv}\Omega_2^{(2)}\).

## Indexed derivative identity

Write

\[
H=H_O=-\mathcal O^{(2)}/\sqrt\Delta,\qquad
P_s=H_P=-\mathcal O_2^{(1)}/\sqrt\Delta,
\]

and use \(F=\Omega^{(3)}\), \(A=\Omega_2^{(2)}\) for the two weight-six even ladders. Their third-variable derivatives are

\[
F_w=-H,\qquad A_w=-P_s.
\]

For any scalar function \(h\), define

\[
\mathscr M[h]=\frac{w}{uv}\left[h+uh_u+vh_v-(1-w)h_w\right].
\]

The homogeneous physical-ladder equation gives \(F_{uv}=\mathscr M[H]\). A new exact indexed identity gives the corresponding result for the full enveloping function:

\[
\boxed{\quad A_{uv}=\mathscr M[P_s].\quad}
\]

[The indexed-derivative derivation](amplitude-kernel/indexed-derivative.md) retains the Mellin-index drifts and every \(\kappa\) term. They cancel, leaving the original homogeneous ladder equation. This is not inferred from the bivariate-ambiguous primitive used in the earlier finite basis calculation.

One useful byproduct is the positive face formula

\[
A_{uv}(u,v,1)=\frac2{uv}\int_0^1\!\int_0^1
\frac{\log^2(z/t)\,dz\,dt}
{[u+(1-u)z][v+(1-v)t]}.
\]

Together with \(A_w=-P_s\), it implies that \(A_{uv}\) is CM for \(u,v>0\), \(0<w<1\). This component fact is not used to discard the other amplitude terms.

## Mixed-numerator reduction

Set \(c=1-u-v\) and

\[
\mathscr V=-u(1-u)\partial_u-v(1-v)\partial_v+c(1-w)\partial_w.
\]

The complete coproduct relations, including the Catalan coefficients for physical ladders, give

\[
\partial_w\widetilde\Omega_{\rm e}^{(3)}
=-\frac{\mathscr V F}{2w}-\frac{cH}{2w}-\frac18P_s,
\]

\[
\partial_w\widetilde\Omega_{{\rm e},2}^{(2)}
=-\frac{\mathscr V A}{2w}-2f_{6,w}-2H-P_s-\frac{cP_s}{2w}.
\]

Here \(f_n\) is the source's rational-letter function,

\[
f_n=-\sum_{j=0}^{\lfloor n/2\rfloor}
\frac{\log^{n-2j}(u/v)}{(n-2j)!}\Omega^{(j)}(1,1,w).
\]

For the indexed function the \(\kappa\) contributions combine into \(-2f_{6,w}\); omitting them would change the final amplitude counterterm. The exact source coefficients are detailed in the linked indexed derivation.

Define the linear differential operator

\[
\mathscr R[h]=
\frac{u(1-u)\partial_u\mathscr M[h]+v(1-v)\partial_v\mathscr M[h]+2c\mathscr M[h]}{2w}
-\frac c2h_{uv}+\frac12(h_u+h_v).
\]

For either even function \(X\) with \(X_w=-h\) and \(X_{uv}=\mathscr M[h]\), direct differentiation gives

\[
\partial_{uv}\!\left[-\frac{\mathscr V X}{2w}-\frac{ch}{2w}\right]=\mathscr R[h].
\]

Therefore

\[
(\widetilde\Omega_{\rm e}^{(3)})_{uvw}=\mathscr R[H]-\frac18(P_s)_{uv},
\]

\[
(\widetilde\Omega_{{\rm e},2}^{(2)})_{uvw}
=\mathscr R[P_s]-(P_s)_{uv}-2H_{uv}-2f_{6,uvw}.
\]

Combining all coefficients yields the full primitive derivative:

\[
\boxed{
\mathcal L_{uvw}=\sum_{\rm cyc}
\left[\frac3{16}H_{uv}+\frac3{64}(P_s)_{uv}
-\frac18\mathscr R[H]-\frac3{32}\mathscr R[P_s]
+\frac3{16}f_{6,uvw}\right].
}
\]

Only the two established scalar odd kernels remain. No discriminant denominator or higher-weight basis function appears in this formula.

## Explicit boundary counterterm

The source line formulas give

\[
f_{6,uvw}
=-\frac1{uv}\left[\frac12\ell(w)\log^2(u/v)+\Phi_6(1,1,w)\right],
\qquad \ell(w)=\frac{-\log w}{1-w}.
\]

For example, write \(d=\log(u/v)\) and

\[
f_6=\frac{d^6}{720}
-\frac{d^4}{24}\Omega^{(1)}(1,1,w)
-\frac{d^2}{2}\Omega^{(2)}(1,1,w)
-\Omega^{(3)}(1,1,w).
\]

Using \(\partial_{uv}d^n=-n(n-1)d^{n-2}/(uv)\),
\(-\partial_w\Omega^{(1)}(1,1,w)=\ell(w)\), and
\(-\partial_w\Omega^{(2)}(1,1,w)=\Phi_6(1,1,w)\) proves the formula.

Thus define the explicit nonnegative boundary contribution

\[
C_{\rm b}=\frac3{16}\sum_{\rm cyc}
\frac{\frac12\ell(w)\log^2(u/v)+\Phi_6(1,1,w)}{uv}.
\]

It enters the amplitude with a minus sign. Its pointwise positivity alone is sufficient for the sign diagnosis below; no unproved mixed-derivative property of its separate squared-log term is assumed.

## Shared two-parameter measure

Use the ordered rung representation derived in [the comparison note](ladder-comparison/proof.md). To avoid confusing parameters with the indexed function, call the positive parameters \(a,b\), and set

\[
S=a+b+ab,\qquad
q=(1+ua)(1+vb),\qquad k(q,w)=\frac{\log(q/w)}{q-w},
\]

\[
W(a,b)=\int_0^a\!\int_0^b\frac{d\alpha\,d\beta}{\alpha+\beta+\alpha\beta},
\qquad m(a,b)=\frac12\log^2(b/a)-\zeta_2.
\]

Then

\[
H=\int\frac{da\,db}{S}\,Wk,
\qquad P_s=4\int\frac{da\,db}{S}\,mk.
\]

Both identities are exact. The signed weight \(m\) must be retained; deleting its normalization subtraction would change the enveloping kernel.

Because the weights do not depend on the cross ratios, the preceding differential operators pass through the integral. Define

\[
\eta(a,b;u,v,w)
=\frac3{16}(W+m)\partial_{uv}k
-\frac18(W+3m)\mathscr R[k].
\]

The exact common-parameter representation is

\[
\boxed{
\mathcal E^{(3)}_{uvw}
=\sum_{\rm cyc}\int_0^\infty\!\int_0^\infty
\frac{\eta(a,b;u,v,w)}{a+b+ab}\,da\,db
-C_{\rm b}-C.
}
\]

This expression preserves the actual amplitude and every counterterm. In particular, it is not an inequality obtained by replacing the physical kernel by a constant multiple of the enveloping one.

## Elementary density

All derivatives in the density can be made explicit. Write \(X=1+ua\), \(Y=1+vb\), so \(q=XY\), and use \(k_q,k_{qq}\) for derivatives in the first argument. Then

\[
\partial_{uv}k=ab(k_q+qk_{qq}),
\]

\[
\boxed{\mathscr M[k]=\frac1{uvq}+wab\,k_q.}
\]

The latter identity follows from \(qk_q+wk_w=-k\) and \(k+(q-w)k_q=1/q\). Substitution gives

\[
\begin{aligned}
\mathscr R[k]={}&\frac{ab}{2}[q-(1-u)Y-(1-v)X]k_{qq}
+\frac{cab+aY+bX}{2}k_q\\
&-\frac{u+v}{2uvwq}
-\frac{(1-u)(X-1)Y+(1-v)(Y-1)X}{2uvwq^2}.
\end{aligned}
\]

Thus the remaining rung density contains only a known weight-two dilogarithmic function \(W\), a squared parameter logarithm, and derivatives of an elementary logarithmic divided difference. The scalar-hexagon part of \(C\) can also be absorbed into this same measure, since \(\Phi_6=\int k\,da\,db/S\). Specifically, let

\[
\gamma=\eta-\frac{\epsilon}{48uvw}k,
\qquad
C_{\rm e}=C_{\rm b}+\frac1{16uvw}\sum_{\rm cyc}\frac{K_u}{1-u}.
\]

Then an equivalent full-amplitude formula is

\[
\boxed{
\mathcal E^{(3)}_{uvw}
=\sum_{\rm cyc}\int\frac{\gamma(a,b;u,v,w)}{a+b+ab}\,da\,db-C_{\rm e}.
}
\]

The factor \(1/48\) distributes the single symmetric scalar-hexagon counterterm equally among the three cyclic integrals.

## Precise sign obstruction

The raw common density is not pointwise nonnegative, even on the target simplex. Along \(a=b\to0^+\),

\[
W\to0,\qquad m=-\zeta_2,\qquad
\partial_{uv}k\to0,\qquad
\mathscr R[k]\to-\frac{u+v}{2uvw}.
\]

Consequently

\[
\boxed{
\eta(a,a;u,v,w)\longrightarrow
-\frac{3\zeta_2(u+v)}{16uvw}<0.
}
\]

For \(\epsilon>0\), absorbing the scalar-hexagon counterterm makes this corner still more negative:

\[
\gamma(a,a;u,v,w)\longrightarrow
-\frac{3\zeta_2(u+v)}{16uvw}
-\frac{\epsilon}{48uvw}k(1,w)<0.
\]

The cyclic sum of these limits is negative as well. Since \(C_{\rm e}\) is nonnegative on the simplex, it cannot repair this particular pointwise density. Positive contributions elsewhere in parameter space must compensate. The negative parameter neighborhood does not determine the sign of the full integral and therefore is not an amplitude counterexample.

This diagnosis applies only to the unintegrated density just displayed. In particular, its rational part can be integrated and combined with the counterterm before seeking an inequality. The following calculation performs that step exactly.

## Integrated rational part

Split \(\mathscr R[k]=\mathscr R_{\rm log}[k]+\mathscr R_{\rm rat}[k]\), where the first part contains the \(k_q,k_{qq}\) terms in the elementary formula, and the second part contains its two rational terms. Define

\[
I_W(u,v)=\int\frac{W(a,b)}{S(1+ua)(1+vb)}\,da\,db,
\qquad
I_m(u,v)=\int\frac{m(a,b)}{S(1+ua)(1+vb)}\,da\,db.
\]

Both bivariate integrals can be evaluated in already known functions. Write \(c=1-u-v\), \(d=\log(u/v)\), and

\[
N=A_4(u)+A_4(v)-\frac{d^4}{24}-\frac{\zeta_2d^2}{2}-\frac74\zeta_4,
\qquad A_4(u)=-\operatorname{Li}_4(1-1/u).
\]

Then

\[
\boxed{\quad cI_W=\Psi^{(2)}(u,v),\qquad cI_m=N.\quad}
\]

The second identity is the \(s^2\) coefficient of the exact \(C_s\) beta-integral evaluation in [the centered Mellin derivation](ladder-kernel/moment-derivation.md).

For the first identity, the common physical kernel gives
\(-w\partial_wH_O\to I_W\) as \(w\to0^+\), while \(wH_O\), \(w\partial_uH_O\), and \(w\partial_vH_O\) tend to zero. Take this limit in the exact scalar source equation \(\mathscr D_1H_O=\Omega^{(2)}\), and use the author-normalized full-function boundary \(\Omega^{(2)}(u,v,0)=\Psi^{(2)}(u,v)\). This proves the identity without an ambiguous bivariate integration constant. [The rational-moment derivation](amplitude-kernel/rational-moment.md) records the domination bounds, as well as its fixed-loop generalization. The apparent singularity at \(c=0\) is removable in the bivariate integrals.

Set

\[
G=I_W+3I_m=\frac{\Psi^{(2)}+3N}{c}.
\]

The integrated rational contribution is

\[
\int\frac{W+3m}{S}\mathscr R_{\rm rat}[k]\,da\,db
=\frac{u(1-u)G_u+v(1-v)G_v-(u+v)G}{2uvw}.
\]

Accordingly define

\[
C_{\rm R}=\frac1{16uvw}\sum_{\rm cyc}
\left[u(1-u)G_u+v(1-v)G_v-(u+v)G\right],
\qquad C_{\rm eff}=C+C_{\rm b}+C_{\rm R}.
\]

The exact full-amplitude regrouping becomes

\[
\boxed{
\mathcal E^{(3)}_{uvw}
=\sum_{\rm cyc}\int\frac{\eta_{\rm log}(a,b;u,v,w)}{a+b+ab}\,da\,db
-C_{\rm eff},
}
\]

where the simplified logarithmic density is

\[
\begin{aligned}
16\eta_{\rm log}={}&ab\left\{2qW+[(1-u)Y+(1-v)X](W+3m)\right\}k_{qq}\\
&+\left[(2ab-a-b)W-3(a+b)m\right]k_q.
\end{aligned}
\]

The simplification uses \(cab+aY+bX=a+b+ab=S\). Thus no separate rational \(1/q\) or \(1/q^2\) term remains inside this integral.

For an entirely explicit effective counterterm, define

\[
N_1=-A_3(u)-A_3(v)+(u-v)\left(\frac{d^3}{6}+\zeta_2d\right),
\]

so \(u(1-u)N_u+v(1-v)N_v=N_1\). Then

\[
\begin{aligned}
u(1-u)G_u+v(1-v)G_v-(u+v)G
={}&\frac{u(1-u)\Psi^{(2)}_u+v(1-v)\Psi^{(2)}_v+3N_1}{c}\\
&+\frac{2uv[\Psi^{(2)}+3N]}{c^2}.
\end{aligned}
\]

In the remaining elementary terms, the squared logarithms from \(C\) and \(C_{\rm b}\) combine to

\[
\frac12\sum_{\rm cyc}(1+3u)\ell(u)\log^2(v/w)
\]

inside the common numerator \(16uvwC_{\rm eff}\). The other boundary terms are \(3\sum_u u\Phi_6(1,1,u)\). These formulas keep the full primitive, rational piece, and counterterm together. The later positive-piece argument proves CM of \(-C_{\rm R}\), and the separate [effective-counterterm theorem](amplitude-kernel/effective-cm.md) controls the complete combination on the cube.

## Improved origin organization

The integrated rational part changes the asymptotic sign analysis substantially. At total power zero, the highest logarithmic polynomial of \(G\) is

\[
G^{\rm top}(u,v)=\frac12t_ut_v(t_u^2-t_ut_v+t_v^2).
\]

This follows from \(\Psi^{(2),\rm top}=t_u^2t_v^2/4\) and the explicit \(N\). Consequently the cubic logarithmic numerator from the cyclic sum in \(C_{\rm R}\) is

\[
\left(16uvwC_{\rm R}\right)^{\rm top}
=-\sum_i t_i^3-\frac12\sum_{i\ne j}t_i^2t_j.
\]

The original counterterm has

\[
\left(16uvwC\right)^{\rm top}
=\sum_i t_i^3+\frac12\sum_{i\ne j}t_i^2t_j-2t_ut_vt_w.
\]

The boundary term \(C_{\rm b}\), multiplied by \(uvw\), is power suppressed at the origin. Thus the large cubic sums cancel exactly:

\[
\boxed{\quad
\left(16uvwC_{\rm eff}\right)^{\rm top}=-2t_ut_vt_w.
\quad}
\]

In particular, the sign-adjusted effective counterterm \(-C_{\rm eff}\) has the correct positive leading term on every fixed anisotropic origin ray \((u,v,w)=(x^a,x^b,x^c)\) with positive \(a,b,c\). This statement retains the compensation lost by a constant comparison of separate ladders. These asymptotics alone do not establish either part's global CM signs; the completed proofs use the independent positive-density and coefficient arguments below.

As a bounded diagnostic of the new full-function organization, a two-parameter quadrature at \((0.1,0.1,0.1)\) gives

\[
C_{\rm eff}\simeq-3972.7873014,
\qquad \sum_{\rm cyc}\int\frac{\eta_{\rm log}}S\simeq1945.1176121.
\]

Their difference is \(5917.9049136\), agreeing with the already available independent-variable author-basis jet \(\mathcal E^{(3)}_{uvw}=5917.904913592662\ldots\). These values are floating-point evidence for the organization, not rigorous sign bounds. They also show why the negative corner of the earlier unintegrated density should not be treated as the end of the combined-kernel route.

The [complete origin calculation](amplitude-kernel/origin.md) strengthens this check. The entire leading-power expression, including its zeta-valued lower logarithms, cancels from the integral \(\mathcal I_\eta=\sum\int\eta_{\rm log}/S\). Its first-power highest-logarithmic term is

\[
\left(16uvw\mathcal I_\eta\right)_{\text{degree }1,\,\log^3}
=\sum_{\rm cyc}u\,t_u\,[3t_v^2-2t_vt_w+3t_w^2].
\]

This polynomial is positive on every fixed positive anisotropic origin ray. On the diagonal it gives \(\mathcal I_\eta\sim3t^3/(4x^2)>0\). It supplies a necessary local value-sign check, not a separate CM theorem for the integral.

## Proved positive pieces after integration

Two pieces of the improved organization have derivative-stable positivity.

First, the part of \(\eta_{\rm log}\) proportional to the physical rung weight \(W\) is pointwise CM on \((0,1)^3\). Its scalar factor is

\[
\frac{16\eta_W}{W}
=2ab(qk_{qq}+k_q)+(a+b)(-k_q)
+ab[(1-u)Y+(1-v)X]k_{qq}.
\]

The joint CM kernel \(k(XY,w)\) satisfies

\[
qk_{qq}+k_q=\partial_X\partial_Yk(XY,w),\quad
-k_q=\frac{-\partial_Xk(XY,w)}Y,
\]

\[
Yk_{qq}=\frac{\partial_X^2k(XY,w)}Y,\qquad
Xk_{qq}=\frac{\partial_Y^2k(XY,w)}X.
\]

Each right side is CM. The affine substitutions \(X=1+ua,Y=1+vb\), the positive parameter factors, and the CM factors \(1-u,1-v\) on the cube preserve the property. Integration against \(W/S\) therefore proves CM of this physical contribution. The \(m\) part requires the combined Mellin proof below.

Second, \(G=I_W+3I_m\) is CM on the positive \((u,v)\) quadrant. This is immediate for \(I_W\) from its positive rational kernel. For \(I_m\), retain its Mellin generating integral and reciprocate the two parameters:

\[
I_s=\frac1{B(s)}\int_0^\infty\!\int_0^\infty
\frac{(a/b)^s}{(1+a+b)(u+a)(v+b)}\,da\,db.
\]

Schwinger parameters for the three denominators, followed by the \(a,b\) integrations, cancel \(B(s)=\Gamma(1+s)\Gamma(1-s)\) and give

\[
I_s=\int_{x,y,t>0}
\frac{e^{-ux-vy-t}}{(x+t)(y+t)}
\left(\frac{y+t}{x+t}\right)^s\,dx\,dy\,dt.
\]

Thus \(I_m=[s^2]I_s\) has a positive joint Laplace density proportional to \(\tfrac12\log^2((y+t)/(x+t))\). It is CM, as is \(G\).

Consequently the sign-adjusted rational contribution

\[
-C_{\rm R}=\frac1{16}\sum_{\rm cyc}
\left[
\frac{(1-u)(-G_u)}{vw}+\frac{(1-v)(-G_v)}{uw}
+\frac G{vw}+\frac G{uw}
\right]
\]

is CM on the cube. The original \(C\) is CM on the simplex by [the counterterm argument](amplitude-counterterm.md). The boundary term \(C_{\rm b}\) is also CM on the cube after grouping its squared logarithm with \(\zeta_2\), using

\[
\Phi_6(1,1,w)-\zeta_2\ell(w)
=\frac{\zeta_2H_1(1-w)-H_{12}(1-w)}{1-w},
\]

whose Taylor coefficients at \(1-w=0\) are nonnegative. The remaining cross-ratio factor is the positive Laplace kernel \([\tfrac12\log^2(u/v)+\zeta_2]/(uv)\).

These facts alone do not assert that a difference of the resulting CM functions is CM. The next result handles the complete Mellin contribution without separating its compensating terms. The effective counterterm is still not controlled by CM of its separate summands.

An additional [parameter integration-by-parts organization](amplitude-kernel/parameter-ibp.md) moves all \(u,v\) derivatives onto the shared weights. It cancels the explicit mixed second derivative of the Mellin weight and leaves elementary weights multiplying \(k\) and \(k_w\). Its boundary terms are controlled. The completed proof does not require pointwise positivity of that alternative cyclic density.

## Complete Mellin contribution

The [combined second-moment proof](amplitude-kernel/mellin-log.md) now establishes CM of the entire integrated $m$ contribution on the positive octant. Define normalized Mellin integrals $U_s,V_s$ with weights $a(-k_q)$ and $b(-k_q)$, respectively, and put

\[
M_s=-\partial_u[(1-u)V_s]-\partial_v[(1-v)U_s].
\]

The contribution in one orientation is exactly $3[s^2]M_s/16$. Integration by parts and a change to the external Laplace rates give

\[
[s^2]M_s=\int_{R,T,Z>0}e^{-uR-vT-wZ}\,\mathcal L_2(R,T,Z)\,dR\,dT\,dZ,
\qquad \mathcal L_2\ge0.
\]

The density proof uses the normalized bilinear moment

\[
N_s(a,b,h)=\frac1{\Gamma(1+s)\Gamma(1-s)}
\int_{x,y>0}(x/y)^s e^{-ax-by-hxy}\,dx\,dy.
\]

Positive mixtures of gamma distributions give the exact inequalities $N_2\ge0$, $\partial_hN_2\le N_0/(ab)$, and $(\partial_b-\partial_a)N_1\ge(a^{-1}+b^{-1})N_0$. They make the full Laplace density nonnegative after the compensating terms have been combined. The [separate auxiliary moments](amplitude-kernel/mellin-auxiliary-obstruction.md) do fail CM, so that cancellation is essential.

Together with the physical-weight argument, this proves

\[
\boxed{\mathcal I_\eta\text{ is CM on }(0,1)^3.}
\]

The independent [Mellin line theorem](amplitude-kernel/mellin-line.md) gives explicit coefficients for every even moment on $(1,1,w)$. The subsequent [all-moment Volterra theorem](combined-mellin-family.md) extends the global positive-density result to every even Mellin coefficient. These are kernel-family statements, not an all-loop amplitude theorem; the actual four-loop bulk sector contains new functions outside the cyclic ladder and lower-product span.

The [effective-counterterm theorem](amplitude-kernel/effective-cm.md) proves $-C_{\rm eff}$ is CM on the cube by an exhaustive coefficient argument. Uniform physical-plus-Mellin moment inequalities cover every infinite index family, and 30 exact certificates cover the finite remainder. Its numerator without the $(uvw)^{-1}$ prefactor fails CM, and the full function becomes negative on the large diagonal outside the cube. Thus a bare positive Laplace measure and simple monotone-index induction remain excluded; the successful coefficient proof retains the bounded domain and full cyclic compensation. The prior [targeted separation test](amplitude-separation-scan.md) is numerical evidence only and is not used in this theorem.

Consequently the exact regrouping gives

\[
\boxed{\mathcal E^{(3)}_{uvw}=\mathcal I_\eta+(-C_{\rm eff})
\text{ is CM on }(0,1)^3.}
\]

## Scope and continuation

The new full indexed homogeneous identity and the mixed-numerator reduction remove the previous ambiguity from the common-parameter calculation. The representation above is exact at the level of the actual independently differentiated amplitude, with no omitted finite normalization or bivariate integration constant.

Derivative interchange in the shared measure follows from the existing Mellin and rung convergence bounds: on a compact positive kinematic set, absolute logarithmic moments are finite and derivatives of the positive Laplace kernel are dominated by the same kernel at a smaller positive point. Rational prefactors in \(\mathscr R\) are bounded on such compact sets. This justifies the fixed finite differentiations used here.

The bulk derivative theorem above, the [full mixed-face theorem](three-loop-face/face-uniform.md), and the established pure-line theorem give every nonzero three-loop derivative sign on the cube by boundary integration. The finite value bound completes [three-loop CM on the simplex](three-loop-cm.md). The common projective measure in [hexagon-weight.md](hexagon-weight.md) remains a useful alternative organization, although its raw density is signed. The all-loop amplitude proposition remains unresolved beyond these fixed-loop results.

An additional exact substitution keeps only an integrated scalar hexagon and explicit bivariate functions in \(G\):

\[
G=\frac1c\left[\int_0^1\Phi_6(u,v,t)\,dt+Q(u,v)\right],
\]

\[
Q=f(u)f(v)+g(u)+g(v)+3A_4(u)+3A_4(v)
-\frac18\log^4(u/v)-\frac32\zeta_2\log^2(u/v)+\frac34\zeta_4,
\]

where \(f(u)=-\operatorname{Li}_2(1-1/u)\) and \(g(u)=\Omega^{(2)}(u,1,1)\). This follows from the exact face formula for \(\Omega^{(2)}(u,v,1)\) and \(\partial_w\Omega^{(2)}=-\Phi_6\). It can be inserted into the complete cyclic \(C_{\rm eff}\) before taking inequalities, to seek positive divided differences rather than a constant comparison between separate kernels. No sign claim for that further regrouping is made here.

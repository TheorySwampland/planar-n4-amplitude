# Source coordinate from a physical cut boundary

The compact interval and all four term kernels of the reduced periodic source have an exact realization on the polar coordinate of a positive-energy \(q\)-channel cut, at a collinear boundary of the graph-94 form-factor cut. This supplies a physical origin for the longitudinal geometry beyond the earlier auxiliary-leg gluing attempt. It does not yet identify the coefficient functions, fermionic sewing, or restricted six-point amplitude discontinuity.

The derivation uses the [one-mass-box pushforward](graph94-pushforward-box.md) and the already proved [single-edge tail theorem](qbar-edge-tail.md). Its algebraic checks are part of [graph94-pushforward-box.py](graph94-pushforward-box.py), with the `source_boundary_bridge` record in [graph94-pushforward-box.json](graph94-pushforward-box.json).

## Cut configuration

Use the exact graph routing \(h=a+b\), \(y=c-p_1\), \(k=d+p_1-c\), with

\[
h^2=(q-h)^2=0,\qquad
y^2=(p_2+p_3-y)^2=0.
\]

Choose the positive-energy two-body cycles for these pairs. The outer collinear locus \(y=p_2\) gives

\[
c=p_1+p_2,\qquad q-c=p_3,\qquad
\frac{c^2}{q^2}=u.
\tag{1}
\]

It is a collinear boundary after resolving the corresponding singular region, not a boundary of the unpunctured phase-space sphere. No claim that the full heptacut cycle localizes there is made.

In the [causally completed six-cut](graph94-pushforward.md), the restored massless-box channel is \((y-p_2)^2=-s_{23}\eta\), so (1) is precisely \(\eta=0\), its physical collinear corner. The source geometry therefore sits at an infrared boundary of the cut, not at a nonsingular value where the integrated box can simply be evaluated. A finite boundary density must inherit the common regulator and subtraction prescription.

Write \(M=c^2\), \(Q=q^2\), \(r=q-h\), and

\[
s=(c-r)^2=-2h\cdot p_3,\qquad
t=(c-h)^2=-2r\cdot p_3.
\]

In the \(q\) rest frame let \(x=(1-\cos\theta_{h,p_3})/2\). Then

\[
s=-(Q-M)x,\qquad t=-(Q-M)(1-x),\qquad 0<x<1.
\tag{2}
\]

Both \(s,t\) are negative in the interior. The endpoints are the physical collinear configurations \(h\parallel p_3\) and \(r\parallel p_3\).

## Longitudinal map

Define

\[
\tau=\frac{x}{1-x}=\frac{s}{t}
=\frac{h\cdot p_3}{r\cdot p_3}>0.
\tag{3}
\]

The rational compact coordinate is

\[
\boxed{T=\frac{M-s}{M-t}
=\frac{u+(1-u)x}{1-(1-u)x}
=\frac{\tau+u}{1+u\tau}.}
\tag{4}
\]

Thus \(x\in(0,1)\) maps to \(\tau\in(0,\infty)\) and then \(T\in(u,1/u)\). Exchanging the two cut momenta \(h\leftrightarrow r\) sends \(x\mapsto1-x\), \(\tau\mapsto1/\tau\), and \(T\mapsto1/T\). This is precisely the compact path and reflection of the [reduced tail construction](cut-relative-lift.md#compact-tail-correspondence).

The equality concerns cut loop momenta. It does not unfold the form factor into a six-point external configuration by adding finite auxiliary legs, the construction excluded in [source-cut-gluing.md](source-cut-gluing.md).

## Measure and kernel

At \(D=4\), the azimuthally integrated raw \(q\)-channel phase measure is \(d\Phi_q^+=(\pi/2)dx\). The inner one-mass-box double cut has rational prefactor \(1/(st)\). Therefore

\[
\frac{dx}{st}=\frac{d\tau}{(Q-M)^2\tau}.
\tag{5}
\]

The source's basic logarithmic longitudinal measure thus arises from the cut phase measure multiplied by the box prefactor. The dimensionally regulated expression is given in the pushforward note; (5) is its rational four-dimensional part, not permission to discard infrared regulation.

At fixed external invariants, the other two source forms satisfy

\[
\begin{aligned}
\omega_1&=-d\log\tau+2d\log(\tau+u)
=d\log\frac{(M-s)^2}{st},\\
\omega_4&=-d\log\tau+2d\log(1+u\tau)
=d\log\frac{(M-t)^2}{st},\\
\omega_0&=d\log\tau=d\log(s/t).
\end{aligned}
\tag{6}
\]

Consequently the complete reduced-tail operation

\[
G_d=J_4-J_1-I(T_1)+I(O_1)
\]

has the invariant-form realization

\[
\boxed{G_d=\int\left[
E_4\,d\log\frac{(M-t)^2}{st}
-E_1\,d\log\frac{(M-s)^2}{st}
-T_1\,d\log(s/t)+O_1\,d\log(s/t)
\right].}
\tag{7}
\]

Here \(O_1=f_{-,1}+f_{-,4}\) is the independent odd coefficient, not an ordinary leading-singularity prefactor. In (7) the coefficient functions are the source functions pulled back by (2)–(3); they have not been derived from the cut state sum.

Equivalently, in the polar variable,

\[
\begin{aligned}
G_d=(Q-M)^2\int_0^1\frac{dx}{st}\bigg[
&E_4\frac{(1+u)x-1}{1-(1-u)x}
-E_1\frac{(1+u)x-u}{u+(1-u)x}\\
&-T_1+O_1\bigg].
\end{aligned}
\tag{8}
\]

This displays all four term kernels relative to the same cut measure. The actual normalized phase measure also has the common factor \(\pi/2\); source and Cutkosky normalizations require their separate physical convention bridge.

The inner angular invariant is

\[
\xi=\frac{st}{(M-s)(M-t)}
=\frac{(1-u)^2\tau}{(\tau+u)(1+u\tau)},
\]

\[
1-\xi=\frac{u(1+\tau)^2}{(\tau+u)(1+u\tau)}.
\tag{9}
\]

Its hypergeometric cut therefore supplies the rational longitudinal alphabet \(\tau,1+\tau,\tau+u,1+u\tau\), with external factors \(u,1-u\). No algebraic square root is needed for this kinematic identification.

## Missing physical map

This construction is a boundary of a four-loop three-point **form-factor** subcut. It has not been identified with the first-entry channel cut of the restricted six-point amplitude. Equation (7) identifies the rational operator geometry only. A physical source-to-cut proof must still produce the functions \(E_1,E_4,T_1,O_1\) and their signs from the appropriate supersymmetric state sum, explain the anomaly or endpoint localization at (1), and transport the actual relative cycle and normalization. The all-loop periodic equation and leading-singularity ansatz remain separate assumptions.

The compact endpoints now have a concrete cut interpretation, but their coefficient cancellation is not implied merely by collinearity. In particular, this geometry does not remove the upper-endpoint odd-function continuation issue recorded in the relative-cut note. Nor does it establish an all-loop map from the amplitude cut module to the form-factor source.

The useful next test is the fermionic/anomaly sewing on this explicit cut boundary. It can now be formulated with fixed momenta, invariant kernels, and a real positive longitudinal path, rather than postulating an unspecified contour transform.

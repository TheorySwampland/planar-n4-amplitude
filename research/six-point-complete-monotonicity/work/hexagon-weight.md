# Common projective hexagon measure

Research date: 2026-11-15. This is an exact reorganization of the established physical-ladder and Mellin representations. It places all three cyclic ladder orientations in one Feynman-parameter measure. It does not yet establish the amplitude subtraction inequality. The derivation awaits independent review.

## Affine polynomial

In the conformal gauge of the scalar-hexagon representation used in [ladder-kernel.md](ladder-kernel.md), restore the homogeneous Feynman polynomial

\[
\begin{aligned}
F(\alpha;u,v,w)={}&
\alpha_1\alpha_3+\alpha_3\alpha_5+\alpha_5\alpha_1
+\alpha_1\alpha_4+\alpha_3\alpha_6+\alpha_5\alpha_2\\
&+v\alpha_2\alpha_4+u\alpha_4\alpha_6+w\alpha_2\alpha_6.
\end{aligned}
\]

For positive parameters and positive cross ratios it is positive and affine in each of the three independent kinematic variables. Write

\[
\int d\mu_\alpha\,f
:=\int_{\alpha_i>0}\delta(\alpha_4-1)\,f\,d^6\alpha.
\]

Thus the established scalar hexagon is $\Phi_6=2\int d\mu_\alpha F^{-3}$. The integrand is projectively homogeneous, so any positive homogeneous projective section gives the same integral.

## Physical ladder as a weighted hexagon

Let $W_0=1$ and

\[
W_{n+1}(A,B)=\int_0^A\!\int_0^B
\frac{W_n(a,b)}{a+b+ab}\,da\,db.
\]

All $W_n$ are nonnegative and symmetric in their two arguments. The [ordered rung formula](ladder-comparison/proof.md) gives

\[
H_L=-\frac{\mathcal O^{(L)}}{\sqrt\Delta}
=\int_0^\infty\!\int_0^\infty
\frac{W_{L-1}(A,B)}{A+B+AB}
k((1+uA)(1+vB),w)\,dA\,dB.
\]

The exact projective lift is

\[
\boxed{
H_L(u,v,w)
=2\int d\mu_\alpha\,
\frac{W_{L-1}(\alpha_4/\alpha_3,\alpha_4/\alpha_5)}
{F(\alpha;u,v,w)^3}.
}
\]

To prove this, fix $\alpha_4=1$ and denote $x=\alpha_3$, $y=\alpha_5$. Integrating $\alpha_1,\alpha_2,\alpha_6$ in the known scalar representation produces

\[
\frac{\log((u+x)(v+y)/(wxy))}
{(1+x+y)[(u+x)(v+y)-wxy]}\,dx\,dy.
\]

The additional weight $W_{L-1}(1/x,1/y)$ is independent of those three integrated parameters, so it passes through the reduction unchanged. The substitutions $A=1/x$, $B=1/y$ then give exactly the ordered rung formula. Restoring $\alpha_4$ in the ratios makes the weight projectively invariant. Positivity and finiteness of the established ladder integral justify the changes of integration order.

This also gives a short independent derivation from the already established representation of the derivative signs:

\[
\begin{aligned}
(-1)^{i+j+k}\partial_u^i\partial_v^j\partial_w^k H_L
={}&2(3)_{i+j+k}\int d\mu_\alpha\,
\frac{W_{L-1}(\alpha_4/\alpha_3,\alpha_4/\alpha_5)}{F^{3+i+j+k}}\\
&\times(\alpha_4\alpha_6)^i(\alpha_2\alpha_4)^j
(\alpha_2\alpha_6)^k\ge0.
\end{aligned}
\]

On compact positive kinematic boxes each inserted ratio, such as $\alpha_4\alpha_6/F$, is bounded by $1/u$, so all derivative orders are locally dominated. This is a reformulation of the physical-ladder theorem, not a new assumption about a rational higher-loop graph.

## One measure for cyclic orientations

The same projective polynomial carries all three orientations. Their weights are

\[
\begin{aligned}
H_L(u,v,w):&\quad W_{L-1}(\alpha_4/\alpha_3,\alpha_4/\alpha_5),\\
H_L(v,w,u):&\quad W_{L-1}(\alpha_2/\alpha_1,\alpha_2/\alpha_3),\\
H_L(w,u,v):&\quad W_{L-1}(\alpha_6/\alpha_5,\alpha_6/\alpha_1).
\end{aligned}
\]

These follow by the cyclic parameter changes $\alpha_i\mapsto\alpha_{i-2}$ and $\alpha_i\mapsto\alpha_{i+2}$, followed by returning to a common projective section. In each case the denominator becomes $F(\alpha;u,v,w)$.

The centered Mellin family has the corresponding lift

\[
J_s(u,v,w)=\frac{2}{\Gamma(1+s)\Gamma(1-s)}
\int d\mu_\alpha\,\frac{(\alpha_3/\alpha_5)^s}{F^3}.
\]

In particular,

\[
\frac{H_{P_1}}4
=2\int d\mu_\alpha\,
\frac{\frac12\log^2(\alpha_3/\alpha_5)-\zeta_2}{F^3},
\]

with ratios $\alpha_1/\alpha_3$ and $\alpha_5/\alpha_1$ for the other two orientations. The small-strip Mellin convergence justifies coefficient extraction and projective changes for these logarithmic moments. Their displayed weights have both signs; their CM theorem uses the additional positive-density transformation already proved in the Mellin note.

## Use in the amplitude problem

This representation separates a common affine kinematic denominator from the physical and enveloping parameter weights. It permits the three cyclic terms to be combined before any sign assertion. Kinematic derivatives only change the denominator power and insert nonnegative parameter monomials, while factors of the cross ratios can potentially be traded for parameter derivatives by integration by parts.

An amplitude proof still has to include the [explicit counterterm](amplitude-counterterm.md), all boundary terms of such integrations by parts, and the mixed-numerator ladder operators. Positivity of the physical weights alone does not control the resulting subtracted density. The [anisotropic comparison obstruction](ladder-comparison/proof.md) excludes replacing those weights by uniform constant multiples of the enveloping weight.

The explicit [cyclic density calculation](hexagon-weight/cyclic-density.md) now combines the exact ladder operators and the scalar-hexagon counterterm in this measure. Its density is negative at the interior parameter point $\alpha_i=1$ for every diagonal $0<u=v=w<1/3$, including target-domain points below $1/4$. Thus the common denominator alone does not give a pointwise positivity certificate. Further parameter integration or rearrangement remains necessary; the negative density does not imply a negative amplitude derivative.

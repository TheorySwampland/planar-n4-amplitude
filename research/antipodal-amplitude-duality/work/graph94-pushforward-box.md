# Graph-94 positive-energy box pushforward

The one-mass box in graph 94's rational routing can be pushed forward on an explicit positive-energy two-particle cycle. Its result is a Gauss hypergeometric function with a coefficientwise MPL expansion. The subsequent positive-energy \(q\)-channel phase-space integral is also coefficientwise MPL, and through finite order its kinematic dependence is simply \(-\log^2(c^2/q^2)\), apart from the stated prefactor and zeta constant.

This computes a specified product of physical two-particle cycles. It is not a replacement of an arbitrary compact elliptic fiber cycle by that product. The remaining one-cut zero-mass box, outer \(y\) integration, graph aggregation, and compatibility with the full heptacut's relative cycle remain separate questions.

The derivation has a useful [source-to-cut consequence](graph94-source-bridge.md): at the genuine outer collinear boundary \(y=p_2\), the physical cut polar angle produces exactly the reduced-source interval \(u<T<1/u\), its Möbius coordinate, and its three rational longitudinal kernels. The standalone bridge note retains all four source terms and the remaining physical-identification requirements. This is a kinematic and measure identification, not yet an equality of the NMHV coefficient functions or fermionic sewings.

## Cycle and invariant

Use the exact routing of [the graph-94 cut](four-loop-graph94-elliptic.md): \(h=a+b\), \(y=c-p_1\), \(k=d+p_1-c\). Put

\[
M=c^2,\qquad Q=q^2,\qquad
s=(c-q+h)^2,\qquad t=(c-h)^2.
\]

Here \(M,Q\) denote squared masses. Suppose \(h,q-h,q-c,c\) are future directed, with \(h^2=(q-h)^2=(q-c)^2=0\), \(0<M<Q\). The inner cut uses

\[
\Gamma_c^+:\qquad a^2=(c-a)^2=0,\quad a^0>0,\quad(c-a)^0>0.
\]

This orientation is essential: the second positive-energy momentum is \(c-a\), even though the original propagator is written \((a-c)^2\). Define the raw cut integral in \(D=4-2\epsilon\) dimensions by

\[
K_\epsilon(M,s,t)=\int
\frac{d^D a\,\delta_+(a^2)\delta_+((c-a)^2)}
{[(a-h)^2+i0][(a+q-h-c)^2+i0]}.
\tag{1}
\]

No \(2\pi\) factors or Cutkosky replacement factors are included in this definition. They can be restored multiplicatively. A convention inserting \(\mu^{2\epsilon}\) per loop multiplies (1) by that factor.

Writing \(r=q-h\) and \(z=q-c\), one has

\[
s=-2h\cdot z<0,\qquad t=-2r\cdot z<0,\qquad Q=M-s-t.
\tag{2}
\]

Both uncut denominators in (1) are nonpositive on \(\Gamma_c^+\): they are \(-2a\cdot h\) and \(-2(c-a)\cdot r\). They vanish at collinear endpoints, rather than crossing a generic interior pole. The common Feynman prescription is inherited at those endpoints.

## Inner box

In the rest frame of \(c\), set \(a=(\sqrt M/2)(1,\mathbf n)\). The radial delta-function integral is

\[
d^D a\,\delta_+(a^2)\delta_+((c-a)^2)
=\frac{M^{-\epsilon}}{2^{3-2\epsilon}}\,d\Omega_{2-2\epsilon}.
\]

The two denominator scales are \((M-t)/2\) and \((M-s)/2\). Their two angular pole directions are \(\widehat{\mathbf h}\) and \(-\widehat{\mathbf r}\). The dimensionless angular invariant is

\[
\xi=\frac{1+\widehat{\mathbf h}\cdot\widehat{\mathbf r}}2
=\frac{st}{(M-s)(M-t)},\qquad
1-\xi=\frac{MQ}{(M-s)(M-t)}.
\tag{3}
\]

Thus \(0<\xi<1\) away from collinear boundaries. Applying the two-lightlike-denominator angular integral, [Somogyi, arXiv:1101.3557v2, equation (49)](https://arxiv.org/html/1101.3557v2#S3.SS3), and Euler's hypergeometric transformation gives

\[
\boxed{
K_\epsilon=-\frac{\pi^{1-\epsilon}\Gamma(1-\epsilon)}
{\epsilon\,\Gamma(1-2\epsilon)\,st}
(M\xi)^{-\epsilon}
{}_2F_1(-\epsilon,-\epsilon;1-\epsilon;1-\xi).
}
\tag{4}
\]

For real \(-1<\epsilon<0\), the angular integral converges and (4) is positive. Its continuation to other kinematics is determined by (1), rather than by independent choices of logarithm signs.

An independent exact normalization check is available at \(D=6\). For pole-direction cosine \(k=1-2\xi\), the remaining one-angle integral splits at \(\cos\theta=k\), because its square root is \(|\cos\theta-k|\). The result is

\[
\Omega_{11}^{D=6}=-\frac{4\pi^2\log\xi}{1-\xi},
\]

which agrees with (4) at \(\epsilon=-1\). The script checks this by elementary piecewise integration, independently of hypergeometric numerical evaluation.

## Coefficientwise MPL form

The hypergeometric factor has the exact formal expansion

\[
{}_2F_1(-\epsilon,-\epsilon;1-\epsilon;x)
=1+\sum_{w\ge2}\epsilon^w
\sum_{j=0}^{w-2}(-1)^j\operatorname{Li}_{w-j,\underbrace{1,\ldots,1}_{j}}(x).
\tag{5}
\]

For a direct proof, its power-series coefficient is

\[
\frac{(-\epsilon)_n^2}{(1-\epsilon)_n n!}
=\frac{\epsilon^2}{n^2}
\frac{\prod_{k=1}^{n-1}(1-\epsilon/k)}{1-\epsilon/n}.
\]

Expand the finite product into elementary harmonic sums, then sum over \(n\). This produces precisely (5), with first index at least two. In particular the first terms are \(1+\epsilon^2\operatorname{Li}_2(x)+\epsilon^3[\operatorname{Li}_3(x)-\operatorname{Li}_{2,1}(x)]+\cdots\).

Consequently the inner pushforward introduces only the rational letters \(M,s,t,M-s,M-t,Q\), together with the dimensional scale and kinematic-independent gamma-function coefficients. No elliptic fiber period remains in this specified inner cycle.

## Subsequent \(h\) pushforward

At fixed \(c\), choose the positive \(q\)-channel cycle \(h^2=(q-h)^2=0\). In the \(q\) rest frame let \(x\) be the polar variable relative to \(q-c\). Then

\[
s=-(Q-M)x,\qquad t=-(Q-M)(1-x),\qquad 0<x<1,
\]

\[
d\Phi_q^+=\frac{\pi^{1-\epsilon}Q^{-\epsilon}}
{2\Gamma(1-\epsilon)}[x(1-x)]^{-\epsilon}\,dx.
\tag{6}
\]

The azimuthal directions have been integrated, since (4) depends only on \(x\). Put \(\rho=M/Q\), \(A=Q-M\), and \(\alpha=(1-\rho)^2/\rho\). The joint integral is

\[
J_\epsilon(M,Q)=
-\frac{\pi^{2-2\epsilon}A^{-2-2\epsilon}}
{2\epsilon\Gamma(1-2\epsilon)}I_\epsilon(\alpha),
\tag{7}
\]

\[
I_\epsilon(\alpha)=\int_0^1
[x(1-x)]^{-1-2\epsilon}[1+\alpha x(1-x)]^\epsilon
{}_2F_1\left(-\epsilon,-\epsilon;1-\epsilon;
\frac1{1+\alpha x(1-x)}\right)dx.
\tag{8}
\]

For \(-1<\operatorname{Re}\epsilon<0\) and fixed \(0<\rho<1\), the endpoint behavior is integrable. The hypergeometric endpoint value is \(\Gamma(1-\epsilon)\Gamma(1+\epsilon)\). Thus the product cycle \(\Gamma_c^+\times\Gamma_q^+\) admits this successive pushforward in a common convergence strip; separate cutoff finite parts are not used.

The factorization

\[
1+\alpha x(1-x)
=\frac{[\rho+(1-\rho)x][1-(1-\rho)x]}\rho
\]

shows that every regulated expansion coefficient in (8) is a hyperlogarithm in the linear alphabet

\[
x=0,\quad1,\quad-\frac\rho{1-\rho},\quad\frac1{1-\rho}.
\]

All pairwise collision factors reduce to \(\rho,1-\rho,1+\rho\). Endpoint subtraction is governed by the explicit gamma-function value above. This gives a constructive MPL closure statement for this two-loop cut pushforward, coefficient by coefficient in \(\epsilon\); it is not an all-loop QFT assumption. The normalized boundary \(I_\epsilon(0)\) at \(\rho=1\) is a beta/gamma product, so its expansion introduces only MPL constants. The physical prefactor \(A^{-2-2\epsilon}\) remains explicit at that degenerate boundary.

## Finite term

Keeping the endpoint value before expanding gives

\[
I_\epsilon(\alpha)=-\frac1\epsilon
+\epsilon\left[3\zeta_2+L(\alpha)\right]+O(\epsilon^2),
\]

\[
L(\alpha)=\int_0^1\frac{\log[1+\alpha x(1-x)]}{x(1-x)}dx
=-2\operatorname{Li}_2(1-\rho)-2\operatorname{Li}_2(1-1/\rho)
=\log^2\rho.
\]

The \(3\zeta_2\) contains both the beta-function expansion and the hypergeometric endpoint correction. Dropping the latter would give an incorrect constant. Therefore

\[
\boxed{J_\epsilon=
\frac{\pi^{2-2\epsilon}(Q-M)^{-2-2\epsilon}}
{2\Gamma(1-2\epsilon)}
\left[\frac1{\epsilon^2}-3\zeta_2-\log^2\frac MQ+O(\epsilon)\right].}
\tag{9}
\]

The prefactor is left unexpanded to make the normalization unambiguous. Direct evaluation of the endpoint-subtracted exact integral at \(\rho=1/4\) approaches the finite coefficient \(-6.8566142562\ldots\), consistent with (9); the convergence data are stored in the JSON. The proof of (9) uses the displayed beta expansion and dilogarithm identity, not a numerical fit.

## Physical source-coordinate boundary

The outer cut \(y^2=(y-p_2-p_3)^2=0\) has the physical collinear endpoint \(y=p_2\). There \(c=p_1+p_2\), \(q-c=p_3\), and \(\rho=u=s_{12}/q^2\). Define

\[
\tau=\frac{x}{1-x}=\frac{s}{t}
=\frac{h\cdot p_3}{(q-h)\cdot p_3},\qquad
T=\frac{u+(1-u)x}{1-(1-u)x}
=\frac{\tau+u}{1+u\tau}.
\tag{10}
\]

The physical angular interval maps to \(0<\tau<\infty\) and then \(u<T<1/u\). Reflection \(x\mapsto1-x\) becomes \(T\mapsto1/T\). This is exactly the compact longitudinal coordinate of the [reduced periodic tail](cut-relative-lift.md#compact-tail-correspondence), now realized on a concrete cut boundary involving loop momenta.

The rational longitudinal forms also have a direct invariant interpretation:

\[
\begin{aligned}
-d\log\tau+2d\log(\tau+u)
&=d\log\frac{(M-s)^2}{st},\\
-d\log\tau+2d\log(1+u\tau)
&=d\log\frac{(M-t)^2}{st},\\
d\log\tau&=d\log(s/t).
\end{aligned}
\tag{11}
\]

All differentials in (11) are longitudinal, with external invariants fixed. At \(D=4\), the \(h\)-phase measure times the inner box's rational prefactor satisfies

\[
\frac{dx}{st}=\frac{d\tau}{(Q-M)^2\tau}.
\]

Furthermore,

\[
\xi=\frac{(1-u)^2\tau}{(\tau+u)(1+u\tau)},\qquad
1-\xi=\frac{u(1+\tau)^2}{(\tau+u)(1+u\tau)}.
\]

Thus the positive cut geometry provides the familiar rational \(\tau\)-alphabet and the basic logarithmic measure. This does not equate the graph-94 coefficient with the periodic four-point NMHV source. The required fermionic state sum, anomaly projection, endpoint localization, and all-loop coefficient map remain to be constructed.

## Scope and reproduction

The result retains the actual graph numerator because it is independent of \(a,h\) on the seven cut; its factor \(N_{94}(c)/c^2\) remains outside (7). The one-cut zero-mass \(k\)-box and the outer \(y\) cycle are not evaluated here. A causal identification of the entire seven-cut cycle is needed before this product of positive-energy cycles can be used as the physical graph's complete cut. An arbitrary complex elliptic-cycle period need not be transported to it.

```sh
uv run research/antipodal-amplitude-duality/work/graph94-pushforward-box.py
```

[graph94-pushforward-box.json](graph94-pushforward-box.json) records the exact kernels, MPL alphabet, compact coordinate, and numerical endpoint-subtracted check. The script verifies the kinematic identities, independent six-dimensional angular normalization, formal coefficient identity, collision factors, and source-kernel realization.

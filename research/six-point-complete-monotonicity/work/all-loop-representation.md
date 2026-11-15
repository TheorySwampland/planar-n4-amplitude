# All-loop representation route

Status: exact normalization and kinematic deductions; an explicit obstruction to termwise OPE positivity; a useful gluon-tower resummation; no full-amplitude proof. Derived 2026-11-15 and not independently reviewed.

## Primary source

* [Basso–Sever–Vieira, arXiv:1508.03045v1](https://arxiv.org/abs/1508.03045v1), [retained author source](all-loop-representation/1508.03045v1/Short-hexagon.tex), gives the complete hexagon pentagon OPE, including the dynamical and matrix factors.
* [Drummond–Papathanasiou, arXiv:1507.08982v1](https://arxiv.org/abs/1507.08982v1), [retained author source](all-loop-representation/1507.08982v1/BSVMRKv22.tex), equations (2.3), (2.5)–(2.9), and (A.14)–(A.17), fixes the coordinate map, finite Wilson-loop ratio, and leading gluon measure used here.

The version-locked `.tex` and `.bbl` files were obtained from the corresponding arXiv source endpoints on 2026-11-15. The source conventions are translated explicitly below. The separate [insertion route](all-loop-representation/insertion.md) records the Lagrangian-insertion and negative-geometry alternative.

## Exact normalization

Let $\mathcal W$ be the OPE ratio of the hexagonal Wilson loop times its middle square to its two pentagons. It satisfies

$$
R_6=\log\mathcal W-\log\mathcal W_{\rm BDS},\qquad
\log\mathcal W_{\rm BDS}=\frac{\Gamma_{\rm cusp}}4 B,
$$

where

$$
\begin{aligned}
B={}&\operatorname{Li}_2(v)-\operatorname{Li}_2(1-u)-\operatorname{Li}_2(1-w)
+\log^2(1-v)-\log u\log w\\
&-\log(u/w)\log(1-v)+\zeta_2.
\end{aligned}
$$

The source coupling is $g^2=a/2$, and its cusp convention is $\Gamma_{\rm cusp}=\gamma_K/2$. Introduce

$$
T=e^{-\tau},\quad S=e^\sigma,\quad
D=1+S^2+T^2+2ST\cos\phi,
$$

with

$$
u=\frac{S^2}{(1+T^2)D},\qquad
v=\frac{T^2}{1+T^2},\qquad w=\frac1D.
$$

The dilogarithm identity $\operatorname{Li}_2(v)+\operatorname{Li}_2(1-v)=\zeta_2-\log v\log(1-v)$ gives

$$
\begin{aligned}
B+Y
&=2\zeta_2+\frac12\log^2\frac{u}{w(1-v)}
+\frac12\log^2\frac{v}{1-v}\\
&=2(\zeta_2+\sigma^2+\tau^2).
\end{aligned}
$$

Therefore the exact finite ratio in the research problem is

$$
\boxed{\mathcal E
=\mathcal W\exp\!\left[-\frac{\gamma_K(a)}4
(\tau^2+\sigma^2+\zeta_2)\right].}
$$

No cosmic factor or unspecified coupling constant enters this conversion. In particular, positivity statements about $\mathcal W$ alone do not address the specified target.

## Positive-twistor continuation

Inverting the map gives

$$
T^2=\frac{v}{1-v},\qquad
S^2=\frac{u}{w(1-v)},\qquad
\cos\phi=\frac{1-u-v-w}{2\sqrt{uvw}}=:C.
$$

On $P$, $C>1$. Thus this domain is reached by an imaginary angle, say $\phi=i\eta$ with $\eta=\operatorname{arcosh}C>0$, rather than a real OPE angle. The coordinate derivatives are

$$
\partial_u=\frac1{2u}\partial_\sigma
-\frac{1+u-v-w}{2u\sqrt\Delta}\partial_\eta,
$$

$$
\partial_w=-\frac1{2w}\partial_\sigma
-\frac{1-u-v+w}{2w\sqrt\Delta}\partial_\eta,
$$

$$
\partial_v=-\frac1{2v(1-v)}\partial_\tau
+\frac1{2(1-v)}\partial_\sigma
-\frac{1-u+v-w}{2v\sqrt\Delta}\partial_\eta.
$$

These operators act on the full normalized ratio. They mix Euclidean time, Fourier momentum, and imaginary angular charge. Derivative signs in $\tau$ by themselves are insufficient.

The angular quantity $C$ itself is CM on the simplex $u+v+w<1$. Indeed, for a multi-index $\alpha$, its signed derivative is the positive prefactor

$$
\frac12\prod_{x\in\{u,v,w\}}
(1/2)_{\alpha_x}x^{-1/2-\alpha_x}
$$

times

$$
1-\sum_{\alpha_x=0}x
+\sum_{\alpha_x>0}\frac{x}{2\alpha_x-1}>0.
$$

For integral helicity $m$, the paired angular factor $\cosh(m\eta)=T_m(C)$ is also CM on $P$: the Chebyshev polynomial $T_m$ and all of its derivatives are nonnegative on $[1,\infty)$, and the chain rule preserves the signed derivative signs. This observation isolates propagation and the Fourier factor as genuine additional obstacles.

## Explicit failure of termwise CM

The spectral OPE schematically has terms $e^{-E\tau+ip\sigma+im\phi}$ multiplied by pentagon measures. Consider just the helicity-paired, zero-momentum, classical-dispersion gluon kernel with $E=|m|=1$:

$$
K=e^{-\tau}\cosh\eta
=\frac{1-u-v-w}{2\sqrt{uw}\sqrt{1-v}}.
$$

It is positive on $P$, but

$$
\boxed{\partial_v^2K
=-\frac{1-v+3u+3w}{8\sqrt{uw}(1-v)^{5/2}}<0.}
$$

Thus it fails even the second derivative CM condition. This is an obstruction to a termwise proof from the standard spectral kernels, not a counterexample to the amplitude: the rapidity integration, state sum, and finite normalization can cancel such failures.

The finite conversion factor also cannot be handled independently by the CM closure theorem. If $A=\tau^2+\sigma^2+\zeta_2$, then $\partial_uA=\sigma/u$, which is positive on part of $P$ and negative on another part. At negative formal coupling, the first coefficient of the conversion factor is $A$, so that factor is not coefficientwise CM on all of $P$.

## Resummation before differentiation

There is a concrete way to remove one of the OPE sign and convergence obstacles. Denote the real rapidity by $p$ in this paragraph. The leading gluon-bound-state measure is

$$
\mu_m(p)=(-1)^m g^2
\frac{\Gamma(m/2+ip)\Gamma(m/2-ip)}
{\Gamma(m)(p^2+m^2/4)}+O(g^4),
\quad E_m=m+O(g^2),\quad p_m=2p+O(g^2).
$$

The factor $(-1)^m$ already prevents a uniformly positive measure at fixed loop order. Define its positive rapidity transform

$$
H_m(\sigma)=\int_{\mathbb R}\frac{dp}{2\pi}
\frac{\Gamma(m/2+ip)\Gamma(m/2-ip)}
{\Gamma(m)(p^2+m^2/4)}e^{2ip\sigma}.
$$

The beta integral and the Fourier transform of $e^{-m|s|}$ give the exact formula

$$
H_m(\sigma)=\frac2m\int_{\mathbb R}ds\,
\left[\frac{e^{-|s|}}{2\cosh(\sigma+s)}\right]^m>0.
$$

Writing $q(s)=e^{-|s|}/[2\cosh(\sigma+s)]$, summing both helicities and all bound-state lengths yields

$$
\begin{aligned}
[g^2]\mathcal W_{\rm one\ gluon\ tower}
&=\sum_{m\ge1}(-1)^mT^m2\cosh(m\eta)H_m(\sigma)\\
&=-2\int_{\mathbb R}ds\,
\log\bigl(1+2TCq(s)+T^2q(s)^2\bigr).
\end{aligned}
$$

The equality first follows where the series converges absolutely, and then gives its real analytic continuation for positive $T,C$. The continued integral has a real positive logarithm. It is a formula for this specified state sector; it is not asserted to equal the full Wilson loop or full amplitude coefficient.

The tower itself does not converge absolutely on all of $P$. Since $q$ reaches its maximum $1/(2\cosh\sigma)$ at $s=0$,

$$
\lim_{m\to\infty}H_m(\sigma)^{1/m}
=\frac1{2\cosh\sigma}.
$$

Hence its terms grow exponentially when $Te^\eta>2\cosh\sigma$. At the legitimate interior point $u=v=w=1/10$,

$$
\frac{Te^\eta}{2\cosh\sigma}
=\frac{35+9\sqrt{15}}{19}>1.
$$

A full-amplitude argument therefore needs a resummed or analytically continued representation before interchanging arbitrarily many coordinate derivatives with a spectral sum. The logarithmic integral above exhibits a specific reorganization that removes the alternating helicity signs, but its coordinate dependence is still not manifestly CM.

## Insertion alternative and next mechanism

The [insertion calculation](all-loop-representation/insertion.md) gives the precise sufficient object

$$
\mathcal K=a\partial_a\log\mathcal E
=\lim_{\epsilon\to0}\left[
\int\frac{d^{4-2\epsilon}x_0}{i\pi^{2-\epsilon}}F_6
-a\partial_a\log W_{6,\rm BDS}\right]
-\frac{a\gamma_K'(a)}8Y.
$$

If the signed coefficient of $a^L$ in $\mathcal K$ has all CM derivatives, then the signed logarithmic coefficient equals it divided by $L$; formal Bell-polynomial closure then proves the amplitude claim. The integral and subtraction must be combined before taking the finite limit. The insertion note also records why keeping the six adjacent invariants fixed leaves only two independent physical directions and therefore cannot eliminate subtraction derivatives for all three cross ratios.

The subsequent [three-loop origin calculation](three-loop-mixed.md) refutes this signed-CM condition on $\mathcal K$ for the actual amplitude: it equals $L$ times the corresponding signed logarithmic coefficient, and $h_3$ has a wrong mixed-derivative sign. A viable insertion route must instead control the coefficients of $a\partial_a\mathcal E=\mathcal E\mathcal K$, retaining the compensating products. The exact normalization and the other obstructions in this note remain valid.

Two concrete mechanisms remain worth pursuing:

* Generalize the explicit helicity resummation to interacting species and descendants, then combine the full state sum with the displayed Gaussian normalization before testing the actual amplitude coefficients. Requiring CM of the resulting logarithmic coefficients would contradict the three-loop result. A termwise positive OPE measure is also insufficient, as the explicit second-derivative calculation shows.
* Transfer the insertion note's tree-graph sign reorganization from indicator functions to canonical forms and a finite subtracted integration formula, while retaining the lower-loop products in $\mathcal E\mathcal K$. At present the canonical-form valuation, physical contour, subtraction, and derivative compensation are genuine missing steps.

Neither route currently yields an all-loop induction or counterexample. The coordinate and subtraction obstructions are explicit enough to constrain further work without treating a boundary model as the full amplitude.

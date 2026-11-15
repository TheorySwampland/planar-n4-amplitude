# NLL dispersion closure

The two-loop flux-tube energy and the one-loop momentum admit rational hyperlogarithmic integral operators on the same divisor arrangement as the Born evolution. In particular, the two-loop energy insertion increases iterated length by at most three and introduces no new letter. This proves the dispersion-insertion part of first-power all-NLL MPL closure, with the physical fermion contact retained; corrected source densities and additional channels must be treated separately.

The one-loop operator, Born seed, and divisor argument are established in [ope-leading-log-closure.md](ope-leading-log-closure.md). The independently sourced two-loop spectrum is recorded in [flux-nll-dispersion.md](flux-nll-dispersion.md), from [Basso, arXiv:1010.5237v2, §4.2](https://arxiv.org/html/1010.5237v2).

## Scalar energy operator

Use \(u=(1+e^{2\sigma})^{-1}\), \(b=1-u\), and the gauge

\[
f(\sigma)=\operatorname{sech}\sigma\,h(u).
\]

The known one-loop operator \(\mathcal L\) has spectral eigenvalue \(\gamma_{0,1/2}(r)/4\) before this gauge transformation. Define \(\mathcal M\) to have eigenvalue \(\gamma_{1,1/2}(r)/4\). Set

\[
\Lambda(u,x)=\log\frac{x(1-u)}{u(1-x)}.
\]

Then the exact operator is

\[
\boxed{
\begin{aligned}
\mathcal Mh(u)={}&\frac14\int_0^u
\frac{\Lambda(u,x)^2h(x)}{u-x}\,dx
+\frac14\int_u^1
\frac{\Lambda(u,x)^2h(x)}{x-u}\,dx\\
&-\frac{\pi^2}{3}\mathcal Lh(u)-3\zeta_3h(u).
\end{aligned}}
\tag{1}
\]

No coincident-point subtraction is required in the first line: \(\Lambda(u,x)=O(x-u)\), so each integrand vanishes linearly at \(x=u\). The formula first applies to the physical scalar seed orbit, whose endpoint behavior is at most logarithmic after removing its gauge. Rational hyperlogarithmic representations with apparent endpoint poles are interpreted as combined expressions, or by analytic regularization followed by the physical limit.

To derive (1), use

\[
-\psi_2(s+ir)-\psi_2(s-ir)
=\int_0^1\frac{z^{s-1}\log^2z}{1-z}
\bigl(z^{ir}+z^{-ir}\bigr)\,dz
\]

and

\[
\gamma_{1,s}=-\frac{\pi^2}{3}\gamma_{0,s}
-\psi_2(s+ir)-\psi_2(s-ir)-12\zeta_3.
\]

For \(s=\tfrac12\), the integral part of \(\mathcal M\) before the gauge transformation is

\[
\frac14\int_0^1\frac{z^{-1/2}\log^2z}{1-z}
\left[f\left(\sigma+\tfrac12\log z\right)
+f\left(\sigma-\tfrac12\log z\right)\right]dz.
\tag{2}
\]

Writing \(A=b/u\), the first shifted term uses \(x=1/(1+Az)\), and the second uses \(x=z/(z+A)\). After dividing by \(\operatorname{sech}\sigma\), the respective rational measures become \(dx/(x-u)\) on \((u,1)\) and \(dx/(u-x)\) on \((0,u)\). Their logarithms satisfy \(\log z=-\Lambda(u,x)\) and \(\log z=\Lambda(u,x)\), respectively. This proves the normalization in (1).

## Divisor and length

On the bilocal scalar seed, retain the existing alphabet

\[
\mathcal A_5=\{u_1,u_2,1-u_1,1-u_2,1-u_1-u_2\}.
\]

When \(\mathcal M_1\) acts, the input hyperlogarithms in the integration variable have letters \(0,1,1-u_2\). The rational kernel adds \(u_1\). The logarithm \(\Lambda(u_1,x)\) adds only \(x,1-x,u_1,1-u_1\), already in this arrangement or its parameter field. Pair differences and endpoint values therefore factor in \(\mathcal A_5\), just as for \(\mathcal L_1\). Partial fractions and integration by parts for higher rational poles complete the hyperlogarithmic integration. The same holds for the second variable.

The first line of (1) multiplies by a length-two logarithm and integrates once against a rational kernel. Thus

\[
\operatorname{len}(\mathcal Mh)\le\operatorname{len}(h)+3.
\tag{3}
\]

The \(\pi^2\mathcal L\) and \(\zeta_3\) terms have maximal iterated lengths at most \(\operatorname{len}(h)+1\) and \(\operatorname{len}(h)\), respectively, while preserving uniform total weight when constants are counted.

If \(h_0(u_1,u_2)\) is the established scalar Born seed of length at most one, the energy-insertion NLL moment is exactly

\[
D_{k-1}^{\phi}(\sigma)=4ub
\left[(\mathcal L_1+\mathcal L_2)^{k-1}
(\mathcal M_1+\mathcal M_2)h_0\right]_{u_1=u_2=u},
\qquad k\ge1.
\tag{4}
\]

The operators commute before the gauge and hence after it, since they are spectral multipliers. Equation (4) has length at most \(1+(k-1)+3=k+3\). Diagonal restriction produces only \(u,1-u,1-2u\), with the same removable-divisor interpretation as for the Born moments.

## Localized pair operator

For \(A=e^{2\sigma}\), let \(\mathcal J_s\) denote the established localized-pair one-loop operator with eigenvalue \(\gamma_{0,s}(r)/2\) on \(e^{4ir\sigma}\). The operator with eigenvalue \(\gamma_{1,s}(r)/2\) is

\[
\boxed{
\begin{aligned}
\mathcal K_sP(A)={}&4\int_0^1
\frac{z^{2s-1}\log^2z}{1-z^2}
\left[P(Az)+P(A/z)\right]dz\\
&-\frac{\pi^2}{3}\mathcal J_sP(A)-6\zeta_3P(A).
\end{aligned}}
\tag{5}
\]

The substitution \(z=\sqrt y\) in the polygamma integral proves (5), including the factor four. For the large fermion \(s=1\) and gluon \(s=\tfrac32\), the exponents \(2s-1\) are integers, so the kernel is rational times \(\log^2z\).

The two shift summands are integrated separately. Their poles are respectively \(0,\pm1,\pm1/A\) and \(0,\pm1,\pm A\). The extra \(\log z\) adds only the existing pole at zero. Thus (5) preserves rational-prefactor HPLs on \(\{A,1-A,1+A\}\) and increases length by at most three. Hence

\[
D_{k-1}^{a}=\mathcal J_{s_a}^{k-1}\mathcal K_{s_a}P_a,
\qquad
\operatorname{len}(D_{k-1}^{a})\le k+3,
\quad a=\psi,F.
\tag{6}
\]

The physical fermion Born seed differs from its finite-part form by \(2\log A\). Equation (5) retains the correct two-loop-energy action on this contact:

\[
\mathcal K_1(2\log A)=-8\zeta_3\log A,
\qquad
\mathcal J_1\log A=0.
\tag{7}
\]

Therefore this specific contact contributes only to \(D_0\), and has length one rather than the maximal length four. It introduces no additional letter. This observation does not fix contact terms in an independently corrected source density.

## Scalar momentum operator

For completeness, the multiplier \(p_{1,\phi}(r)=-2\pi\tanh(\pi r)\) also has a rational kernel in the same gauge:

\[
\boxed{
\begin{aligned}
\mathcal Ph(u)=2i\Bigg[&\log\frac{u}{1-u}\,h(u)
+\int_0^u\frac{h(x)-h(u)}{u-x}\,dx\\
&-\int_u^1\frac{h(x)-h(u)}{x-u}\,dx\Bigg].
\end{aligned}}
\tag{8}
\]

The sine-integral representation of the digamma difference and the same two variable changes prove (8). A common cutoff in the original translation variable gives the finite local term \(\log(u/(1-u))h(u)\). In particular, \(\mathcal P1=2i\log(u/(1-u))=-4i\sigma\), agreeing with the Fourier transform of the derivative of the scalar Born factor.

This operator increases length by at most one and preserves \(\mathcal A_5\). The scalar pair momentum insertion, including its explicit factor \(i\sigma\), is

\[
C_{k,\mathrm{mom}}^{\phi}
=4ub\,i\sigma
\left[(\mathcal L_1+\mathcal L_2)^k
(\mathcal P_1+\mathcal P_2)h_0\right]_{u_1=u_2=u},
\]

of length at most \(1+k+1+1=k+3\).

## Localized momentum insertion

The Born-density derivative identity \(P_{1,a}\rho_{0,a}=2\partial_r\rho_{0,a}\), derived in [flux-nll-dispersion.md](flux-nll-dispersion.md), reduces the localized momentum insertion to one additional spectral multiplier. Define \(\mathcal R_s\) to have eigenvalue

\[
\partial_rH_{0,s}(r)=\frac12\gamma_{0,s}'(r)
=i[\psi_1(s+ir)-\psi_1(s-ir)]
\]

on \(e^{4ir\sigma}\). The trigamma sine integral gives

\[
\boxed{
\mathcal R_sP(A)=4i\int_0^1
\frac{z^{2s-1}\log z}{1-z^2}
[P(A/z)-P(Az)]\,dz.}
\tag{9}
\]

It has the same separate summand pole sets as (5), and adds at most two in length. For \(k\ge1\), integration by parts in the rapidity integral yields

\[
\boxed{C_{k,\mathrm{mom}}^a
=8\sigma^2\mathcal J_{s_a}^kP_a
-2ik\sigma\mathcal R_{s_a}\mathcal J_{s_a}^{k-1}P_a,}
\qquad a=\psi,F.
\tag{10}
\]

At \(k=0\), only the first term is present. The first term has length at most \(2+k+1=k+3\); the second has length at most \(1+2+(k-1)+1=k+3\). Thus the localized momentum insertion has the required length bound and the same three-letter alphabet.

For the fermion, (10) must use the physical boundary-value contour consistently. Integration by parts on that continuous contour has no endpoint at \(r=0\). If one instead splits the answer into a finite-part integral and distributions at zero, the associated differentiated contact must accompany the integral; it is not legitimate to retain only the finite part. Such local distributions give polynomial coordinate terms and cannot introduce an extra alphabet letter. The physical Born contact \(2\log A\) and its derivatives have the required low polynomial degree; this statement does not constrain contact terms in the independent source correction \(\rho_1\).

The formulas establish closure and the \(k+3\) length bound for all energy and momentum corrections applied to the three Born channels. They do not prove cancellation of the possible \(1-2u\) letter or the all-NLL antipodal equality.

# Uniform weight of the fixed-rung moment

Research date: 2026-11-15. Every normalized weighted coefficient

\[
\boxed{\sqrt\Delta\,[s^pt^q]\mathcal J_W(s,t)}
\]

is a pure algebraic multiple polylogarithm of weight $p+q+5$. The proof extends the three simple-pole integrations for the unweighted joint family. The rung supplies two extra weights and one additional linear integration letter; it does not change the quadratic denominator or the conic used in the last integration. This statement does not identify the final algebraic alphabet with the nine hexagon letters, prove membership in the supplied function algebra, or determine the amplitude's primitive image. The new derivation awaits independent review.

## Exact reduced integral

Use the same variables and normalization as the [joint reduction](../joint-mellin/assessment.md): $x=\alpha_3$, $y=\alpha_5$, $\alpha_4=1$. The weight $W(1/x,1/y)$ is independent of the three parameters integrated in that reduction, so it passes through unchanged. Consequently

\[
\mathcal J_W(s,t)=\gamma(s,t)
\int_{x,y>0}\int_0^1
\frac{W(1/x,1/y)\exp(sL_1+tL_2)}
{(x+1+y)(p_1x+p_0)}\,dx\,dy\,d\eta,
\]

\[
\gamma(s,t)=\frac{\Gamma(1-s)}{\Gamma(1+t)\Gamma(1-s-t)},
\quad L_1=\log x-\log(1+x+y)-\log\eta,
\quad L_2=\log x-\log y,
\]

\[
a=w+(1-w)\eta,\qquad
p_1=ay+\eta v,\qquad p_0=\eta u(y+v).
\tag{1}
\]

The physical weighted Mellin strip justifies extracting any fixed coefficient under the integral. Its endpoint estimates allow the finite logarithmic powers in (1). The unchanged gamma prefactor has

\[
\log\gamma(s,t)=\sum_{n\ge2}\frac{\zeta_n}{n}
\left[s^n-(-t)^n-(s+t)^n\right].
\tag{2}
\]

Every coefficient of degree $d$ in $\gamma$ therefore has weight $d$. In particular no rational parameter factor with a nonuniform weight expansion occurs in this reduced normalization.

## Rung alphabet

The exact first-rung formula gives

\[
\begin{aligned}
W(1/x,1/y)={}&
\log(1+1/x)\log(1+1/y)+\zeta_2\\
&-\operatorname{Li}_2\!\left(\frac{x}{1+x}\right)
-\operatorname{Li}_2\!\left(\frac{y}{1+y}\right)
+\operatorname{Li}_2\!\left(\frac{xy}{(1+x)(1+y)}\right).
\end{aligned}
\tag{3}
\]

It is pure of weight two. As a hyperlogarithm in $x$, its only letters are $0,-1,-1-y$. For example,

\[
\partial_xW(1/x,1/y)
=-\frac1{x(1+x)}\log\frac{1+x+y}{y},
\tag{4}
\]

and its value at $x=\infty$ is zero. The $x$-independent terms in (3) are pure weight-two functions of $y$ with letters $0,-1$. Equation (4), or the displayed dilogarithms directly, gives the claimed pure hyperlogarithm representation without a rational prefactor.

At total Mellin degree $m$, the insertion $W L_1^pL_2^q$ is consequently pure of weight $m+2$ in this algebra. Products are understood through the ordinary shuffle product.

## First integration

Define

\[
R=p_0-(1+y)p_1
=-ay^2+[\eta(u-v)-a]y+\eta v(u-1).
\]

Exactly as in the unweighted proof,

\[
\frac1{(x+1+y)(p_1x+p_0)}
=\frac1R\left[\frac1{x+1+y}-\frac1{x+p_0/p_1}\right].
\tag{5}
\]

Both terms are integrations against a simple pole. After integration in $x$, their convergent sum has the form

\[
\frac{H_{m+3}(y,\eta)}{R(y,\eta)},
\tag{6}
\]

with $H_{m+3}$ pure of weight $m+3$. Endpoint regularization of the separated terms is taken before their sum; the original convergent integral fixes the result. Such regularized hyperlogarithm evaluation preserves weight.

The old $x$ letters were $0,-1-y,-p_0/p_1$. The rung adds only $-1$. Pairwise differences and endpoint coefficients therefore add the single new $y$ polynomial

\[
\boxed{Q_1=p_0-p_1=(\eta u-a)y+\eta v(u-1).}
\tag{7}
\]

The remaining $y$ polynomials are the old list

\[
y,\quad 1+y,\quad y+v,\quad ay+\eta v,\quad R.
\]

All are linear in $y$ except $R$. Letters independent of $y$, including leading coefficients, enter as weight-one constants and do not add a rational integration prefactor. The additional letter $Q_1$ is linear; no second quadratic denominator or new integration curve is introduced.

## Second and third integration

The discriminant of $R$ remains

\[
D(\eta)=\Delta\eta^2+2w(\epsilon+2uv)\eta+w^2,
\qquad \epsilon=1-u-v-w.
\tag{8}
\]

Over the field adjoining $\sqrt D$, every $y$ letter in (6)–(7) is algebraic, while partial fractions of $R^{-1}$ have residues $\pm1/\sqrt D$. The $y$ integration therefore gives

\[
\frac{H_{m+4}(\eta,\sqrt D)}{\sqrt D},
\tag{9}
\]

where the numerator is pure of weight $m+4$. The extra letter changes its alphabet, not this weight count or prefactor.

Put $B=\epsilon+2uv$ and use the same rational parametrization of the conic as in the [unweighted purity proof](../joint-mellin/purity.md):

\[
\tau=\frac{\sqrt D-w}{\eta},\qquad
\eta=\frac{2w(B-\tau)}{\tau^2-\Delta},
\qquad \sqrt D=w+\eta\tau.
\]

All letters in (9), including those descended from $Q_1$, become rational functions of $\tau$ over an algebraic kinematic field. Moreover

\[
\boxed{
\sqrt\Delta\,\frac{d\eta}{\sqrt D}
=-d\log\frac{\tau-\sqrt\Delta}{\tau+\sqrt\Delta}.
}
\tag{10}
\]

Factoring the finite set of rational letters over an algebraic extension makes the last step an ordinary hyperlogarithm integration against a dlog. It adds exactly one weight. Thus multiplication by $\sqrt\Delta$ produces pure weight $m+5$, with no other rational kinematic prefactor. Combining (2) with every lower insertion degree preserves the same total weight.

The argument holds at generic kinematics where the factorizations are nonsingular. The original convergent positive-parameter integral gives the analytic continuation across removable coincidences. Each fixed coefficient and its external differential therefore have the stated pure-weight representation locally, and the identity extends on the physical branch.

## Consequence for the fit

The exact [restricted basis failures](identification.md) do not show that the fixed-rung family has mixed transcendental weights. Uniform weight is now established independently of those finite ansätze. The unresolved issues are the actual algebraic alphabet, its reduction to a first-entry hexagon class if possible, and membership in the supplied functions with their product extension.

The new linear letter $Q_1$ is an intermediate integration letter. Its presence alone does not establish a new physical singularity or an additional final alphabet letter. Pairwise resultant lists can contain artifacts even in the unweighted family. Conversely, purity over an algebraic alphabet does not establish a nine-letter alphabet or completeness of the current 80-column fit.

A successful fit still needs physical branch matching, and a failure would exclude only that specific generated space. No degree-seven primitive image or amplitude decomposition follows from the purity theorem alone.

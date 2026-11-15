# Recursive integration of the longitudinal symbol

The rationalized source can be integrated recursively at maximal-symbol level if its longitudinal kernels reduce to simple poles and its endpoints are regulated consistently. The formula below lowers the weight of the coefficient function at every recursion step. It is an integration prescription for a known source, not a proof that the periodic equation equals the physical amplitude discontinuity.

## Assumption

Let \(t\) be a longitudinal coordinate and \(q\) denote the independent external parameters, including any retained regulators. Assume on a simply connected germ that

\[
I_c[F](q)=\int_{a(q)}^{b(q)}\frac{dt}{t-c(q)}F(t,q)
\]

is defined with finite endpoints and no pole on the contour. Assume \(F\) is a pure weight-\(n\) MPL whose full differential can be written

\[
dF=\sum_jG_j\,d\log\ell_j,
\qquad
\ell_j=\kappa_j(q)\prod_r(t-\alpha_{jr}(q))^{m_{jr}}.
\]

The roots \(\alpha_{jr}\) may be algebraic in \(q\). Work on a fixed branch and impose multiplicative letter identities. The integral's simple-pole kernel has constant unit residue; external rational prefactors are held outside this operation. A general source kernel requires partial fractions first. Higher-order poles require integration by parts and are not covered by the formula as stated.

## Differential recursion

With \(d_q\) denoting the external-parameter differential, direct differentiation gives

\[
\begin{aligned}
d_qI_c[F]={}&F(b,q)d\log(b-c)-F(a,q)d\log(a-c)\\
&+\sum_j I_c[G_j]d\log\kappa_j\\
&+\sum_{j,r}m_{jr}\bigl(I_c[G_j]-I_{\alpha_{jr}}[G_j]\bigr)
d\log(c-\alpha_{jr}).
\end{aligned}
\tag{1}
\]

A pair with \(c\equiv\alpha_{jr}\) contributes zero to the last sum and should be omitted, rather than evaluated as an undefined \(\log0\). This statement concerns identical functions of the parameters; a locus where distinct functions coincide must instead be reached as a regular limit of the full expression.

To prove (1), differentiate the integrand and use

\[
d_q\frac1{t-c}=\frac{dc}{(t-c)^2},\qquad
\partial_tF=\sum_{j,r}\frac{m_{jr}G_j}{t-\alpha_{jr}},
\]

\[
d_qF=\sum_jG_j\left(d\log\kappa_j-
\sum_r\frac{m_{jr}d\alpha_{jr}}{t-\alpha_{jr}}\right).
\]

Integration by parts on the \((t-c)^{-2}\) term produces the two displayed boundary terms and the remaining integral

\[
\sum_{j,r}m_{jr}(dc-d\alpha_{jr})
\int_a^b\frac{G_j\,dt}{(t-c)(t-\alpha_{jr})}.
\]

Partial fractions give (1). When \(c\equiv\alpha_{jr}\), its coefficient differential is identically zero before partial fractions, which establishes the special rule above.

## Symbol recursion

Write \(\mathcal I_c\) for the length-\(n+1\) symbol of \(I_c\). Equation (1) gives

\[
\begin{aligned}
\mathcal I_c[F]={}&\mathcal S_n(F(b))\otimes[b-c]
-\mathcal S_n(F(a))\otimes[a-c]\\
&+\sum_j\mathcal I_c[G_j]\otimes[\kappa_j]\\
&+\sum_{j,r}m_{jr}
\bigl(\mathcal I_c[G_j]-\mathcal I_{\alpha_{jr}}[G_j]\bigr)
\otimes[c-\alpha_{jr}].
\end{aligned}
\tag{2}
\]

The base case is

\[
\mathcal I_c[1]=\left[\frac{b-c}{a-c}\right].
\]

Boundary values are taken before their symbols, using regular pullback or a specified regularized limit. Each recursive integral has a coefficient of weight one less. A positive-weight constant multiplying a lower-length coefficient cannot contribute to the maximal length after one more logarithmic integration, so a function-level zeta completion is not required for this top-symbol recursion. This does not remove unknown rational weight-zero normalizations.

For example, for \(F(t)=\log(t+v)\), \(c=-u\), \(a=0\), and \(b=1\), formula (1) gives

\[
\begin{aligned}
d\int_0^1\frac{\log(t+v)}{t+u}\,dt={}&
\log(1+v)d\log(1+u)-\log v\,d\log u\\
&+\left[\log\frac{1+u}{u}-\log\frac{1+v}{v}\right]d\log(v-u).
\end{aligned}
\]

The apparent singularity at \(u=v>0\) is removable after combining the terms; setting \(\log(v-u)\) to zero in isolation would be incorrect.

## Logarithmic physical kernel

All five projected kernels now available for this source satisfy the simple-pole assumption after conic rationalization. Write \(s=v+w=1-u\), use the coordinate \(x\) of [collinear-root.md](collinear-root.md), and set

\[
R(x)=\frac{(x+1)(x+u)}{(vx-uw)(vx-w)}.
\]

The [rational kernels](qbar-source.md) and [triangle kernels](qbar-triangle.md) obey

\[
\begin{aligned}
K_1^+d\tau&=\frac{-d_x\log\tau+2d_x\log(\tau+u)}{sv},\\
K_2^+d\tau&=-\frac{d_x\log\tau}{vw},\\
K_4^+d\tau&=\frac{-d_x\log\tau+2d_x\log(1+u\tau)}{sw},\\
K_{S_1}d\tau&=-\frac{d_x\log\tau}{sw},\\
K_{S_2}d\tau&=\frac{d_x\log R(x)}{vw}.
\end{aligned}
\tag{3}
\]

Here \(d_x\) means the longitudinal differential only; external rational factors remain outside the integral. The first four relations follow by elementary partial fractions in \(\tau\). For the last, differentiate the rational parametrization:

\[
\frac{d\tau}{dx}=\frac{s^2(vx^2+uw)}{(w-vx)^2(x+u)^2},\qquad
\mathrm{rad}=\frac{s(vx^2+uw)}{(w-vx)(x+u)}.
\]

The shared quadratic numerator cancels from \(d\tau/\mathrm{rad}\). Substitution into \(K_{S_2}\) gives exactly

\[
\frac{K_{S_2}d\tau}{dx}=
\frac1{vw}\left(\frac1{x+1}+\frac1{x+u}
-\frac v{vx-uw}-\frac v{vx-w}\right),
\]

which proves (3). In particular, the triangle kernel introduces no extra branch pole in this coordinate. The logarithmic arguments \(\tau+u\) and \(1+u\tau\) factor into the rational source-alphabet polynomials already recorded; their quadratic zeros can be treated in the same algebraic extension as the coefficient alphabet.

## Application to the periodic source

The [normal-cone calculation](qbar-longitudinal-alphabet.md) supplies the weight-four coefficient tensors on a rational longitudinal curve. Quadratic factors can be split over an algebraic extension, and their conjugate contributions can be combined after applying (2). Equation (3) supplies the required logarithmic kernels. Their external rational prefactors cannot be treated as constant coefficients under the external differential; integrate each pure term first and multiply the prefactor afterwards.

The physical interval has moving endpoints \(x_0=uw/v\), \(x_1=w/v\). Use a common finite cutoff such as \([x_0+\delta,x_1-\delta]\), retain \(\epsilon\) and \(\delta\) as symbol letters, and combine all physical source terms before taking finite parts. Formula (2) includes the derivatives of these moving endpoints.

Two distinct issues remain. First, the triangle and cyclic even coefficients must be assembled with the correct prefactor convention and integrated by an implementation of the recursion. Second, integrating the fixed-longitudinal normal-cone expansion need not reproduce the transverse residue of the full regulated integral: endpoint regions can be nonuniform in \(\epsilon\). Establishing that exchange of limits, or adding its endpoint contribution, is part of the physical calculation. A cancellation of cutoff words inside the leading approximation alone would not prove it.

No complete weight-five source integration has been performed in this batch. Equations (1) and (2) give an explicit algorithmic target and specify where additional physical endpoint information enters.

The [highest regulator logarithm](qbar-leading-integral.md) has now been integrated and has zero maximal-symbol endpoint limit. An implementation of the linear-letter recursion, including complete single-logarithm even pieces and the Gram-free second-triangle remainder, is recorded in [qbar-linear-integration.md](qbar-linear-integration.md). The remaining conic function and physical endpoint matching are still required for the full source.

# All-order normalized bilinear Mellin family

This note derives a positive resolvent in s² and all three coefficient inequalities needed to extend the combined Mellin density argument to every even order. It uses the defining integral directly; it does not extrapolate the second-moment variance proof.

## Definition and theorem

For z≥0 define

\[
n_s(z)=\frac1{\Gamma(1+s)\Gamma(1-s)}
\int_{X,Y>0}(X/Y)^s e^{-X-Y-zXY}\,dX\,dY,
\qquad n_{2r}(z)=[s^{2r}]n_s(z).
\]

The integral is analytic for |Re s|<1 and even under s↔−s. For every r≥0 and z≥0,

\[
\boxed{n_{2r}(z)\ge0,\qquad n_{2r}(z)+z n_{2r}'(z)\ge0.}
\]

For every r≥1,

\[
\boxed{n_{2r}'(z)\le n_{2r-2}(z).}
\]

A stronger constructive statement is

\[
n_{2r}(z)=n_0(z)\mathcal K^r1(z),
\qquad 0\le\mathcal K^r1(z)\le\frac{z^r}{r!},
\]

where the positive Volterra operator K is given below.

## Differential equation from the defining integral

Integrating Y first gives

\[
n_s(z)=\frac1{\Gamma(1+s)}\int_0^\infty
x^s(1+zx)^{s-1}e^{-x}\,dx.
\]

The differential equation follows immediately from the exact integrand identity

\[
\begin{aligned}
&[z^2\partial_z^2+(1+3z)\partial_z+1-s^2]
\{x^s(1+zx)^{s-1}e^{-x}\}\\
&\hspace{1cm}=-(s-1)\partial_x
\{x^{s+1}(1+zx)^{s-2}e^{-x}\}.
\end{aligned}
\]

Both endpoint terms vanish for Re s>−1. This is the shortest direct proof and requires no special-function identity. The following equivalent confluent-hypergeometric formulation records the closed function behind the same equation.

For z>0, put p=1/z and define U by its integral, rather than invoking an external special-function identity:

\[
U(a,b,p)=\frac1{\Gamma(a)}\int_0^\infty
 e^{-pt}t^{a-1}(1+t)^{b-a-1}\,dt.
\]

Then

\[
n_s(z)=z^{-1-s}U(1+s,1+2s,1/z).
\]

The differential equation

\[
pU_{pp}+(b-p)U_p-aU=0
\]

follows by integrating the total derivative of e^(−pt)t^a(1+t)^(b−a). Its boundary terms vanish for p>0 and Re a>0. Substituting a=1+s, b=1+2s, p=1/z yields the exact equation

\[
\boxed{z^2 n_s''+(3z+1)n_s'+(1-s^2)n_s=0.}
\]

Thus the differential equation is derived from the original normalized moment, with no matching assumption.

## Regular endpoint and uniformity

For every closed Mellin disk |s|≤δ<1, the original two-variable integral and any fixed finite number of z derivatives are dominated at z≥0 by their integrable values with z=0 and absolute Mellin exponents ±δ. In particular,

\[
n_s(0)=1,\qquad n_s'(0)=-(1-s^2),
\]

and uniformly on that disk,

\[
n_s(z)=1+(s^2-1)z+O_\delta(z^2),\qquad z\to0^+.
\]

This is a controlled finite asymptotic expansion; no convergence of the full Taylor series in z at zero is asserted.

The zeroth moment is

\[
n_0(z)=\int_0^\infty\frac{e^{-x}}{1+zx}dx>0,
\]

so

\[
n_0'\le0,\qquad
n_0+zn_0'=\int_0^\infty\frac{e^{-x}}{(1+zx)^2}dx>0.
\]

## Positive s² resolvent

Set

\[
r_s(z)=\frac{n_s(z)}{n_0(z)},\qquad
\mu(z)=z^3e^{-1/z}n_0(z)^2.
\]

Dividing the differential equation by its positive zero-parameter solution gives

\[
\boxed{(\mu r_s')'=s^2\frac{\mu}{z^2}r_s.}
\]

The regular endpoint conditions are

\[
r_s(0)=1,\qquad \lim_{z\to0^+}\mu(z)r_s'(z)=0.
\]

Indeed rs=1+s²z+Oδ(z²), while μ(z) vanishes exponentially. Integrating twice therefore gives

\[
r_s=1+s^2\mathcal Kr_s,
\]

\[
\boxed{
(\mathcal Kf)(z)=\int_0^z\frac{dt}{\mu(t)}
\int_0^t\frac{\mu(q)}{q^2}f(q)\,dq.}
\]

Equivalently,

\[
(\mathcal Kf)(z)=\int_0^z
\frac{e^{1/t}}{t^3n_0(t)^2}
\int_0^t q e^{-1/q}n_0(q)^2f(q)\,dq\,dt.
\]

The operator preserves positivity. Its apparent singularity at zero is controlled by the following exact bound.

## Resolvent-kernel bound

Let f1(z)=(K1)'(z). Then

\[
f_1(z)=\frac1{\mu(z)}\int_0^z\frac{\mu(q)}{q^2}dq.
\]

Since n0+zn0'>0,

\[
\frac{\mu'}\mu=\frac3z+\frac1{z^2}+2\frac{n_0'}{n_0}
>\frac1z+\frac1{z^2}>\frac1{z^2}.
\]

Using μ(0)=0, integration gives

\[
\int_0^z\frac{\mu(q)}{q^2}dq\le\int_0^z\mu'(q)dq=\mu(z),
\]

hence

\[
\boxed{0<f_1(z)\le1.}
\]

This direct integrating-factor argument avoids any assumption about ordinary initial-value comparison at a singular endpoint.

## Coefficient positivity and convergence

Define ar=K^r1, with a0=1. Then ar≥0 and

\[
a_r'(z)=\frac1{\mu(z)}\int_0^z\frac{\mu(q)}{q^2}a_{r-1}(q)dq\ge0.
\]

Since ar−1 is nondecreasing,

\[
0\le a_r'(z)\le a_{r-1}(z)f_1(z)\le a_{r-1}(z).
\]

Induction yields ar(z)≤z^r/r!. Therefore

\[
r_s(z)=\sum_{r=0}^\infty s^{2r}a_r(z)
\]

converges absolutely and locally uniformly for every finite z and every complex s. The same estimate applied to iterates of the Volterra equation proves uniqueness of its continuous solution. Thus this Neumann series identifies the original analytic Mellin family near s=0, and supplies its entire continuation in s if desired.

In particular,

\[
\boxed{n_{2r}=n_0a_r\ge0,\qquad
0\le n_{2r}\le n_0\frac{z^r}{r!}.}
\]

## All-order derivative relations

The construction gives the exact positive renormalized derivative

\[
\boxed{
n_{2r}'-\frac{n_0'}{n_0}n_{2r}
=\frac{e^{1/z}}{z^3n_0(z)}
\int_0^z q e^{-1/q}n_0(q)n_{2r-2}(q)dq\ge0.}
\]

For the needed upper bound, use n0'≤0 and ar'≤ar−1:

\[
n_{2r}'=n_0'a_r+n_0a_r'
\le n_0a_{r-1}=n_{2r-2},\qquad r\ge1.
\]

For the Euler combination,

\[
n_{2r}+zn_{2r}'
=(n_0+zn_0')a_r+zn_0a_r'\ge0.
\]

These prove all three inequalities in the theorem for every r, not merely for r=1.

An exact hierarchy, useful independently, is

\[
\boxed{
z^2n_{2r}''+(3z+1)n_{2r}'+n_{2r}=n_{2r-2},\qquad r\ge1,}
\]

with n2r(0)=0, n2'(0)=1, and n2r'(0)=0 for r≥2. The zero moment obeys the homogeneous equation.

## Corollary for the shifted bilinear family

Let

\[
N_s(a,b,h)=\frac1{\Gamma(1+s)\Gamma(1-s)}
\int_{x,y>0}(x/y)^s e^{-ax-by-hxy}\,dx\,dy,
\]

and put p=ab, d=log(b/a), z=h/p. Then Ns=p⁻¹e^(sd)ns(z). The preceding coefficient inequalities imply, for every r≥1,

\[
\boxed{N_{2r}\ge0,\qquad
\partial_hN_{2r}\le\frac{N_{2r-2}}{ab}.}
\]

For the derivative bound, expand e^(sd); every even power of d is nonnegative, apply n2m'≤n2m−2 to m≥1, and discard the nonpositive term involving n0'.

The exact generating drift identity is

\[
s(\partial_b-\partial_a)N_s
=\frac{e^{sd}}{p^2}
\left[s^2(a+b)n_s-s(a-b)(n_s+zn_s')\right].
\]

All even coefficients of ns+zns' are nonnegative. The odd coefficients of e^(sd)(ns+zns') consequently have the sign of d. Since d and a−b have opposite signs,

\[
\boxed{(\partial_b-\partial_a)N_{2r-1}
\ge\left(\frac1a+\frac1b\right)N_{2r-2}.}
\]

These are precisely the all-order replacements for the three bilinear inequalities in the combined second-Mellin proof. The parent’s common inverse-Laplace identity can therefore use them coefficient by coefficient, preserving the same cancellation at every even Mellin order.

The derivation is new and pending independent review. No claim about the unresolved amplitude counterterm follows merely from this auxiliary family theorem.

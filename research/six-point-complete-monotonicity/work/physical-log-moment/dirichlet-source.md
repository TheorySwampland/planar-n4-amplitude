# Dirichlet source reduction

Research date: 2026-11-15. The two source families in [the weighted Horn equation](../physical-log-moment.md) now have exact rational-polygamma kinematic Mellin transforms. Their quadratic Mellin coefficients also have a one-dimensional representation involving only the already controlled unweighted moments of degree at most two. The full rung expectation has a closed polygamma formula when the total Dirichlet parameter is one, and a convergent explicit series with controlled derivatives in general. These identities retain the physical branch and gamma normalization. They do not by themselves identify the sources in the pure hexagon basis.

## Rung identity

For positive $p,q,r$ with $p+q+r=1$, the Abel relation gives

\[
\boxed{W(r/p,r/q)=\log p\log q+\operatorname{Li}_2(1-p)+\operatorname{Li}_2(1-q)-\zeta_2.}
\tag{1}
\]

It can also be proved by differentiating both sides in the two independent simplex coordinates and fixing the constant at $r=0$, where the dilogarithm reflection identity makes both sides zero.

Let the Dirichlet parameters be $A,B,C>0$, with $T=A+B+C$. The [weighted Mellin transform](mellin-transform.md) is the unweighted gamma product $\widehat{\mathcal J}$ multiplied by

\[
\mathcal R(A,B,C)=\mathbb E_{\operatorname{Dir}(A,B,C)}W(r/p,r/q).
\]

In the physical transform,

\[
A=a+s+t,\qquad B=b-t,\qquad C=1-a-b,\qquad T=1+s.
\tag{2}
\]

Here $a,b,c$ are the kinematic Mellin variables; the Dirichlet parameter $C$ is independent of the third kinematic Mellin variable $c$.

## Closed source factor

The two weight derivatives simplify before taking an expectation:

\[
E_AW=-\frac r{1-q}\log q,
\qquad E_BW=-\frac r{1-p}\log p.
\]

Conditioning on $q$, the fraction $r/(1-q)$ has mean $C/(A+C)$ and is independent of $q$. The analogous statement holds after conditioning on $p$. Consequently their exact Dirichlet factors are

\[
\boxed{
\mathcal R_A=\frac C{A+C}[\psi(T)-\psi(B)],\qquad
\mathcal R_B=\frac C{B+C}[\psi(T)-\psi(A)].
}
\tag{3}
\]

The gamma normalization and every branch constant are inherited from the unweighted transform:

\[
\widehat{\mathcal J_{E_AW}}=\widehat{\mathcal J}\,\mathcal R_A,
\qquad
\widehat{\mathcal J_{E_BW}}=\widehat{\mathcal J}\,\mathcal R_B.
\tag{4}
\]

Define the regular divided digamma

\[
\mathfrak D(x,y)=\frac{\psi(y)-\psi(x)}{y-x}
=\sum_{n\ge0}\frac1{(n+x)(n+y)}
=\int_0^1\!\int_0^1\frac{\rho^{x-1}z^{y-1}}{1-\rho z}\,d\rho\,dz.
\tag{5}
\]

Its value at $x=y$ is $\psi_1(x)$. Equation (3) is simply

\[
\boxed{\mathcal R_A=C\mathfrak D(B,T),\qquad
\mathcal R_B=C\mathfrak D(A,T).}
\tag{6}
\]

In particular, the apparent denominators in (3) are removable divided differences. No unevaluated Dirichlet moment remains in either source.

## Quadratic Mellin coefficient

The following formula gives every mixed derivative through degree two, or any of the three physical logarithmic rays, without separate derivations. Set $(s,t)=(\lambda\varepsilon,\mu\varepsilon)$. For source $A$ use

\[
x(\varepsilon)=b-\mu\varepsilon,
\]

and for source $B$ use $x(\varepsilon)=a+(\lambda+\mu)\varepsilon$. In both cases $y(\varepsilon)=1+\lambda\varepsilon$ and

\[
R(\varepsilon)=C\mathfrak D(x(\varepsilon),y(\varepsilon)).
\]

Writing $x=x(0)$, $\dot x=x'(0)$, $\dot y=\lambda$, its first two derivatives are the absolutely convergent sums

\[
R_0=C\sum_{n\ge0}\frac1{(n+x)(n+1)},
\]

\[
R'_0=-C\sum_{n\ge0}\left[
\frac{\dot x}{(n+x)^2(n+1)}
+\frac{\dot y}{(n+x)(n+1)^2}\right],
\]

\[
R''_0=2C\sum_{n\ge0}\left[
\frac{\dot x^2}{(n+x)^3(n+1)}
+\frac{\dot x\dot y}{(n+x)^2(n+1)^2}
+\frac{\dot y^2}{(n+x)(n+1)^3}\right].
\tag{7}
\]

They are rational combinations of divided polygammas, with their coincident-argument limits understood. Put

\[
g_1=(\lambda+\mu)\psi(a)-\mu\psi(b)-\lambda\psi(c),
\]

\[
g_2=(\lambda+\mu)^2\psi_1(a)+\mu^2\psi_1(b)+\lambda^2\psi_1(c)
-\zeta_2[\lambda^2+\mu^2+(\lambda+\mu)^2].
\]

These are the first and second logarithmic derivatives of the full unweighted gamma product, including its normalization. Therefore the exact normalized source coefficient is

\[
\boxed{
[\varepsilon^2]\widehat{\mathcal J_{E W}}
=\frac{\widehat{\mathcal J}(a,b,c;0,0)}2
\left[R''_0+2g_1R'_0+(g_1^2+g_2)R_0\right].
}
\tag{8}
\]

Taking $(\lambda,\mu)=(0,1),(1,-1),(-1,0)$ gives the three rays in the physical-log note. Polarization of (8) also gives the $st$ coefficient. Formula (8) is a closed, normalized transform for every quadratic source needed there.

## One-dimensional kinematic source

The divided-digamma integral in (5) can be inverted before expanding the Mellin parameters. Let $\mathcal E=1+\theta_u+\theta_v$. The factor $C=1-a-b$ in (2) is its kinematic Mellin multiplier. The scaling identity for the remaining Mellin variable gives

\[
\boxed{
\mathcal J_{E_AW}(s,t)=\mathcal E
\int_0^1\!\int_0^1
\frac{\rho^{-t-1}z^s}{1-\rho z}
\mathcal J(s,t;u,v/\rho,w)\,d\rho\,dz,
}
\tag{9a}
\]

\[
\boxed{
\mathcal J_{E_BW}(s,t)=\mathcal E
\int_0^1\!\int_0^1
\frac{\rho^{s+t-1}z^s}{1-\rho z}
\mathcal J(s,t;u/\rho,v,w)\,d\rho\,dz.
}
\tag{9b}
\]

These follow either by Mellin uniqueness in the strict convergence strip or by reversing the positive beta integrations. The operator $\mathcal E$ acts on the full kinematic function after the displayed integral; it is not dropped or assumed positivity preserving.

For quadratic extraction, let

\[
J_j(\rho)=[\varepsilon^j]\mathcal J(\lambda\varepsilon,\mu\varepsilon;
u,v/\rho,w)
\]

for source $A$, and use $(u/\rho,v,w)$ for source $B$. Set $\gamma=-\mu$ in the first case and $\gamma=\lambda+\mu$ in the second. The identity

\[
\int_0^1\frac{\log^m z}{1-\rho z}\,dz
=\frac{(-1)^m m!}{\rho}\operatorname{Li}_{m+1}(\rho)
\]

then yields the exact one-dimensional source

\[
\boxed{
\begin{aligned}
[\varepsilon^2]\mathcal J_{E W}
=\mathcal E\int_0^1\frac{d\rho}{\rho^2}\Bigl\{
&\operatorname{Li}_1(\rho)J_2(\rho)\\
&+[\gamma\log\rho\operatorname{Li}_1(\rho)-\lambda\operatorname{Li}_2(\rho)]J_1(\rho)\\
&+\left[\frac{\gamma^2}{2}\log^2\rho\operatorname{Li}_1(\rho)
-\gamma\lambda\log\rho\operatorname{Li}_2(\rho)
+\lambda^2\operatorname{Li}_3(\rho)\right]J_0(\rho)
\Bigr\}.
\end{aligned}}
\tag{10}
\]

Here $\operatorname{Li}_1(\rho)=-\log(1-\rho)$. The input functions $J_0,J_1,J_2$ are all in the established unweighted joint family of degree at most two; those degrees are spanned by the old one-ratio directions. Thus the new quadratic source has been reduced to a fixed one-dimensional integral of known lower-degree functions, with explicit logarithmic kernels and complete gamma normalization.

At degree zero, for example,

\[
\mathcal J_{E_AW}(0,0)=\mathcal E\int_0^1
\frac{-\log(1-\rho)}{\rho^2}\Phi_6(u,v/\rho,w)\,d\rho.
\]

The small-$\rho$ region corresponds to a large positive kinematic variable; the strict Mellin strip supplies a convergent scaling moment. The corner $\rho=z=1$ in (9) is integrable in two dimensions. Fixed parameter derivatives add only finite logarithmic powers. These bounds justify the extraction in (10); an endpoint is not replaced by a formal value.

## Full rung factor

For completeness, define the marginal dilogarithm expectation

\[
\mathcal D(A,T)=\mathbb E\operatorname{Li}_2(1-p)
=\sum_{n\ge1}\frac{(T-A)_n}{(T)_n}\frac1{n^2}.
\]

Equation (1) gives the exact general result

\[
\boxed{
\mathcal R(A,B,C)=
[\psi(A)-\psi(T)][\psi(B)-\psi(T)]-\psi_1(T)
+\mathcal D(A,T)+\mathcal D(B,T)-\zeta_2.
}
\tag{11}
\]

At $T=1$, expand $B(\epsilon,A)-1/\epsilon$ to first order in $\epsilon$. Its coefficient equals the integral defining the negative of $\mathcal D(A,1)$, giving

\[
\mathcal D(A,1)=\frac12\left[\psi_1(A)-\zeta_2-(\psi(A)+\gamma_E)^2\right].
\]

Consequently

\[
\boxed{
\mathcal R(A,B,1-A-B)=
\frac12\left[\psi_1(A)+\psi_1(B)-(\psi(A)-\psi(B))^2\right]-3\zeta_2.
}
\tag{12}
\]

This fixes the full physical rung factor, and all its $t$ derivatives, on $s=0$. For example, with $A=a+t$, $B=b-t$, put $d=\psi(A)-\psi(B)$. Then

\[
\frac{d^2\mathcal R}{dt^2}
=\frac12[\psi_3(A)+\psi_3(B)]
-[\psi_1(A)+\psi_1(B)]^2
-d[\psi_2(A)-\psi_2(B)].
\]

For varying total $T$, (11) remains a controlled explicit series. Along a linear path with $X=T-A$, velocities $\dot X,\dot T$, each summand $d_n=(X)_n/[(T)_n n^2]$ has derivatives

\[
d_n'=d_n\{\dot X[\psi(X+n)-\psi(X)]-\dot T[\psi(T+n)-\psi(T)]\},
\]

\[
\begin{aligned}
d_n''=d_n\Bigl(&\{\dot X[\psi(X+n)-\psi(X)]-\dot T[\psi(T+n)-\psi(T)]\}^2\\
&+\dot X^2[\psi_1(X+n)-\psi_1(X)]
-\dot T^2[\psi_1(T+n)-\psi_1(T)]\Bigr).
\end{aligned}
\tag{13}
\]

Use $X=T-A$ or $T-B$ for the two marginals. On compact strict Dirichlet substrips, the summands are $O(n^{-2-\Re A})$ or $O(n^{-2-\Re B})$; their first two derivatives add at most two logarithms. Uniform absolute convergence justifies every quadratic derivative of (11).

## Identification gap

The new information is an evaluated source transform and an exact one-dimensional source integral, not merely a positive existence statement. It can be inserted into the inhomogeneous Horn system for $\mathcal J_W$. A complementary elimination of the two divided-digamma source factors also relates their difference directly to a Mellin derivative of the unweighted joint family; that algebra belongs to the parallel pure-basis identification step.

The remaining task is to identify the functions in (8) or (10) in the pure weight-six space, with their constants fixed, then propagate them to the degree-two weighted family and evaluate its primitive weight-seven witness. The formulas here do not infer a $G[6,112]$ coefficient from logarithmic degree, nor claim that the resulting weighted functions already span the four-loop residual.

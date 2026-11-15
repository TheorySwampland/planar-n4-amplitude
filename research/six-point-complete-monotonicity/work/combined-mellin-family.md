# Complete monotonicity of every combined even Mellin moment

Research date: 2026-11-15. Every even Mellin coefficient of the compensated operator defined below is completely monotone on the entire positive octant. In particular, the fourth and all higher even moments have the same sign property as the previously established second moment. A positive Volterra recurrence for a normalized bilinear integral supplies the missing all-order estimate. This is a new kernel-family theorem, pending independent review. It does not identify the full four-loop amplitude with this family.

The [supporting bilinear derivation](combined-mellin-family/bilinear.md) preserves the endpoint and Volterra argument separately, including its equivalent special-function form. The proof below uses the direct integral identity and requires no new external source.

## Definition and theorem

Use the exact conventions of [the combined second-moment proof](amplitude-kernel/mellin-log.md). Set

\[
S=A+B+AB,\quad X=1+uA,\quad Y=1+vB,\quad q=XY,
\qquad k(q,w)=\frac{\log(q/w)}{q-w},
\]

\[
\mathcal B(s)=\Gamma(1+s)\Gamma(1-s).
\]

Define, initially for $|\Re s|<1$,

\[
U_s=\frac1{\mathcal B(s)}\int_{A,B>0}
\frac{(B/A)^s A[-k_q(q,w)]}{S}\,dA\,dB,
\]

\[
V_s=\frac1{\mathcal B(s)}\int_{A,B>0}
\frac{(B/A)^s B[-k_q(q,w)]}{S}\,dA\,dB,
\]

\[
M_s=-\partial_u[(1-u)V_s]-\partial_v[(1-v)U_s],
\qquad M_{2r}=[s^{2r}]M_s.
\tag{1}
\]

Then, for every integer $r\ge0$ and every multiindex $\alpha\in\mathbb Z_{\ge0}^3$,

\[
\boxed{(-1)^{|\alpha|}\partial^\alpha M_{2r}(u,v,w)>0
\qquad(u,v,w>0).}
\tag{2}
\]

Thus each $M_{2r}$ has a positive Laplace representation. The external factors $1-u$ and $1-v$ in (1) are retained until their compensation is performed; their signs outside the cube are not assumed positive. The theorem concerns the combined operator, not the separate coefficients of $U_s$ and $V_s$.

## Bilinear ground-state equation

For $a,b>0$ and $h\ge0$, introduce

\[
N_s(a,b,h)=\frac1{\mathcal B(s)}\int_{x,y>0}
(x/y)^s e^{-ax-by-hxy}\,dx\,dy.
\]

Let $p=ab$, $d=\log(b/a)$, and $z=h/p$. Scaling the integration variables gives

\[
N_s=p^{-1}e^{sd}n_s(z),
\qquad
n_s(z)=\frac1{\mathcal B(s)}\int_{X,Y>0}
(X/Y)^s e^{-X-Y-zXY}\,dX\,dY.
\tag{3}
\]

The function $n_s$ is even in $s$. Integrating $Y$ gives

\[
n_s(z)=\frac1{\Gamma(1+s)}\int_0^\infty
x^s(1+zx)^{s-1}e^{-x}\,dx.
\]

It obeys the exact differential equation

\[
\boxed{z^2n_s''+(1+3z)n_s'+(1-s^2)n_s=0.}
\tag{4}
\]

For a direct derivation, after differentiating under the last integral, the integrand of the left side is

\[
-\frac{s-1}{\Gamma(1+s)}\frac d{dx}
\left[x^{s+1}(1+zx)^{s-2}e^{-x}\right].
\]

The endpoints vanish in the Mellin strip. No special-function identification or guessed differential equation is required.

The zero coefficient is the positive function

\[
n_0(z)=\int_0^\infty\frac{e^{-x}}{1+zx}\,dx,
\quad n_0'\le0,
\quad n_0+zn_0'=\int_0^\infty\frac{e^{-x}}{(1+zx)^2}\,dx>0.
\tag{5}
\]

At $z=0$, $n_s(0)=1$ and $n_s'(0)=s^2-1$. These limits and the required local derivatives are uniform in a smaller closed Mellin disk by dominated convergence.

## Positive Volterra recurrence

Write $r_s(z)=n_s(z)/n_0(z)$ and

\[
\mu(z)=z^3e^{-1/z}n_0(z)^2.
\]

Subtracting the $s=0$ ground-state equation from (4) gives

\[
\boxed{(\mu r_s')'=s^2\frac{\mu}{z^2}r_s.}
\tag{6}
\]

The regular endpoint is $r_s(0)=1$ and $\mu(z)r_s'(z)\to0$ as $z\to0^+$. Consequently

\[
\boxed{r_s=1+s^2\mathcal K r_s,}
\]

\[
(\mathcal K f)(z)=\int_0^z\frac{dt}{\mu(t)}
\int_0^t\frac{\mu(q)}{q^2}f(q)\,dq.
\tag{7}
\]

This is a positive integral operator. Moreover, (5) implies

\[
\frac{\mu'}\mu=\frac3z+\frac1{z^2}+2\frac{n_0'}{n_0}
>\frac1z+\frac1{z^2}>\frac1{z^2}.
\]

Since $\mu(0)=0$,

\[
\boxed{0<(\mathcal K1)'(z)
=\frac1{\mu(z)}\int_0^z\frac{\mu(q)}{q^2}\,dq\le1.}
\tag{8}
\]

For a nonnegative increasing $f$, this also gives

\[
0\le(\mathcal Kf)'(z)\le f(z)(\mathcal K1)'(z)\le f(z).
\tag{9}
\]

Let $f_r=\mathcal K^r1$. Then $f_r$ is nonnegative and increasing, and

\[
0\le f_r(z)\le\frac{z^r}{r!},\qquad
0\le f_r'(z)\le f_{r-1}(z)\quad(r\ge1).
\tag{10}
\]

The bound proves convergence of the Neumann series on every compact $z$ interval and every bounded $s$ set. Iterating (7), with the same bound on its remainder, identifies the actual analytic solution:

\[
\boxed{n_s(z)=n_0(z)\sum_{r\ge0}s^{2r}\mathcal K^r1(z).}
\tag{11}
\]

Only the original Mellin strip is needed below; the Volterra series itself supplies an entire continuation in $s$ for each fixed $z$.

## Uniform moment inequality

Put $a_r(z)=[s^{2r}]n_s(z)=n_0(z)f_r(z)$. Equations (5) and (9) immediately give, for every $r\ge1$,

\[
\boxed{a_r\ge0,\qquad a_r'\le a_{r-1},\qquad a_r+za_r'\ge0.}
\tag{12}
\]

The final inequality also holds for $r=0$, while $a_0'\le0$. Indeed,

\[
a_r'=n_0'f_r+n_0f_r'\le n_0f_{r-1},
\]

\[
a_r+za_r'=(n_0+zn_0')f_r+zn_0f_r'\ge0.
\]

For $z>0$, $a_r(z)>0$ for every $r$, since the Volterra kernel is strictly positive. These estimates extend the quadratic variance inequalities to every even order; no assertion about high central moments of an arbitrary probability law is used.

Write $N_j=[s^j]N_s$. From (3),

\[
N_{2r}=\frac1p\sum_{j=0}^r
\frac{d^{2r-2j}}{(2r-2j)!}a_j(z)\ge0.
\tag{13}
\]

Using $a_0'\le0$ and $a_j'\le a_{j-1}$ gives

\[
\boxed{\partial_hN_{2r}\le\frac{N_{2r-2}}{ab}\quad(r\ge1).}
\tag{14}
\]

The drift term is equally uniform. Direct differentiation of (3), at fixed $h$, gives

\[
(\partial_b-\partial_a)N_s
=\frac{e^{sd}}{p^2}
\left[s(a+b)n_s-(a-b)(n_s+zn_s')\right].
\]

Hence

\[
\begin{aligned}
(\partial_b-\partial_a)N_{2r-1}
={}&\frac{a+b}{p}N_{2r-2}\\
&-\frac{a-b}{p^2}\sum_{j=0}^{r-1}
\frac{d^{2r-1-2j}}{(2r-1-2j)!}\,[a_j+za_j'].
\end{aligned}
\tag{15}
\]

Every bracket is nonnegative, and $d=\log(b/a)$ has sign opposite to $a-b$. Therefore

\[
\boxed{
(\partial_b-\partial_a)N_{2r-1}
\ge\left(\frac1a+\frac1b\right)N_{2r-2}.
}
\tag{16}
\]

Equations (13), (14), and (16) are precisely the three inequalities needed by the full compensated operator, now at every even Mellin order.

## Positive Laplace density

The exact inverse Laplace transformation from [the combined-kernel derivation](amplitude-kernel/mellin-log.md#inverse-laplace-density) applies before Mellin coefficient extraction. For positive rates $R,T,Z$, put $\kappa=RT/Z$, $a=R+\tau$, and $b=T+\tau$. It gives

\[
M_s(u,v,w)=\int_{R,T,Z>0}e^{-uR-vT-wZ}\mathcal L_s(R,T,Z)\,dR\,dT\,dZ,
\]

\[
\mathcal L_s=\int_0^\infty e^{-\tau}\left[
2\tau\{N_s(a,b,0)-N_s(a,b,\kappa)\}
+2\kappa N_s(a,b,\kappa)
+s\int_0^\kappa(\partial_b-\partial_a)N_s(a,b,h)\,dh
\right]d\tau.
\tag{17}
\]

This identity includes the external weighted divergences in (1). Its Mellin drift term is not discarded. For $r\ge1$, coefficient extraction gives

\[
\boxed{
\mathcal L_{2r}=\int_0^\infty e^{-\tau}\left[
2\kappa N_{2r}(a,b,\kappa)
+\int_0^\kappa\left\{
(\partial_b-\partial_a)N_{2r-1}-2\tau\partial_hN_{2r}
\right\}\,dh\right]d\tau.
}
\tag{18}
\]

By (14) and (16), the inner integrand is at least

\[
\frac{a+b-2\tau}{ab}N_{2r-2}
=\frac{R+T}{ab}N_{2r-2}\ge0.
\tag{19}
\]

More explicitly, it is the sum of the three nonnegative terms

\[
\frac{R+T}{ab}N_{2r-2}
+\left[(\partial_b-\partial_a)N_{2r-1}-\frac{a+b}{ab}N_{2r-2}\right]
+2\tau\left[\frac{N_{2r-2}}{ab}-\partial_hN_{2r}\right].
\]

The first term in (18) is strictly positive because $\kappa>0$. Thus $\mathcal L_{2r}>0$ on all positive rates. For $r=0$, the drift is absent and

\[
\mathcal L_0=\int_0^\infty e^{-\tau}
\left[2\kappa N_0(a,b,\kappa)-2\tau\int_0^\kappa\partial_hN_0(a,b,h)\,dh\right]d\tau>0,
\]

since $\partial_hN_0\le0$. We have obtained the constructive representation

\[
\boxed{
M_{2r}(u,v,w)=\int_{R,T,Z>0}
e^{-uR-vT-wZ}\mathcal L_{2r}(R,T,Z)\,dR\,dT\,dZ,
\qquad\mathcal L_{2r}>0.
}
\tag{20}
\]

Every independent signed derivative inserts a nonnegative power of $R,T,Z$, proving (2).

## Finiteness and endpoint control

All identities used for the rate transformation hold in a fixed smaller closed Mellin strip $|\Re s|\le\delta<1$. Near the original rung endpoints, logarithmic powers of any fixed order are bounded by a constant times the sum of the two weights $(B/A)^{\delta}$ and $(A/B)^{\delta}$. The original $U_s,V_s$ integrals and every fixed kinematic derivative are locally controlled by the convergent scalar Mellin integral and its derivatives at a smaller positive kinematic point. Thus Cauchy coefficient extraction applies at every fixed $r$, not only at $r=1$.

The integration by parts leading to (17) has the same endpoint bounds at every Mellin order: before coefficient extraction, the small-rung factors are $A^{1-s}$ and $B^{1+s}$, and the positive Laplace exponential controls the large-rung endpoints. After reciprocation, $1-e^{-\kappa xy}$ controls the zero endpoints, while $e^{-Rx-Ty}$ controls infinity. Cauchy extraction adds only logarithmic powers covered by the smaller strip. No new boundary constant is introduced at higher order.

For the bilinear proof, the $x$ boundary in (4) vanishes for $\Re s>-1$, and the original symmetric integral supplies analyticity for $|\Re s|<1$. At $z=0$, the regular endpoint and $\mu r_s'\to0$ follow from the uniformly finite first $z$ derivative and the factor $e^{-1/z}$. The bound (8) controls the apparently singular Volterra kernel and proves the convergence used in (11).

After the nonnegative density (20) is established, Tonelli and equality with the finite Mellin coefficient establish its total Laplace integral. Additional external derivatives are dominated by that same integral at a strictly smaller positive point: a polynomial in the rates times $e^{-uR-vT-wZ}$ is bounded by a constant times the exponential at that smaller point. This justifies all derivative orders in the theorem.

## Even generating function and physical scope

As a direct corollary, for any fixed real $s$ with $|s|<1$,

\[
\frac{M_s+M_{-s}}2=\sum_{r\ge0}s^{2r}M_{2r}
\]

is CM on the positive octant. Analyticity in the Mellin strip identifies the convergent series with the even generating function, and the positive coefficients allow Tonelli summation of its densities. This is an exact positive family, not a formal resummation outside its convergence range.

For the three-loop amplitude regrouping, the physical Mellin contribution is $3M_2/16$ in each cyclic orientation. The present theorem includes that case and proves the higher even-moment analogues, including $M_4$, with no new sign analysis required. It is a closure property of this specific centered Mellin family under the compensated operator (1); it is not a claim that the operator preserves arbitrary CM input functions.

A four-loop amplitude application still requires an exact full-function identification, including its lower-weight products, sources, and boundary constants. The bulk extraction has already found an odd-sector component outside the pure cyclic $\Omega$ span, so increasing the Mellin index alone cannot be assumed to exhaust that sector. Neither uniform transcendental weight nor the shared ladder alphabet determines the required normalization. The theorem supplies positive kernels available for such a decomposition; it does not remove the separate physical decomposition and counterterm-compensation tasks.

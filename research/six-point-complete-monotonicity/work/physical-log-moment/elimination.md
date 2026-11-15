# Source-free cubic equation for the physical rung

The weighted physical family $H=\mathcal J_W(s,t)$ obeys a third-order kinematic equation whose source involves only the unweighted family $J=\mathcal J(s,t)$:

$$
\boxed{(1+s)\mathcal D(s,t)H
=\mathcal K\mathcal C\nabla_tJ.}
\tag{1}
$$

Here

$$
\begin{gathered}
U=u\partial_u,\quad V=v\partial_v,\quad W=w\partial_w,\qquad
X=u(1+U+W),\quad Y=v(1+V+W),\\
\mathcal C=1+U+V,\qquad
\mathcal K=UV-UY-VX,\\
\nabla_t=\partial_t+\psi(1+t)-\psi(1-s-t),\\
\mathcal D(s,t)=(Y-V)L_u(s,t)+(U-X)L_v(s,t).
\end{gathered}
\tag{2}
$$

All operator products act on the function to their right in the displayed order. An explicit normal-ordered form is

$$
\mathcal D(s,t)
=XV(U+1-t)-YU(V+1+s+t)-UV(U-V-s-2t).
\tag{3}
$$

Together with $L_w(s,t)H=0$, equation (1) supplies closed differential constraints on every weighted moment, without asserting that either original source is pure. In particular, the known unweighted family through cubic parameter degree supplies all sources through quadratic weighted degree. These constraints do not by themselves identify a pure-function representation or fix all homogeneous freedom. The new derivation awaits independent review.

## Input and finite elimination

Use the exact [weighted Horn identities](../physical-log-moment.md), with source functions $A=\mathcal J_{E_AW}$, $B=\mathcal J_{E_BW}$, and $F=A+B$:

$$
L_uH=-UA+XF,\qquad L_vH=-VB+YF,
\tag{4}
$$

$$
R:=(1+s+t+V)A-(1-t+U)B
=\mathcal C\nabla_tJ.
\tag{5}
$$

The source difference (5) is derived from the evaluated Dirichlet transforms in the [finite source closure](source-horn.md); it retains the gamma-normalization terms.

Define

$$
\alpha=V+1+s+t,\quad\beta=U+1-t,\quad
M=\alpha+\beta=U+V+s+2,\quad K=M+1,
$$

$$
P=XK-U\beta,\qquad Q=YK-V\alpha.
$$

Since $MA=R+\beta F$ and $MB=\alpha F-R$, multiplying (4) on the left by $M$ yields

$$
PF=ML_uH+UR,\qquad QF=ML_vH-VR.
\tag{6}
$$

The shifts $MX=X(M+1)$ and $MY=Y(M+1)$ are essential here; the multiplication operators $u,v$ cannot be treated as commuting with their Euler derivatives.

The finite Ore-polynomial identities are

$$
[P,Q]=[L_u,L_v]=0,
$$

$$
QML_u-PML_v=(1+s)M\mathcal D(s,t),
\qquad UQ+VP=-M\mathcal K.
\tag{7}
$$

For example, the first commutator follows because $[X,Y]=0$, $[K,X]=X$, $[K,Y]=Y$, $U\beta$ commutes with $YK$, and $V\alpha$ commutes with $XK$. The expanded cubic identity (3) follows directly from cancellation of the common $XY\mathcal C$ terms. [The bounded operator check](elimination-check.md) records exact normal-order verification of (7).

Applying $Q$ and $P$ to the two equations (6) eliminates $F$:

$$
M\bigl[(1+s)\mathcal D(s,t)H-\mathcal K R\bigr]=0.
\tag{8}
$$

This fourth-order equation is unconditional for every solution of the input source system. Passing to (1) requires excluding the kernel of $M$, as established next for the physical integral.

## Physical cancellation of the Euler factor

The homogeneous equation $MT=0$ allows

$$
T(\rho u,\rho v,w)=\rho^{-s-2}T(u,v,w).
\tag{9}
$$

Thus algebraic cancellation of $M$ alone would be insufficient. The physical family has a much milder simultaneous small-$u,v$ growth.

Choose real parameters in a sufficiently small neighborhood of zero and a strict Mellin strip with positive real $a,b,c$ and $a+b<1$. The fixed choice $a=b=c=1/4$ works on a sufficiently small common parameter neighborhood, including the nearby shifts used below. The [weighted Mellin transform](mellin-transform.md) proves finiteness of

$$
\mathfrak M_H(a,b,c)=
\int_{(0,\infty)^3}u^{a-1}v^{b-1}w^{c-1}H(u,v,w)\,du\,dv\,dw.
$$

For these real parameters, the normalized integral has a nonnegative weight and is decreasing in each kinematic variable. Integration over $(0,u)\times(0,v)\times(0,w)$ therefore gives

$$
H(u,v,w)\le abc\,\mathfrak M_H(a,b,c)\,u^{-a}v^{-b}w^{-c}.
\tag{10}
$$

The same estimate holds for $J$. Every fixed Euler derivative of either parameter integral is bounded by a constant multiple of its positive integral: the underlying ordinary derivatives introduce products of $uF_u/F$, $vF_v/F$, and $wF_w/F$, each between zero and one, and fixed rising factorials. Every fixed parameter derivative is controlled by nearby real exponent choices, using $|\log q|^m\le C_{m,\epsilon}(q^\epsilon+q^{-\epsilon})$. A common smaller strict strip serves the finitely many exponent shifts involved.

Consequently, at fixed positive $u,v,w$,

$$
T:=(1+s)\mathcal D(s,t)H-\mathcal K\mathcal C\nabla_tJ
=O(\rho^{-\sigma}),\qquad\sigma=a+b<1,
\tag{11}
$$

under $(u,v)\mapsto(\rho u,\rho v)$ as $\rho\downarrow0$. The explicit multipliers $u,v$ in $X,Y$ only improve this bound. Near $s=0$, one has $s+2>1>\sigma$, so (9) and (11) force $T=0$. Analyticity of the normalized parameter integrals extends the identity from the real neighborhood to the corresponding complex neighborhood. This proves (1) on the physical branch with its original normalization.

This cancellation uses only convergence, positivity, and the affine kinematic denominator. It assumes neither purity of $A,B$ nor a basis expansion of $H$.

## Closed moment recurrence

Write $h_{mn}=[s^mt^n]H$ and $j_{mn}=[s^mt^n]J$, with coefficients having a negative index set to zero. The cubic operator depends only linearly on the parameters:

$$
\mathcal D(s,t)=\mathcal D_0+s\mathcal D_s+t\mathcal D_t,
$$

$$
\mathcal D_s=U(V-Y),\qquad
\mathcal D_t=2UV-VX-UY.
\tag{12}
$$

Set $r_{mn}=[s^mt^n]\nabla_tJ$. Equating ordinary Taylor coefficients in (1) gives

$$
\begin{aligned}
\mathcal D_0h_{mn}={}&\mathcal K\mathcal C r_{mn}
-(\mathcal D_0+\mathcal D_s)h_{m-1,n}
-\mathcal D_t h_{m,n-1}\\
&-\mathcal D_s h_{m-2,n}
-\mathcal D_t h_{m-1,n-1}.
\end{aligned}
\tag{13}
$$

The other exact constraint is

$$
L_w(0,0)h_{mn}=-W h_{m-1,n}.
\tag{14}
$$

The digamma contribution retains the finite gamma normalization:

$$
\psi(1+t)-\psi(1-s-t)
=\zeta_2(s+2t)+\zeta_3(s^2+2st)+O((s,t)^3).
$$

Thus the complete source list needed through weighted quadratic degree is

$$
\begin{array}{c|l}
(m,n)&r_{mn}\\\hline
(0,0)&j_{01}\\
(1,0)&j_{11}+\zeta_2j_{00}\\
(0,1)&2j_{02}+2\zeta_2j_{00}\\
(2,0)&j_{21}+\zeta_2j_{10}+\zeta_3j_{00}\\
(1,1)&2j_{12}+\zeta_2j_{01}+2\zeta_2j_{10}+2\zeta_3j_{00}\\
(0,2)&3j_{03}+2\zeta_2j_{01}.
\end{array}
\tag{15}
$$

There is no new source function in (13)–(15). For example, the first weighted moments satisfy

$$
\begin{aligned}
\mathcal D_0h_{10}
&=\mathcal K\mathcal C(j_{11}+\zeta_2j_{00})
-(\mathcal D_0+\mathcal D_s)h_{00},\\
\mathcal D_0h_{01}
&=2\mathcal K\mathcal C(j_{02}+\zeta_2j_{00})
-\mathcal D_t h_{00}.
\end{aligned}
$$

These are bounded additional conditions for the finite pure-basis necessary-space calculation. Any such calculation must retain the full known unweighted functions and lower-product terms on the right; a description only modulo products is not an exact inhomogeneous source.

## Scope

Equation (1) is an exact finite source elimination and a closed third-order PDE with known right-hand side. It does not itself identify a pure first coproduct, prove completeness of a pure-basis ansatz, or establish a primitive-image coefficient. The two closed equations are necessary constraints; physical integral or Mellin branch data are still needed to fix any homogeneous freedom in a proposed representation. No large coefficient solve or amplitude scan is part of this derivation.

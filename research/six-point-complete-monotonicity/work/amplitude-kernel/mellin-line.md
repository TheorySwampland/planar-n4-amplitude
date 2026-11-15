# Complete Mellin combination on the boundary line

Research date: 2026-11-15. Every even Mellin coefficient of the combined logarithmic kernel below is CM in $w$ on the line $u=v=1$, $0<w<1$. This gives a broader Mellin-index range than the separate [positive-density proof](mellin-log.md), which now proves the physical second moment CM on the full positive octant. The line argument itself does not prove general bulk mixed signs for higher moments. The new derivation has not been independently reviewed.

## Combined generator

Use positive rung parameters $a,b$, put $S=a+b+ab$, $q=(1+ua)(1+vb)$, and write

\[
\mathcal B(s)=\Gamma(1+s)\Gamma(1-s)=\frac{\pi s}{\sin\pi s},
\qquad k(q,w)=\frac{\log(q/w)}{q-w}.
\]

The centered generator and its rational endpoint are

\[
H_s=\frac1{\mathcal B(s)}\int\frac{(b/a)^s}{S}k(q,w)\,da\,db,
\qquad
I_s=\frac1{\mathcal B(s)}\int\frac{(b/a)^s}{Sq}\,da\,db.
\]

Define

\[
U_s=\frac1{\mathcal B(s)}\int\frac{(b/a)^s a}{S}(-k_q)\,da\,db,
\qquad
V_s=\frac1{\mathcal B(s)}\int\frac{(b/a)^s b}{S}(-k_q)\,da\,db,
\]

\[
M_s=(1-u)(-\partial_uV_s)+(1-v)(-\partial_vU_s)+U_s+V_s.
\]

The logarithmic density proportional to $m=\tfrac12\log^2(b/a)-\zeta_2$ in [the amplitude kernel](../amplitude-kernel.md) integrates to $\tfrac3{16}[s^2]M_s$ in each orientation. These definitions retain the actual combined function. They do not assume CM of the separate moments of $U_s$ and $V_s$.

## Scalar identity

Two elementary kernel identities are

\[
k+(q-w)k_q=\frac1q,
\qquad k_q+k_w=-\frac1{qw}.
\]

Together with $\partial_uk=a(1+vb)k_q$, they give

\[
\boxed{
U_s=\frac{H_s+vH_{s,v}-(1-w)H_{s,w}-I_s/w}{u},
\qquad
V_s=\frac{H_s+uH_{s,u}-(1-w)H_{s,w}-I_s/w}{v}.
}
\]

For example, introduce $T_s=\mathcal B(s)^{-1}\int (b/a)^s ab(-k_q)/S$. Then $-H_{s,u}=U_s+vT_s$, and the two elementary identities imply

\[
uvT_s=I_s/w-H_s-uH_{s,u}-vH_{s,v}+(1-w)H_{s,w}.
\]

Eliminating $T_s$ proves the displayed formulas. All identities hold initially in a sufficiently small Mellin strip; the established absolute moment bounds justify differentiation there.

## Exact line series

Let $z=1-w$, and let $\mathscr S_s$ denote the exact source in the [centered Mellin equation](../ladder-kernel/moment-derivation.md), $\mathscr D_1H_s=\mathscr S_s$. On $u=v=1$,

\[
\mathscr S_s(z)=\frac{1-\mathcal B(s)^2{}_2F_1(-s,s;1;z)}{s^2},
\qquad I_s(1,1)=\frac{\mathcal B(s)-1}{s^2}.
\]

Write $g_s=H_{s,u}+H_{s,v}$ on this line. Differentiating the complete source equation once in each of $u$ and $v$ and adding gives

\[
z\partial_zg_s+2g_s
=\frac{2}{1-z}\left[\mathscr S_s(z)+\frac1{1-s^2}\right].
\]

Here the two source derivatives add to $-2/(1-s^2)$: the derivatives of the logarithmic-ratio term cancel, while the two univariate analytic-index functions contribute $-1/(1+s)-1/(1-s)$. The scalar source equation itself is $w[(1-w)H_{s,w}-H_s]=\mathscr S_s$ on this line. Thus the preceding scalar identities imply

\[
M_s(1,1,1-z)=g_s(z)-\frac{2[\mathscr S_s(z)+I_s(1,1)]}{1-z}.
\]

The apparent quotients by $s^2$ have their removable analytic values. For $k\ge0$ put

\[
P_k(s)=\prod_{j=1}^k\left(1-\frac{s^2}{j^2}\right),\qquad P_0=1.
\]

The finite hypergeometric sum telescopes:

\[
\sum_{j=0}^k\frac{(-s)_j(s)_j}{(j!)^2}=P_k(s).
\]

Solving the first-order line equation coefficient by coefficient therefore gives the exact result

\[
\boxed{
[z^k]M_s(1,1,1-z)
=\frac2{k+2}\left[
\frac{(k+1)\mathcal B(s)^2P_k(s)-(k+2)\mathcal B(s)+1}{s^2}
+\frac1{1-s^2}
\right].
}
\]

In particular,

\[
M_s(1,1,1)=\frac1{1-s^2}+\frac{[\mathcal B(s)-1]^2}{s^2},
\qquad [s^2]M_s(1,1,1)=1+\zeta_2^2.
\]

This is an identity of convergent Taylor series for $|z|<1$ and sufficiently small $|s|$, obtained from the regular solution at $z=0$.

## Positivity of every even moment

Write $\mathcal B(s)=\sum_{r\ge0}b_rs^{2r}$. Its Euler product and alternating-zeta expansion give

\[
b_0=1,\qquad b_r=2\sum_{n\ge1}\frac{(-1)^{n-1}}{n^{2r}},
\qquad 1<b_r<2\quad(r\ge1).
\]

The bounds follow directly from the alternating series: its first two terms already exceed $1/2$, and its sum is strictly smaller than one. Also

\[
\mathcal B(s)^2P_k(s)
=\mathcal B(s)\prod_{j>k}\left(1-\frac{s^2}{j^2}\right)^{-1}.
\]

Every coefficient of the final product is nonnegative, and its $s^2$ coefficient is $T_2(k)=\sum_{j>k}j^{-2}$. If $c_{r+1,k}=[s^{2r+2}]\mathcal B(s)^2P_k(s)$, then

\[
c_{r+1,k}-b_{r+1}\ge b_rT_2(k),
\qquad (k+1)T_2(k)\ge1.
\]

The latter bound follows by integrating $t^{-2}$ from $k+1$ to infinity. Consequently, for all $r,k\ge0$,

\[
\boxed{
[s^{2r}z^k]M_s(1,1,1-z)
\ge\frac2{k+2}\,[1+b_r-b_{r+1}]>0.
}
\]

All derivatives of $[s^{2r}]M_s(1,1,w)$ therefore have the required signs on $0<w<1$. This includes its value and has no derivative-order cutoff.

For the actual three-loop moment $r=1$, an explicit form is

\[
[s^2z^k]M_s
=\frac2{k+2}\left\{
1-\frac74\zeta_4+(k+1)\left[
\zeta_2T_2(k)+\frac{T_2(k)^2+T_4(k)}2
\right]\right\},
\]

where $T_4(k)=\sum_{j>k}j^{-4}$. This formula includes the full normalization subtraction.

## Missing bulk coefficient

For $D_{m,n,k}=(-1)^{m+n+k}\partial_u^m\partial_v^n\partial_w^k$, the exact corner relation is

\[
D_{m,n,k}M_s(1,1,1)
=(m+1)D_{m,n,k}V_s(1,1,1)
+(n+1)D_{m,n,k}U_s(1,1,1).
\]

The result above treats $m=n=0$ and all $k$ and even Mellin moments. For the second moment, the separate [positive-density theorem](mellin-log.md) has now resolved every bulk index. For higher moments, proving the appropriate even coefficient nonnegative for every $m,n,k$ would provide a Taylor-series route to bulk CM, with the required multivariate analyticity retained. The separate $U_s,V_s$ moments cannot be substituted for this weighted combination. No all-index theorem for those higher moments is asserted here.

There is a finite exact recurrence for this remaining question. Write

\[
H_s(1-x,1-y,1-z)=\sum h_{mnk}(s)x^my^nz^k,
\qquad I_s(1-x,1-y)=\sum i_{mn}(s)x^my^n.
\]

The same full source equation, before its line restriction, gives

\[
\boxed{
(m+n+k+1)h_{mnk}
=(m+k)h_{m-1,n,k}+(n+k)h_{m,n-1,k}
-[x^my^nz^k]\frac{\mathscr S_s}{1-z}.
}
\]

Negative-index terms vanish. This follows by expressing $-\mathscr D_1/(1-z)$ as

\[
x(1-x)\partial_x+y(1-y)\partial_y
+(1-x-y)(z\partial_z+1).
\]

If $u_{mnk}$ and $v_{mnk}$ denote the Taylor coefficients of $U_s$ and $V_s$, the scalar identity yields

\[
u_{mnk}=\sum_{a=0}^m
\left[(n+k+1)h_{a,n,k}-(n+1)h_{a,n+1,k}-i_{a,n}\right],
\]

\[
v_{mnk}=\sum_{b=0}^n
\left[(m+k+1)h_{m,b,k}-(m+1)h_{m+1,b,k}-i_{m,b}\right].
\]

Finally $[x^my^nz^k]M_s=(m+1)v_{mnk}+(n+1)u_{mnk}$. The source and rational moment are explicit in the centered Mellin derivation. Thus each fixed Mellin coefficient and multiindex can be computed exactly with a finite truncation. The independent second-moment theorem supplies the required signs for the physical case. An extension to higher moments still needs a uniform sign bound for this complete weighted combination; neither the recurrence's finite depth nor positivity of $H_s$'s even moments supplies that bound automatically.

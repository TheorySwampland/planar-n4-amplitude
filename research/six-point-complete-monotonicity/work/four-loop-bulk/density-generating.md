# Joint generating function for the bulk density

The exact densities for all transverse pairs are the Taylor coefficients of a single one-channel discontinuity of the actual four-loop amplitude. This keeps the lower products and finite normalization intact and provides a closed differential system for a uniform density argument. The system does not by itself establish a positive invariant cone.

## Physical cut and orientation

For $0<r<1$, put

$$
w_r=1-\frac1r=-\frac{1-r}{r}<0.
$$

Define

$$
\mathscr W(x,y;r)=
\frac{\mathcal E^{(4)}(1-x,1-y,w_r-i0)
-\mathcal E^{(4)}(1-x,1-y,w_r+i0)}{2\pi i}.
\tag{1}
$$

The reversed order relative to the usual upper-minus-lower $w$ discontinuity is essential: the density construction uses the upper-minus-lower cut of $t=1-w$. The exact generating identity is

$$
\boxed{\mathcal W_{ij}(r)=[x^iy^j]\mathscr W(x,y;r).}
\tag{2}
$$

Indeed, in the radial restriction $u=1-at$, $v=1-bt$, $w=1-t$, set $a=rx$, $b=ry$, $t=1/r$. Multiplication by $r^{i+j}$ in the density formula precisely converts the coefficients in $a,b$ to those in $x,y$. Near $x=y=0$, the $u,v$ variables stay away from their cuts, so the transverse Taylor extraction commutes with this one-channel discontinuity. The identity extends wherever the combined cut function is analytic in the transverse variables.

The desired nonnegative density statement is positivity of every mixed coefficient of (1), not positivity of each source-basis function on the cut. Pure transverse coefficients and the value at $x=y=0$ need not be assigned signs for this purpose.

## Cut discriminant

On this cut the normalized Gram polynomial is

$$
Q_r(x,y)=r^2\Delta(1-x,1-y,w_r)
=(1-r(x+y))^2+4r(1-r)xy.
\tag{3}
$$

It is strictly positive for $0<x,y,r<1$. Choose $R_r=\sqrt{Q_r}$ with $R_r(0,0)=1$. Then the physical Gram root on this local branch is $R_r/r$. In particular, there is no real Gram-zero obstruction in the interior of this cut region. The formal transverse expansion nevertheless has signed coefficients; real positivity of $Q_r$ does not turn its inverse root into a nonnegative Taylor series.

## Exact cut-state system

Use the supplied 442-state projected coproduct system, retaining the physical top row $\mathtt{euvw}[4]/16$. Let $E$ denote the normalized discontinuities of the even source states and let $O$ denote the normalized discontinuities of the odd states divided by $R_r$. This is the same normalization as the [Gram-free radial recurrence](recurrence.md) after the substitution above. On the cut, $R_r$ has the same real boundary value on both sides, so it commutes with the discontinuity operation.

Write

$$
T=x\partial_x+y\partial_y,\qquad A_0=M_{1-u}+M_{1-v}+M_{1-w},
$$

$$
\mathscr L_r=A_0-\frac{x}{1-x}M_u-\frac{y}{1-y}M_v
+\frac1{1-r}M_w,
\tag{4}
$$

$$
\begin{aligned}
\mathscr Y_r={}&
-\frac{x(1-rx+ry)}{1-x}M_{y_u}
-\frac{y(1+rx-ry)}{1-y}M_{y_v}\\
&-\frac{1-r(x+y)}{1-r}M_{y_w}.
\end{aligned}
\tag{5}
$$

The chain rule $r\partial_r=a\partial_a+b\partial_b-t\partial_t$ gives

$$
\boxed{\begin{aligned}
r\partial_r E&=(T-\mathscr L_{r,ee})E-\mathscr Y_{r,eo}O,\\
Q_r\,r\partial_r O
&=Q_r(T-\mathscr L_{r,oo})O+2rxy\,O-\mathscr Y_{r,oe}E.
\end{aligned}}
\tag{6}
$$

All matrices are the exact source matrices. The block labels specify output and input parity. The only same-weight term beyond the Euler operators is the explicit $2rxy$ contribution; every matrix coupling lowers the original weight. Thus (6) retains a finite differential framework for every pair $i,j$ without constructing separate HPL formulas for them.

The discontinuity constants must be retained. For example the weight-zero constant has zero discontinuity, while $G[1,3]=-\log w$ has density $+1$ in convention (1). Its differential equation has zero source after taking the cut, so this value is monodromy data rather than a newly generated differential term. Higher endpoint constants are fixed by the exact HPL or source-function continuation. Setting all cut-state boundary constants to zero would erase the desired solution.

## Coefficient Volterra form

Before the odd-state normalization, write $d_{ij}(r)=r^{i+j}\operatorname{Disc}_t G_{ij}(1/r)/(2\pi i)$ for any combined state and $K_{pq}(t)$ for a transverse coefficient of its radial kernel. Away from the threshold endpoint, its source contribution satisfies

$$
(i+j-r\partial_r)d_{ij}(r)
=\sum_{p,q}r^{p+q-1}K_{pq}(1/r)
\,d_{i-p,j-q}^{\mathrm{parent}}(r),
\tag{7}
$$

with the exact matrix coefficients understood. Terms with poles at the cut endpoint carry their prescribed continuation data. Equation (7) displays the mandatory $r^{p+q-1}$ factor that is lost if a reversed radial polynomial is considered in isolation.

For a regular source $S(r)$ in $(i+j-r\partial_r)d=S$, variation of constants gives

$$
d(r)=r^{i+j}\left[C+\int_r^1\frac{S(s)}{s^{i+j+1}}\,ds\right].
\tag{8}
$$

This ordinary integral form applies directly when the endpoint is integrable; otherwise the same formula is used with the exact regularized endpoint data. In the regular case, its $k$th moment is

$$
\int_0^1r^{k-1}d(r)\,dr
=\frac{C}{k+i+j}
+\frac1{k+i+j}\int_0^1s^{k-1}S(s)\,ds.
\tag{9}
$$

Thus a grouped moment cone for the sources, including their endpoint constants, is sufficient even when the individual densities in (8) change sign.

## Where positivity must enter

The ordinary prefix factors $x/(1-x)$ and $y/(1-y)$ have nonnegative transverse coefficients. The parity numerators, source matrices, and normalized odd neighbor terms remain signed. The [Jacobi integration-by-parts analysis](jacobi-ibp.md) removes the reversed polynomial oscillations for a particular absolutely monotone source cone, but that cone does not contain all actual positive HPL density sources. An explicit elementary source already defeats generic termwise closure.

A proof for the amplitude must therefore use its exact projected combinations and monodromy constants, or a larger moment cone preserved by the grouped updates (6)–(9). Positivity of individual physical ladder cuts is useful input but cannot be substituted for such a decomposition of the entire amplitude. No pointwise density theorem or all-index moment theorem is asserted by the generating system alone.

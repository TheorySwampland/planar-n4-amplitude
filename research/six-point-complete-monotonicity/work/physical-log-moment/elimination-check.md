# Finite operator elimination check

The proposed operator factorization is exact. It eliminates both weighted sources and yields a fourth-order differential equation for the weighted family, with a third-order equation after one explicit Euler-kernel condition. This calculation verifies new finite algebraic identities only; it makes no assumption that a source belongs to a pure-function basis.

## Operator convention

All products denote composition, with the rightmost factor acting first. Set

$$
U=u\partial_u,\qquad V=v\partial_v,\qquad W=w\partial_w,
$$

$$
X=u(U+W+1),\qquad Y=v(V+W+1),\qquad
C=U+V+1,
$$

$$
\alpha=V+1+s+t,\qquad \beta=U+1-t,\qquad
M=C+s+1=\alpha+\beta,\qquad K=M+1.
$$

The two Horn operators and auxiliary operators are

$$
L_u=U(U-s-t)-XC,\qquad
L_v=V(V+t)-YC,
$$

$$
P=XK-U\beta,\qquad Q=YK-V\alpha.
$$

The Euler multiplication rules are $Uu=u(U+1)$ and $Vv=v(V+1)$; the other distinct-coordinate pairs commute. In particular $[X,Y]=0$, $[M,X]=X$, and $[M,Y]=Y$.

## Verified identity

Define

$$
D_3=(Y-V)L_u+(U-X)L_v.
$$

Its expanded third-order form is

$$
D_3=XV(U+1-t)-YU(V+1+s+t)
-UV(U-V-s-2t).
$$

Finite symbolic normal ordering gives the identities

$$
[P,Q]=[L_u,L_v]=0,
$$

$$
QM L_u-PM L_v=(s+1)M D_3,
$$

$$
UQ+VP=M(UY+VX-UV).
$$

These were checked over the exact polynomial ring $\mathbb Q[U,V,W,s,t]$, with no parameter substitution, coefficient sampling, numerical arithmetic, or large linear solve. An operator is represented by its finite normal form

$$
\sum_{p,q}u^pv^q f_{pq}(U,V,W,s,t).
$$

Composition uses precisely

$$
\bigl(u^pv^qf(U,V,W)\bigr)
\bigl(u^rv^\ell g(U,V,W)\bigr)
=u^{p+r}v^{q+\ell}f(U+r,V+\ell,W)g(U,V,W).
$$

## Exact elimination

Suppose

$$
L_uH=-UA+X(A+B),\qquad
L_vH=-VB+Y(A+B),\qquad
R=\alpha A-\beta B.
$$

Writing $S=A+B$ gives

$$
PS=M L_uH+UR,\qquad QS=M L_vH-VR.
$$

Apply $Q$ to the first equation and $P$ to the second. Since $[P,Q]=0$, $[Q,U]=0$, and $[P,V]=0$, the sources disappear. The verified factorizations yield

$$
\boxed{
M\bigl[(s+1)D_3H+(UY+VX-UV)R\bigr]=0.
}
$$

This fourth-order relation is unconditional given the three displayed source equations. With the known source relation from the weighted Mellin family,

$$
R=C\bigl[\partial_t+\psi(1+t)-\psi(1-s-t)\bigr]J,
$$

its right-hand side depends only on the unweighted family $J$. The independent source-free equation $L_wH=0$ can be retained alongside it.

## Euler kernel

Let

$$
T=(s+1)D_3H+(UY+VX-UV)R.
$$

The equation $MT=0$ implies, along simultaneous positive scaling of $u,v$,

$$
T(\lambda u,\lambda v,w)=\lambda^{-s-2}T(u,v,w).
$$

Therefore a sufficient boundary condition for canceling $M$ is

$$
\lim_{\lambda\downarrow0}\lambda^{s+2}
T(\lambda u,\lambda v,w)=0.
$$

For real $s$ near zero, a polylogarithmic growth bound for $T$ suffices. Alternatively, $M$ is injective on formal Taylor series in $u,v$ near $s=0$, since its eigenvalues are $i+j+s+2$. Neither analytic Taylor behavior nor the required physical growth estimate is asserted here. Without such an input, a homogeneous term of degree $-s-2$ must be retained, and the unconditional conclusion is the boxed fourth-order equation.

The subsequent [physical elimination proof](elimination.md) establishes the required growth bound from the positive integral and its strict Mellin strip, so the Euler factor does cancel for the physical family and the third-order equation holds there.

## Reproduction

The exact normal-order verification is preserved in [elimination-check.py](elimination-check.py). From the repository root, run

```sh
uv run --with sympy python research/six-point-complete-monotonicity/work/physical-log-moment/elimination-check.py
```

The script was retained from the original calculation; the unchanged algebra was not rerun when this reproduction link was added.

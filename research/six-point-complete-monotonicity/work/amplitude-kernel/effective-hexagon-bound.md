# Scalar coefficient bound

Research date: 2026-11-15. This note supplies a positive compact measure and a uniform harmonic upper bound for the scalar-hexagon term in the effective-counterterm coefficient inequality. It does not prove that full inequality. The new derivation awaits independent review.

## Compact coefficient measure

Write

\[
\Phi_6(1-z,1-y,1-t)=\sum_{i,j,k\ge0}\phi_{ijk}z^iy^jt^k.
\]

For $\alpha,\beta\ge0$, $\alpha+\beta\le1$, set $\gamma=1-\alpha-\beta$. Then

\[
\boxed{
\phi_{ijk}={i+j\choose i}
\int_{\alpha+\beta\le1}\alpha^i\beta^j
\int_0^1\frac{h^k}{\alpha\beta+h\gamma}\,dh\,d\alpha\,d\beta.
}
\]

To derive it, use the established affine scalar kernel

\[
\Phi_6=\int_{X,Y>0}\frac{dX\,dY}{XY(1+uX+vY)}
\int_0^\infty\frac{d\tau}{(q+\tau)(w+\tau)},
\qquad q=\frac{(1+X)(1+Y)}{XY}.
\]

Expand its two positive affine denominators about $u=v=w=1$. The coefficient is

\[
{i+j\choose i}\int_{X,Y>0}
\frac{X^{i-1}Y^{j-1}}{(1+X+Y)^{i+j+1}}
\int_0^\infty\frac{d\tau}{(q+\tau)(1+\tau)^{k+1}}\,dX\,dY.
\]

With $h=(1+\tau)^{-1}$, the inner measure is

\[
\frac{h^k\,dh}{1+h(1+X+Y)/(XY)}.
\]

Now put $X=\alpha/\gamma$, $Y=\beta/\gamma$. The Jacobian is $\gamma^{-3}$, and all powers of $\gamma$ cancel to give the boxed formula. Every integrand before expansion is nonnegative for real $0\le z,y,t<1$. Tonelli justifies coefficient extraction; finiteness also follows from the established scalar integral and its derivatives at the positive reference point.

## Comparison with the rational Mellin seed

Let $g^0_{ij}$ denote the coefficient at $(1-u)^i(1-v)^j$ of the rational Mellin seed $I_{s=0}$ in [the coefficient reduction](effective-series.md). Its compact representation is

\[
g^0_{ij}={i+j\choose i}
\int_{\alpha+\beta\le1}
\frac{\alpha^i\beta^j}{(1-\alpha)(1-\beta)}\,d\alpha\,d\beta.
\]

The denominator is $\alpha\beta+\gamma$. For $0<h<1$,

\[
\alpha\beta+h\gamma\ge h(\alpha\beta+\gamma).
\]

Therefore, for $k\ge1$,

\[
\boxed{\phi_{ijk}\le\frac{g^0_{ij}}{k}.}
\]

For $i,j\ge1$, the further bound $(1-\alpha)(1-\beta)\ge\alpha\beta$ and the elementary Dirichlet integral give

\[
g^0_{ij}\le{i+j\choose i}
\int_{\alpha+\beta\le1}\alpha^{i-1}\beta^{j-1}\,d\alpha\,d\beta
=\frac1{ij}.
\]

The one-index moments are particularly simple:

\[
g^0_{i0}=g^0_{0i}=\delta_i:=\zeta_2-H_i^{(2)},\qquad i\ge0.
\]

For example, the exact rational seed at $v=1$ is $I_0(u,1)=[\zeta_2-\operatorname{Li}_2(1-u)]/u$, whose Taylor coefficients give this identity. The positive tail obeys $\delta_i\le1/i$ for $i\ge1$ by the integral test.

Using permutation symmetry of $\Phi_6$, the resulting bounds are

\[
\boxed{
\begin{aligned}
\phi_{ijk}&\le\frac1{ijk} &&(i,j,k\ge1),\\
\phi_{ij0}&\le\min\left(\frac{\delta_i}{j},\frac{\delta_j}{i}\right)
\le\frac1{ij} &&(i,j\ge1),\\
\phi_{i00}&\le\frac{\zeta_2}{i} &&(i\ge1),\\
\phi_{000}&=2\zeta_2.
\end{aligned}}
\]

The sharper exact one-index value is $\phi_{i00}=(2\zeta_2-H_i^{(2)})/(i+1)$. None of these bounds has an index cutoff.

## Cumulative scalar term

Define $P_{ijk}=\sum_{a\le i,b\le j,c\le k}\phi_{abc}$, with any negative-index cumulative sum equal to zero. In the effective-counterterm formula,

\[
D_{ijk}=-2P_{ijk}+P_{i-1,j,k}+P_{i,j-1,k}+P_{i,j,k-1}.
\]

Counting how many upper faces contain each coefficient gives an exact separation into the interior and its edges:

\[
\boxed{
\begin{aligned}
D_{ijk}={}&P_{i-1,j-1,k-1}
-\sum_{a=0}^{i-1}\phi_{a,j,k}
-\sum_{b=0}^{j-1}\phi_{i,b,k}
-\sum_{c=0}^{k-1}\phi_{i,j,c}
-2\phi_{ijk}.
\end{aligned}}
\]

Empty sums vanish. In particular, $D_{ijk}\le0$ whenever any index is zero. For all positive indices, $D_{ijk}\le P_{i-1,j-1,k-1}$. Summing the coefficient bounds gives, for arbitrary nonnegative $i,j,k$,

\[
P_{ijk}\le2\zeta_2+\zeta_2(H_i+H_j+H_k)
+H_iH_j+H_iH_k+H_jH_k+H_iH_jH_k.
\]

Hence, with $L_i=H_{i-1}$ for positive $i$,

\[
\boxed{
D_{ijk}\le2\zeta_2+\zeta_2(L_i+L_j+L_k)
+L_iL_j+L_iL_k+L_jL_k+L_iL_jL_k
\qquad(i,j,k\ge1).
}
\]

The cubic term has coefficient one, retaining the scale of the complete leading origin term. The exact negative edge contributions are available whenever this upper bound is too coarse. This controls the three-index scalar contribution in the full cyclic moment inequality; lower bounds for the combined physical and Mellin pair moments are still needed.

## Functional form on the cube

Put $t_u=-\log u$, and define

\[
B_\Phi=2\zeta_2+\zeta_2(t_u+t_v+t_w)
+t_ut_v+t_ut_w+t_vt_w+t_ut_vt_w.
\]

The coefficient bounds prove that $B_\Phi-\Phi_6$ is CM on $(0,1)^3$, not just nonnegative there. Moreover

\[
\frac{(1-u)(1-v)(1-w)-\epsilon}{uvw}\Phi_6
=\left(\frac1u+\frac1v+\frac1w-1\right)\Phi_6
\]

is CM on the cube. Multiplying the first difference by the CM factor $(1-u)(1-v)(1-w)/(uvw)$ therefore yields the stronger combined upper bound

\[
\frac{(1-u)(1-v)(1-w)}{uvw}B_\Phi
-\frac{\epsilon}{uvw}\Phi_6
\quad\text{is CM on }(0,1)^3.
\]

This formulation keeps the bounded-domain factors explicit and is equivalent to the harmonic cumulative estimate above. It may be used in a sufficient lower bound for the complete effective counterterm, but does not on its own dominate its other subtractions.

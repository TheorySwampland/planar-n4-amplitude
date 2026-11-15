# Compact measure for the effective counterterm

Research date: 2026-11-15. This note retains the full target $F=-C_{\rm eff}=-C-C_{\rm b}-C_{\rm R}$ and reorganizes its rational and cross-log terms on a common compact triangle. It proves that $-C_{\rm R}$ is CM on the entire positive octant, strengthens the finite boundary-to-interior formula for the cross logarithm, and extracts an explicit CM remainder with bounded-domain factors. It does not prove CM of $F$. The remaining compensation is cyclic and includes the univariate and scalar-hexagon terms. The new identities await independent review.

The normalization and full-function identification of the rational moments are fixed in [the amplitude kernel](../amplitude-kernel.md) and [the rational-moment derivation](rational-moment.md). The bare positive-Laplace route for $F$ is excluded by [its large-diagonal obstruction](effective-counterterm.md#obstruction-to-a-positive-laplace-measure); the bounded factors in this note are consequently retained.

## Full target

Put $t_u=-\log u$, $\ell(u)=t_u/(1-u)$, $\epsilon=1-u-v-w$, and define

\[
Q_\times(u,v)=\frac{\tfrac12\log^2(u/v)+\zeta_2}{uv},
\qquad \Lambda(w)=(1+3w)\ell(w).
\]

Use the univariate functions

\[
V(w)=\frac{t_w^3/6+\zeta_2t_w+H_{101}(1-w)+H_{111}(1-w)+4A_3(w)}{w(1-w)},
\]

\[
J(w)=\Phi_6(1,1,w)-\zeta_2\ell(w),
\qquad A(w)=V(w)+3J(w),
\qquad A_3(w)=-\operatorname{Li}_3(1-1/w).
\]

The values at $w=1$ are their removable limits. The already proved positive HPL representations show that $A$ is CM on $(0,1)$. With

\[
G(u,v)=I_W(u,v)+3I_m(u,v),
\]

\[
K_G(u,v)=(u+v)G-u(1-u)G_u-v(1-v)G_v,
\]

the complete identity is

\[
\boxed{
16F=\frac1{uvw}\sum_{\rm cyc}K_G(u,v)
-\sum_{\rm cyc}\left[\frac{\Lambda(w)}wQ_\times(u,v)+\frac{A(w)}{uv}\right]
-\frac{\epsilon}{uvw}\Phi_6(u,v,w).
}
\tag{1}
\]

This follows directly by allocating one $\zeta_2t_w$ to the cross term in $C$, and using $\Phi_6(1,1,w)=J(w)+\zeta_2\ell(w)$ in $C_{\rm b}$. In particular, (1) retains all zeta constants; replacing $Q_\times$ by a bare squared logarithm would alter $A$.

## Positive rational measure on the whole octant

Let

\[
T=\{\alpha,\beta>0:\alpha+\beta<1\},\quad
\gamma=1-\alpha-\beta,\quad
D=\gamma+u\alpha+v\beta,
\]

\[
L=\log\frac{1-\alpha}{1-\beta},\qquad
\rho_0=\frac1{(1-\alpha)(1-\beta)},\qquad
\nu=\frac12\rho_0L^2.
\]

The compact Mellin measure from [the coefficient reduction](effective-series.md) gives the full function, not just its reference-point moments:

\[
I_m(u,v)=\int_T\frac{\nu}{D}\,d\alpha\,d\beta.
\tag{2}
\]

It follows that

\[
\boxed{
\frac{(1-u)(-I_{m,u})+I_m}{vw}
=\int_T\nu\,\frac{(\gamma+\alpha)/v+\beta}{wD^2}\,d\alpha\,d\beta.
}
\tag{3}
\]

The algebra is $\alpha(1-u)+D=\gamma+\alpha+v\beta$. Every term on the right is globally CM: its rates are nonnegative, its affine denominator is positive, and its coefficients are independent of the external variables. The analogous identity with $u,\alpha$ and $v,\beta$ exchanged also holds.

For the physical moment, define

\[
\mathcal W(a,b)=\log a\log b+\zeta_2-\operatorname{Li}_2(a)-\operatorname{Li}_2(b)+\operatorname{Li}_2(ab)\ge0,
\]

\[
D_u(a)=a+u(1-a),\qquad D_v(b)=b+v(1-b).
\]

Its compact square representation is

\[
I_W=\int_0^1\!\int_0^1
\frac{\mathcal W(a,b)}{(1-ab)D_u(a)D_v(b)}\,da\,db.
\]

The same operator simplifies exactly:

\[
\boxed{
\frac{(1-u)(-I_{W,u})+I_W}{vw}
=\int_0^1\!\int_0^1
\frac{\mathcal W(a,b)}{(1-ab)vwD_u(a)^2D_v(b)}\,da\,db.
}
\tag{4}
\]

Here the numerator collapses because $D_u+(1-u)(1-a)=1$. Equations (3) and (4), and their exchanged versions, prove the strengthening

\[
\boxed{-C_{\rm R}\text{ is CM on }(0,\infty)^3.}
\tag{5}
\]

The factors $1-u$ in the original expression do not restrict this particular result to the cube. Their combination with the undifferentiated moment was essential. This does not contradict the negative large-diagonal behavior of $F$, which also includes the subtractions in (1).

## Physical moment on the same triangle

One positive Feynman parameter puts the square measure on $T$. Use

\[
\frac1{D_u(a)D_v(b)}=\int_0^1\frac{dr}{[rD_u(a)+(1-r)D_v(b)]^2},
\]

then set $\alpha=r(1-a)$ and $\beta=(1-r)(1-b)$. The allowed interval is $\alpha<r<1-\beta$, and

\[
\tau(\alpha,\beta;r)=\alpha(1-r)+\beta r-\alpha\beta,
\qquad
\frac{da\,db}{1-ab}=\frac{d\alpha\,d\beta}{\tau}.
\]

Define the positive, external-variable-independent density

\[
\boxed{
\omega(\alpha,\beta)=\int_\alpha^{1-\beta}
\frac{\mathcal W\left(1-\frac\alpha r,1-\frac\beta{1-r}\right)}
{\alpha(1-r)+\beta r-\alpha\beta}\,dr.
}
\tag{6}
\]

Then

\[
\boxed{I_W(u,v)=\int_T\frac{\omega(\alpha,\beta)}{D^2}\,d\alpha\,d\beta.}
\tag{7}
\]

In the open triangle, $\tau>0$. At either integration endpoint, $\mathcal W$ has only logarithmic growth, so (6) is finite. Tonelli justifies the transformation without any boundary subtraction. One must not assign coordinate-face limits of $\omega$ by inserting $\alpha=0$ or $\beta=0$ in the integrand: the moving $r$ endpoint can contribute nonuniformly. No such limit is needed in (6) or (7).

Writing $K_W$ and $K_m$ for the pair operator applied to $I_W$ and $I_m$, respectively, gives

\[
K_W=\int_T\omega\,
\frac{(u+v)D+2u(1-u)\alpha+2v(1-v)\beta}{D^3}\,d\alpha\,d\beta,
\tag{8}
\]

\[
K_m=\int_T\nu\,
\frac{(u+v)D+u(1-u)\alpha+v(1-v)\beta}{D^2}\,d\alpha\,d\beta.
\tag{9}
\]

Thus the physical and Mellin rational terms use precisely the same affine denominator, with only one different denominator power. Formula (8) is useful for combination; (4) is the simpler proof of global CM after the $1/(uvw)$ prefactor.

## Finite boundary formula for the cross term

Introduce $\rho_s=(1-\alpha)^{s-1}(1-\beta)^{-s-1}$ and the vector field

\[
\mathbf V=\frac12\bigl(\alpha(1-\alpha),\beta(1-\beta)\bigr).
\]

Its normal component vanishes on the coordinate faces. On $\gamma=0$ the flux is finite, and for $|\Re s|<1$ the beta integral gives

\[
\int_T\operatorname{div}\frac{\rho_s\mathbf V}{D^2}
=\int_0^1\frac{[(1-\alpha)/\alpha]^s}{[u\alpha+v(1-\alpha)]^2}\,d\alpha
=\frac{\Gamma(1+s)\Gamma(1-s)}{uv}\left(\frac uv\right)^s.
\tag{10}
\]

The $s^2$ coefficient is exactly $Q_\times$, including $\zeta_2$. Direct differentiation gives its interior formula

\[
\boxed{
Q_\times(u,v)=\int_T b_\times(\alpha,\beta;u,v)\,d\alpha\,d\beta,
}
\]

\[
\boxed{
b_\times=
\nu\left[\frac{1+\gamma}{2D^2}
+\frac{(1-u)\alpha(1-\alpha)+(1-v)\beta(1-\beta)}{D^3}\right]
+\frac{\rho_0(\beta-\alpha)L}{2D^2}.
}
\tag{11}
\]

Every summand is nonnegative and pointwise CM for $0<u,v<1$. In particular, $(\beta-\alpha)L\ge0$, and the factors $1-u$ and $1-v$ are nonnegative CM functions on that interval. Formula (11) is a bounded-domain positive representation of the complete cross kernel on exactly the triangle in (2) and (7).

There is no discarded corner term in (10). To justify it, first integrate on $T_\varepsilon=\{\alpha,\beta\ge0:\alpha+\beta\le1-\varepsilon\}$. On its moving face set $\beta=t$, $\alpha=1-\varepsilon-t$. The numerator $\alpha(1-\alpha)+\beta(1-\beta)$ is $O(\varepsilon+t)$ near $t=0$, and has the analogous bound at the other endpoint. Since $D\ge\min(1,u,v)$, the flux, uniformly for $|\Re s|\le\sigma<1$, is dominated after rescaling the interval by

\[
C[z^{-\sigma}+(1-z)^{-\sigma}]
\bigl[1+|\log z|^2+|\log(1-z)|^2\bigr].
\]

This also controls its first two Mellin derivatives. The interior divergence is integrable: near $\alpha=1$, put $q=1-\alpha=\beta+\gamma$. Its worst factor is $q^{\Re s-1}$, while the transverse interval has width $q$; the opposite corner is similar. Dominated convergence yields (10) and (11). By contrast, the radial vector $(\alpha,\beta)$ without the logistic factors has separate nonintegrable corner fluxes; those cannot be dropped.

## Exact common pair kernel

The preceding formulas give a common triangle for the complete rational-plus-cross part of (1), with no univariate constants silently integrated away. Define

\[
\begin{aligned}
\mathcal B(\alpha,\beta;u,v,w)={}&
\omega\bigl[(u+v)D+2u(1-u)\alpha+2v(1-v)\beta\bigr]\\
&+3\nu D\bigl[(u+v)D+u(1-u)\alpha+v(1-v)\beta\bigr]\\
&-uv\Lambda(w)\left[
\nu\left\{\frac{1+\gamma}{2}D+(1-u)\alpha(1-\alpha)+(1-v)\beta(1-\beta)\right\}
+\frac{\rho_0(\beta-\alpha)L}{2}D\right].
\end{aligned}
\tag{12}
\]

Then the full function is

\[
\boxed{
16F=\frac1{uvw}\sum_{\rm cyc}\int_T\frac{\mathcal B(\alpha,\beta;u,v,w)}{D(u,v)^3}\,d\alpha\,d\beta
-\sum_{\rm cyc}\frac{A(w)}{uv}
-\frac{\epsilon}{uvw}\Phi_6(u,v,w).
}
\tag{13}
\]

The scalar term also has a compatible compact measure, obtained by summing the coefficient measure in [the scalar bound](effective-hexagon-bound.md):

\[
\boxed{
\Phi_6(u,v,w)=\int_T\int_0^1
\frac{dh\,d\alpha\,d\beta}
{(\alpha\beta+h\gamma)D(u,v)[1-(1-w)h]}.
}
\tag{14}
\]

This identity follows on the cube by Tonelli summation of nonnegative Taylor terms and extends to all positive variables by the underlying affine integral or analyticity. In (13), the univariate $A(w)$ remains an explicit finite boundary contribution. Its positive ordered HPL measure is recorded in [the counterterm proof](../amplitude-counterterm.md); no absorption of it into (12) has been established.

## A bounded-domain positive remainder

The spectator coefficient has the exact decomposition

\[
R_0(w)=1-w\ell(w)=\sum_{n\ge1}\frac{(1-w)^n}{n(n+1)},
\qquad \Lambda(w)=t_w+4-4R_0(w).
\]

Both $R_0$ and $R_0/w$ are CM on $(0,1)$. Substitution in the full target gives

\[
\boxed{16F=\mathfrak R+4\sum_{\rm cyc}\frac{R_0(w)}wQ_\times(u,v),}
\tag{15}
\]

where every omitted term is retained in the explicit remainder

\[
\mathfrak R=
\frac1{uvw}\sum_{\rm cyc}K_G(u,v)
-\sum_{\rm cyc}\left[\frac{t_w+4}{w}Q_\times(u,v)+\frac{A(w)}{uv}\right]
-\frac{\epsilon}{uvw}\Phi_6.
\tag{16}
\]

The second term in (15) is a proved positive CM remainder on the cube. No sign is asserted for $\mathfrak R$. Its cross coefficient is simpler than the original $\Lambda$, but proving its positivity would be a stronger sufficient statement and must not be inferred from (15).

The scalar comparison from [the scalar-bound note](effective-hexagon-bound.md) may also be used while retaining its exact positive correction:

\[
\frac{(1-u)(1-v)(1-w)}{uvw}B_\Phi
-\frac\epsilon{uvw}\Phi_6\quad\text{is CM on the cube},
\]

\[
B_\Phi=2\zeta_2+\zeta_2(t_u+t_v+t_w)+t_ut_v+t_ut_w+t_vt_w+t_ut_vt_w.
\]

This correction contains essential constant and face contributions. Discarding it when replacing the scalar term by its upper bound creates a substantially stronger remaining inequality; it is not a consequence of the representation.

## Obstruction to pairwise absorption

A fixed $(u,v)$ rational pair cannot absorb its own spectator-dependent cross subtraction. For fixed $u,v>0$,

\[
\frac{K_G(u,v)}{uvw}=O(w^{-1}),\qquad
\frac{\Lambda(w)}wQ_\times(u,v)
\sim\frac{\log(1/w)}wQ_\times(u,v)
\quad(w\to0^+).
\]

Since $Q_\times(u,v)>0$, the difference is eventually negative. This holds even for the full physical-plus-Mellin rational pair. A pointwise nonnegative allocation of each completed cross kernel exclusively to its matching rational pair is therefore impossible. The other two cyclic rational pairs contain the required small-$w$ dependence and must participate.

Even the finite triangle identity is not a termwise domination certificate for the factor-three Mellin part. At $u=v=w=1$, its pair density after subtracting the cross term, before adding the physical density, is

\[
3\,\frac{dK_m}{d\alpha d\beta}-4b_\times
=\rho_0\bigl[(4-2\gamma)L^2/2-2(\beta-\alpha)L\bigr].
\]

At the strict interior point $(\alpha,\beta)=(1/8,1/4)$ this is

\[
\rho_0\log(7/6)\left[\frac{11}{8}\log(7/6)-\frac14\right]<0,
\]

using $\log(7/6)<1/6<2/11$. The three orientations coincide at this external point, so cycling this Mellin-only density does not remove that local negative region. The physical density and the other retained terms in (13) cannot be omitted. This is an auxiliary measure obstruction, not a counterexample to $F$.

## Differentiation and next inequality

All positive measures above are finite at a fixed positive external point. On any compact subset of the positive octant, affine denominators are bounded below by a fixed multiple of their values at that point. Differentiation introduces bounded parameter monomials and additional denominator powers; their ratios are bounded by constants depending only on the compact set and derivative order. The logarithmic weights at the corners are integrable by the bounds used for (10), or by the original positive square and triangle integrals. Dominated convergence therefore applies to every fixed mixed derivative. The bounded factors $1-u$ and $1-v$ in (11) are differentiated by their finite Leibniz rule; they are not extended as positive factors outside the cube.

The concrete remaining measure problem is the complete derivative-stable inequality in (13), including all three cyclic copies, $A(w)/(uv)$, and the scalar term (14). It is equivalent to the full counterterm question and has not been proved. Equation (15) removes an explicit positive bounded-domain remainder if that helps a subsequent comparison. The common triangle (12) makes cyclic parameter rearrangement or a finite boundary-preserving integration by parts possible; the isolated-pair obstruction shows why such a rearrangement must actually mix the orientations.

This route is complementary to [the exact all-index harmonic inequality](effective-series.md). It does not replace that unresolved inequality by an asserted positive density.

# Finite Horn closure for the rung source

Research date: 2026-11-15. The evaluated Dirichlet source factors give a finite differential system driven entirely by the unweighted joint Mellin family. This eliminates the need to treat the source as an unspecified parameter integral. It does not put the auxiliary functions in the supplied pure hexagon basis or identify the weighted candidate with the amplitude. The derivation awaits independent review.

## Auxiliary function

Use the exact kinematic Mellin transform $j(a,b,c;s,t)=\widehat{\mathcal J}(a,b,c;s,t)$ from [the unweighted transform](../joint-mellin/mellin-barnes.md). Set

\[
A=a+s+t,\qquad B=b-t,\qquad C=1-a-b,
\qquad T=A+B+C=1+s.
\]

The [Dirichlet source calculation](dirichlet-source.md) gives

\[
\widehat{\mathcal J_{E_AW}}=j C D(B,T),\qquad
\widehat{\mathcal J_{E_BW}}=j C D(A,T),
\quad D(x,y)=\frac{\psi(y)-\psi(x)}{y-x}.
\]

Define scalar auxiliary functions by their convergent inverse Mellin transforms:

\[
\widehat{Z_A}=jD(B,T),\quad
\widehat{G_A}=j[\psi(T)-\psi(B)],
\]

\[
\widehat{Z_B}=jD(A,T),\quad
\widehat{G_B}=j[\psi(T)-\psi(A)].
\]

All transforms use the same physical branch and normalization as $\mathcal J$. The divided difference is regular when its arguments coincide. Its positive double-integral representation controls $Z_A,Z_B$ on strict real Mellin strips; the digamma factors add only logarithmic growth along the inversion contours.

Write $U=u\partial_u$, $V=v\partial_v$, $W=w\partial_w$ and $\mathscr C=1+U+V$. Since the Mellin transform sends $U,V,W$ to $-a,-b,-c$, respectively, the exact source recovery equations are

\[
\boxed{
(1+s+t+V)Z_A=G_A,\qquad
(1-t+U)Z_B=G_B,
}
\tag{1}
\]

\[
\boxed{
\mathcal J_{E_AW}=\mathscr C Z_A,\qquad
\mathcal J_{E_BW}=\mathscr C Z_B.
}
\tag{2}

The inverse first-order operations in (1) are fixed by the displayed transforms, not by an arbitrary integration constant.

## Closed differential system

Let $L_u(s,t),L_v(s,t),L_w(s,t)$ be the exact [unweighted Horn operators](../joint-mellin/differential.md). Then

\[
\boxed{
L_u G_A=0,\qquad L_v G_A=-V\mathcal J,\qquad L_w G_A=0,
}
\tag{3}
\]

\[
\boxed{
L_u G_B=-U\mathcal J,\qquad L_v G_B=0,\qquad L_w G_B=0.
}
\tag{4}

For example, the unweighted gamma product obeys

\[
\frac{j(a,b+1,c;s,t)}{j(a,b,c;s,t)}
=\frac{b(b-t)}{(a+b)(b+c)}.
\]

The Mellin transform of $L_vG_A$ is consequently

\[
\begin{aligned}
&b(b-t)j\{[\psi(T)-\psi(B)]
-[\psi(T)-\psi(B+1)]\}\\
&\hspace{2em}=b(b-t)j\frac1B=bj
=\widehat{-V\mathcal J}.
\end{aligned}
\]

The shifts in $a$ and $c$ leave this digamma multiplier unchanged, proving the other two equations in (3). Interchanging $A,B$ and $a,b$ proves (4). Equivalently these identities hold on a common convergence strip by integration by parts and then extend analytically. No coproduct operator has been substituted for an ordinary differential operator.

This is a finite source closure: the weighted Horn equations, (1)–(4), and the unweighted Horn system determine the differential problem with the integral boundary data retained.

## Coefficient recursion

Write $J_{pq}=[s^pt^q]\mathcal J$ and $G^A_{pq}=[s^pt^q]G_A$, with negative indices zero. Let $\mathscr L_i=L_i(0,0)$. Equation (3) gives

\[
\begin{aligned}
\mathscr L_uG^A_{pq}
&=U(G^A_{p-1,q}+G^A_{p,q-1}),\\
\mathscr L_vG^A_{pq}
&=-VG^A_{p,q-1}-VJ_{pq},\\
\mathscr L_wG^A_{pq}
&=-WG^A_{p-1,q}.
\end{aligned}
\tag{5}
\]

For $G^B$, the corresponding recursion is

\[
\begin{aligned}
\mathscr L_uG^B_{pq}
&=U(G^B_{p-1,q}+G^B_{p,q-1})-UJ_{pq},\\
\mathscr L_vG^B_{pq}
&=-VG^B_{p,q-1},\\
\mathscr L_wG^B_{pq}
&=-WG^B_{p-1,q}.
\end{aligned}
\tag{6}
\]

Thus all inhomogeneous unweighted inputs needed through quadratic Mellin order are already known. The remaining issue is the function space of the auxiliary solutions and their recovery through (1)–(2), not an unknown parameter-integral source.

## Source difference

The difference cancels $\psi(T)$ exactly:

\[
\boxed{
G_A-G_B=
\left[\partial_t+\psi(1+t)-\psi(1-s-t)\right]\mathcal J.
}
\tag{7}
\]

Indeed $\partial_t\log j=\psi(A)-\psi(B)-\psi(1+t)+\psi(1-s-t)$. Since the Euler factors in (1)–(2) commute, (7) gives

\[
\boxed{
(1+s+t+V)\mathcal J_{E_AW}
-(1-t+U)\mathcal J_{E_BW}
=\mathscr C\left[\partial_t+\psi(1+t)-\psi(1-s-t)\right]\mathcal J.
}
\tag{8}
\]

This identity is suitable for direct elimination of the two sources from the weighted Horn equations. It retains the gamma-normalization terms, including their contribution to quadratic moments.

## Direct source equation

The elementary rung equation gives one further finite closure directly for the original sources:

\[
E_AE_BW(A,B)=\frac{AB}{A+B+AB}
=\frac{\alpha_4}{\alpha_3+\alpha_4+\alpha_5}=:Q.
\]

In the final Dirichlet integral, $Q$ is the third simplex coordinate. Its expectation is $C/T$, so

\[
\boxed{\mathcal J_Q=\frac{\mathscr C}{1+s}\mathcal J.}
\tag{9}
\]

Set $\mathcal A=\mathcal J_{E_AW}$, $\mathcal B=\mathcal J_{E_BW}$, $X=u(1+U+W)$, $Y=v(1+V+W)$, and $\mathcal K=UV-UY-VX$. Apply the weighted Horn identities to $E_AW$. Their only new unknown source is $\mathcal A_2=\mathcal J_{E_A^2W}$:

\[
L_u\mathcal A=(X-U)\mathcal A_2+X\mathcal J_Q,
\qquad
L_v\mathcal A=Y\mathcal A_2+(Y-V)\mathcal J_Q.
\]

Since $Y$ commutes with $X-U$, eliminating $\mathcal A_2$ is exact and gives

\[
\boxed{[Y L_u+(U-X)L_v]\mathcal A=-\mathcal K\mathcal J_Q.}
\tag{10}
\]

The analogous elimination of $\mathcal J_{E_B^2W}$ yields

\[
\boxed{[(Y-V)L_u-X L_v]\mathcal B=\mathcal K\mathcal J_Q.}
\tag{11}
\]

Both sources also satisfy $L_w\mathcal A=L_w\mathcal B=0$. Equations (9)–(11) require no new auxiliary source and preserve the full parameter dependence. Their right-hand sides contain only the known unweighted family. Like the other closed equations, they require the physical integral data when selecting solutions; they are not a completeness theorem for a pure-basis ansatz.

## Basis limitation

The separate auxiliaries are more general than the already identified joint moments. At $s=t=0$, a combination $aJ_{10}+bJ_{01}$ has Horn sources $((a+b)U\Phi_6,-bV\Phi_6,-aW\Phi_6)$. It cannot reproduce $(0,-V\Phi_6,0)$, the source vector of $G_A(0,0)$. Thus the two known pure odd weight-four directions alone do not solve even the first auxiliary problem.

This does not exclude the physical weighted kernel. Products, additional algebraic terms, or an enlarged auxiliary function space may be needed before their contributions combine in the weighted equation. In particular, (3)–(8) are not a proof that a nonzero primitive coproduct occurs, and the raw positive kernel's CM property does not remove this identification gap.

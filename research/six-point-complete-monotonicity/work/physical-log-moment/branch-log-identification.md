# Logarithmic lift and the physical odd weight-four span

Research date: 2026-11-15. The actual logarithmic lift $\sqrt\Delta H_{\log}$ is **not** a constant linear combination of the three source-normalized $F_1$ functions and the three products $\widetilde\Phi_6\log u_i$. A complete leading-power calculation proves this full-function obstruction, including the essential $\zeta_3$ terms. Thus the missing third odd weight-four class cannot be identified with this lift merely from its dimension or parity. The lift nevertheless satisfies the physical odd soft-vanishing condition, so the obstruction does not by itself locate a failed first-entry or alphabet constraint.

This result does not invalidate [the weighted homogeneous-branch argument](branch-source.md): that argument requires a pure algebraic MPL lift of bounded weight, not its membership in the physical first-entry hexagon space.

## Actual lift and its normalization

The positive scalar lift is

\[
H_{\log}=2\int d\mu_\alpha\,
\frac{\log(1+\alpha_4/\alpha_3)+\log(1+\alpha_4/\alpha_5)}{F^3}.
\]

Its exact zero-parameter kinematic Mellin transform is

\[
\widehat H_{\log}=G_0(a,b,c)[\pi\cot(\pi a)+\pi\cot(\pi b)],
\]

\[
G_0=\Gamma(a)^2\Gamma(b)^2\Gamma(c)^2
\Gamma(1-a-b)\Gamma(1-a-c)\Gamma(1-b-c).
\tag{1}
\]

This follows from the Dirichlet expectation
$\psi(1-b)-\psi(a)+\psi(1-a)-\psi(b)$ and the reflection identity. It fixes the physical branch and all constants; no boundary term is chosen to fit a candidate.

Put $x=-\log u$, $y=-\log v$, $z=-\log w$. Triple Mellin residues at $a=b=c=0$ give the complete leading-power polynomial

\[
\boxed{
\begin{aligned}
H_{\log}\big|_{\rm LP}={}&\frac12xy z(x+y)\\
&+\zeta_2\left[\frac{x^2+y^2}{2}+2xy+(x+y)z\right]
+\zeta_3(x+y+2z)+2\zeta_2^2.
\end{aligned}}
\tag{2}
\]

Since $\sqrt\Delta=1+O(u+v+w)$, this is also the leading-power polynomial of $\sqrt\Delta H_{\log}$. The [exact residue script](branch-log-identification.py) and [its output](branch-log-identification.json) preserve the calculation. Only gamma-log degree four and $\pi\cot(\pi a)=a^{-1}-2\zeta_2a-2\zeta_4a^3+\cdots$ are needed. It is a finite symbolic residue computation, not a numerical scan or a functional fit.

## Full source definition of F1

The author source [R63.tex, Appendix B](source/1308.2276v2/README.md), from arXiv:1308.2276v2, defines $F_1(u,v,w)$ with its full $\{3,1\}$ coproduct. It is symmetric in $v,w$ and has

\[
F_1^{1-u}=\widetilde\Phi_6,
\quad F_1^u=F_1^v=F_1^w=F_1^{1-v}=F_1^{1-w}=0,
\]

\[
F_1^{y_u}=-2H_3^u+2\zeta_3,
\]

\[
F_1^{y_v}=-2H_3^u-2H_{2,1}^w
+\log w\,[H_2^u-H_2^v-H_2^w+2\zeta_2]+2\zeta_3,
\]

with $F_1^{y_w}$ obtained by exchanging $v,w$. The HPL arguments are $1-u_i$, so $H_2^u\to\zeta_2$ and $H_3^u,H_{2,1}^u\to\zeta_3$ at the origin. The source fixes the full functions, including their zeta-valued entries, with the stated Euclidean parity-odd boundary condition.

On the positive origin branch $y_u=u[1+O(u+v+w)]$, and cyclically. The rational $(1-u)$ entry is power suppressed there. Consequently the full leading-power derivatives integrate to

\[
\boxed{
F_1(u,v,w)\big|_{\rm LP}=\zeta_2 yz+2\zeta_3(y+z)+\kappa,
}
\tag{3}
\]

where $\kappa$ is its fixed, but here unevaluated, constant leading term. Cyclic permutation gives the other two polynomials with the same constant. Crucially, the coefficient of $\zeta_3(y+z)$ follows from the retained $+2\zeta_3$ coproduct entries. It cannot be altered without changing the author-defined functions. No value of $\kappa$ affects the obstruction below.

Also

\[
\widetilde\Phi_6\big|_{\rm LP}=xyz+\zeta_2(x+y+z).
\tag{4}
\]

## Exact span obstruction

Consider the proposed full physical odd weight-four span

\[
\mathscr V=\operatorname{span}_{\rm constants}\{
F_1(u,v,w),F_1(v,w,u),F_1(w,u,v),
\widetilde\Phi_6\log u,\widetilde\Phi_6\log v,\widetilde\Phi_6\log w\}.
\]

The quartic logarithms in (2) force the three product coefficients to be $-1/2,-1/2,0$. After subtracting those products, matching the quadratic $\zeta_2$ logarithms forces the $F_1$ coefficients to be $1/2,1/2,1$. Thus the only possible candidate is

\[
\mathcal T=
\frac12F_1(u,v,w)+\frac12F_1(v,w,u)+F_1(w,u,v)
-\frac12\log(uv)\widetilde\Phi_6.
\tag{5}
\]

Its remaining linear-log coefficient is $\zeta_3(3x+3y+2z)$, whereas (2) has $\zeta_3(x+y+2z)$. Therefore

\[
\boxed{
\left(\sqrt\Delta H_{\log}-\mathcal T\right)\big|_{\rm LP}
=-2\zeta_3(x+y)+\text{constant}\ne\text{constant}.
}
\tag{6}
\]

No boundary constant can repair this nonzero logarithmic discrepancy. Hence $\sqrt\Delta H_{\log}\notin\mathscr V$. This is an actual full-function exclusion of the proposed source-normalized span, independent of a dimension count. It does not determine the primitive symbol of the lift: the discrepancy already involves a period times a lower-weight logarithm, and leading-power data do not fix an entire symbol.

## Soft-vanishing condition

The discrepancy in (6) resembles the leading power of $2\zeta_3\log(y_u y_v)$. It would be incorrect to promote that resemblance to an identity. The actual lift passes a stronger boundary check that excludes repair by those logarithms alone.

Use its ordered representation

\[
H_{\log}=\int_{A,B>0}\frac{\log(1+A)+\log(1+B)}{A+B+AB}
k((1+uA)(1+vB),w)\,dA\,dB.
\]

For $0<w<1/2$ and $q\ge1$,

\[
0<k(q,w)\le\frac{2[\log q+\log(1/w)]}{q}.
\]

Uniformly for $u$ in a compact positive interval around one and for $0<v<1/2$, this implies

\[
\boxed{H_{\log}(u,v,w)=O\left((1+\log(1/v))^2(1+\log(1/w))\right).}
\tag{7}
\]

For the bound, split the $B$ integral at one. On $B<1$, use $S\ge A+B$; the numerator vanishes linearly at the joint small corner and grows only logarithmically at large $A$, so the integral is uniformly finite up to the explicit $\log(1/w)$. On $B\ge1$, use $S\ge B(1+A)$ and $1+uA\ge c(1+A)$. The $A$ integral of the resulting logarithmic powers over $(1+A)^2$ is finite. The remaining $B$ integral is bounded by

\[
C\int_1^\infty
\frac{[1+\log(1+B)][1+\log(1/w)+\log(1+vB)]}
{B(1+vB)}\,dB,
\]

which has the order in (7) after splitting at $B=1/v$.

In the soft limit $y_u\to1$ with generic fixed positive $y_v,y_w$ in the Euclidean region, $u=1+O(\varepsilon)$, $v,w=O(\varepsilon)$, and $\sqrt\Delta=O(\varepsilon)$. Thus

\[
\sqrt\Delta H_{\log}=O(\varepsilon\log^3\varepsilon)\longrightarrow0.
\]

The physical $F_1$ functions and the products in (5) also vanish in this limit. But $2\zeta_3\log(y_u y_v)$ tends to $2\zeta_3\log y_v$, which is generically nonzero. Therefore (6) cannot be repaired solely by that period-valued odd-log term and a constant. This soft test does not establish the complete first-entry condition; it only excludes that particularly simple proposed correction.

## Consequence

The logarithmic lift remains a valid low-weight homogeneous lift in the larger pure algebraic MPL space, as needed in the weighted branch classification. It is not a justified replacement for the third physical $F_1$ class. A full coproduct or symbol calculation would still be needed to decide whether its extra content uses nonphysical first entries within the nine-letter alphabet, additional letters, or a combination of both. The positive-octant analyticity and the soft-vanishing bound do not answer that question by themselves.

The complete odd basis imported from the primary source remains necessary for the weighted-function fit. The present exclusion only prevents identifying one auxiliary integral with the missing basis element without the required functional evidence.

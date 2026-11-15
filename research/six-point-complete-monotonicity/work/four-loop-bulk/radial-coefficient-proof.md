# Arbitrary radial coefficient

The radial kernels admit closed formulas at every transverse index. Their mixed coefficients reduce to three matrices with positive scalar prefactors, and every fixed nonzero transverse sector of the physical four-loop amplitude has a finite representation by \(t^pH_w(t)\), with \(0\le p\le i+j\) and \(|w|\le7\). These are structural identities, not a positivity theorem for the resulting amplitude coefficients. No coefficient scan is used.

## Inverse root

Use

\[
u=1-\alpha t,\quad v=1-\beta t,\quad w=1-t,\quad
x=1-t,\quad S=1-\alpha-\beta,\quad R^2=S^2-4\alpha\beta x,
\]

with \(R=1\) at \(\alpha=\beta=0\). The exact radial kernels follow from the [ordinary differential](../four-loop-kernel/ordinary.wl) and are derived in [the first-sector note](../four-loop-bulk-line/kernel-proof.md).

Expand

\[
R^{-1}=\sum_{m\ge0}\binom{2m}{m}
\frac{(\alpha\beta x)^m}{(1-\alpha-\beta)^{2m+1}}.
\]

Coefficient extraction gives, for \(i,j\ge0\),

\[
\boxed{r_{ij}(x):=[\alpha^i\beta^j]R^{-1}
=\sum_{m=0}^{\min(i,j)}
\frac{(i+j)!}{(m!)^2(i-m)!(j-m)!}\,x^m.}
\]

Set any coefficient with a negative index to zero.

## Bracket and collapse

The \(y_u\) kernel is

\[
K_{y_u}=-\frac{\alpha(1-\alpha+\beta)}{(1-\alpha t)R}.
\]

For \(i\ge1\),

\[
[\alpha^i\beta^j]K_{y_u}
=-\sum_{q=0}^{i-1}t^q
\bigl(r_{i-1-q,j}-r_{i-2-q,j}+r_{i-1-q,j-1}\bigr).
\]

Write \(b_{a,j}=r_{a,j}-r_{a-1,j}+r_{a,j-1}\). If \(j>0\), the factorial coefficients satisfy

\[
\boxed{[x^m]b_{a,j}
=\frac{2j(a+j-1)!}{(m!)^2(a-m)!(j-m)!}>0,
\qquad0\le m\le\min(a,j).}
\]

Indeed, relative to the coefficient of \(r_{a,j}\), the two shifted coefficients have factors \((a-m)/(a+j)\) and \((j-m)/(a+j)\); the signed combination has factor \(2j/(a+j)\). For \(j=0\), \(b_{a,0}=\delta_{a0}\). This proves coefficientwise nonnegativity of the bracket in \(x=1-t\), including the pure-index exception. It immediately gives the one-sided degree bound \(\deg_tK_{y_u,ij}\le i-1\).

The full convolution collapses further. First, from \(K_{y_w}=S/(xR)\),

\[
K_{y_w,00}=\frac1x,\qquad
K_{y_w,i0}=K_{y_w,0j}=0\quad(i,j>0),
\]

and, for \(i,j\ge1\),

\[
\boxed{K_{y_w,ij}(x)=
2\sum_{m=1}^{\min(i,j)}
\frac{(i+j-1)!}{(m-1)!m!(i-m)!(j-m)!}\,x^{m-1}.}
\]

The numerator subtraction \(r_{ij}-r_{i-1,j}-r_{i,j-1}\) multiplies the coefficient of \(x^m\) by \(2m/(i+j)\), proving this identity directly.

To recover the other two kernels without an alternating convolution, differentiate the exact rational expressions. With \(\alpha,x\) held fixed,

\[
\beta\partial_\beta(-K_{y_u})
=\partial_x(xK_{y_w})
=\frac{2\alpha\beta S}{R^3}.
\]

For example, differentiating \(-K_{y_u}=\alpha(1-\alpha+\beta)/((1-\alpha t)R)\) uses

\[
R^2+(1-\alpha+\beta)(S+2\alpha x)
=2S(1-\alpha t).
\]

Therefore \(-K_{y_u,ij}=j^{-1}\partial_x(xK_{y_w,ij})\) for \(j\ge1\); the exchanged identity gives \(-K_{y_v,ij}=i^{-1}\partial_x(xK_{y_w,ij})\).

Let \(N=i+j\) and

\[
h_{ij}(x)=\sum_{r=0}^{\min(i,j)-1}
\binom{i-1}{r}\binom{j-1}{r}x^r.
\]

For every \(i,j\ge1\), the closed forms are

\[
\boxed{
\begin{aligned}
-K_{y_u,ij}&=\frac{2i}{N}\binom Ni\,h_{ij}(x),\\
-K_{y_v,ij}&=\frac{2j}{N}\binom Ni\,h_{ij}(x),\\
K_{y_w,ij}&=\frac{2ij}{N}\binom Ni
\sum_{r=0}^{\min(i,j)-1}\frac1{r+1}
\binom{i-1}{r}\binom{j-1}{r}x^r.
\end{aligned}}
\]

All coefficients in these three displayed polynomials are strictly positive. Their degree in either \(x\) or \(t\) is exactly \(\min(i,j)-1\), because their highest coefficient is nonzero. This sharpens both requested one-sided bounds. The remaining pure cases are

\[
K_{y_u,i0}=-t^{i-1},\quad K_{y_u,0j}=0,
\qquad
K_{y_v,0j}=-t^{j-1},\quad K_{y_v,i0}=0.
\]

## Matrix form

Let \(M_\ell\) be the supplied letter matrices acting on the weight-graded basis. At zero transverse degree,

\[
K_{00}(t)=\frac{A}{t}+\frac{B}{1-t},\qquad
A=M_{1-u}+M_{1-v}+M_{1-w},\quad B=-M_w+M_{y_w}.
\]

At nonzero pure degree,

\[
K_{i0}(t)=-t^{i-1}(M_u+M_{y_u}),\qquad
K_{0j}(t)=-t^{j-1}(M_v+M_{y_v}).
\]

At mixed degree \(i,j\ge1\),

\[
\boxed{K_{ij}(t)=\sum_{r=0}^{\min(i,j)-1}
\frac2{i+j}\binom{i+j}{i}\binom{i-1}{r}\binom{j-1}{r}(1-t)^r
\left[-iM_{y_u}-jM_{y_v}+\frac{ij}{r+1}M_{y_w}\right].}
\]

Positive scalar prefactors do not assert positivity of the matrix combination in brackets.

## Finite function space

For a fixed transverse pair \((i,j)\), write the source's regular Euclidean solution as \(F_{ij}^{(W)}(t)=[\alpha^i\beta^j]G^{(W)}\). Its differential only uses weight \(W-1\), kernels of transverse degree zero with denominators \(t\) or \(1-t\), and nonzero-degree polynomial kernels of degree at most their transverse degree minus one.

The following integration rules prove closure by induction on weight:

* Integrating \(t^pH_w/t\) or \(t^pH_w/(1-t)\) keeps polynomial powers at most \(p\) and increases HPL word length by at most one.
* Integrating \(t^dH_w\), with \(d\ge0\), produces powers at most \(d+1\) and does not increase HPL word length.

For the second assertion, integration by parts removes the leading letter. A leading zero leaves another polynomial-kernel integral; a leading one uses

\[
\frac{t^{d+1}}{1-t}=\frac1{1-t}-\sum_{r=0}^d t^r,
\]

so the new \(I_1\) term restores at most the letter just removed. The recursion terminates at the empty word. These rules introduce no negative polynomial powers.

At total transverse degree \(D=i+j\), a source sector of degree \(D-d\) multiplied by a nonzero kernel of degree at most \(d-1\) therefore integrates to polynomial powers at most \(D\). Boundary values have no transverse dependence at \(t=0\). Every nonzero transverse sector must consequently contain at least one polynomial-kernel integration, which does not increase HPL word length. The physical weight-eight sector thus admits

\[
\boxed{[\alpha^i\beta^j]\mathcal E^{(4)}
\in\operatorname{span}\{t^pH_w(t):0\le p\le i+j,\ |w|\le7\},
\qquad i+j>0.}
\]

The coefficients can contain the supplied zeta boundary constants. The zero transverse sector has the usual bound \(|w|\le8\). For the regular solution, integration constants are fixed by the original Euclidean boundary data; spurious \(\log t\) terms cancel. Equivalently, trailing-zero HPLs can be shuffle-reduced and regularity removes the remaining logarithmic pieces, leaving the empty word and words ending in one.

## All-index recurrence

Write \(K_{ij}(t)=\sum_dK_{ij,d}t^d\) when \(i+j>0\), and let \(f_{ij,n}\) be the coefficient of \(\alpha^i\beta^jt^n\) in the full basis vector. Then

\[
\begin{aligned}
((n+1)I-A)f_{ij,n+1}
={}&B\sum_{m=0}^nf_{ij,m}\\
&+\sum_{\substack{0\le a\le i,\ 0\le b\le j\\a+b>0}}
\sum_{d=0}^{n}K_{ab,d}f_{i-a,j-b,n-d}.
\end{aligned}
\]

The initial data are \(f_{00,0}=G(1,1,1)\), \(f_{ij,0}=0\) for \(i+j>0\), with compatibility \(Af_{ij,0}=0\). Since \(A\) strictly lowers weight, \(A^9=0\) through weight eight, and

\[
((n+1)I-A)^{-1}=\frac1{n+1}\sum_{q=0}^{8}\left(\frac A{n+1}\right)^q.
\]

This is an exact finite recurrence for every nonnegative integer index, without a discriminant denominator.

For a fixed-sector HPL representation, scalar coefficient generation is still simpler:

\[
a_{\varnothing}(n)=\delta_{n0},\qquad
a_{0w}(n)=\frac{a_w(n)}n,\qquad
a_{1w}(n)=\frac1n\sum_{m=0}^{n-1}a_w(m)\quad(n\ge1).
\]

If the sector is \(\sum_{p,w}C_{ijpw}t^pH_w(t)\), the ordinary amplitude Taylor coefficients satisfy

\[
[\alpha^i\beta^j]\mathcal E^{(4)}(1-\alpha t,1-\beta t,1-t)
=t^{i+j}\sum_{n\ge0}c_{i,j,n}t^n,
\qquad
c_{i,j,n}=\sum_{p,w}C_{ijpw}a_w(n+i+j-p).
\]

These identities preserve the prescribed \(\mathcal E^{(4)}=\mathtt{euvw[4]}/16\) normalization. They establish a finite exact function space and coefficient engine for any fixed transverse indices; the signs of the resulting combinations require an additional argument.

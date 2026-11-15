# Physical weighted origin branch

Research date: 2026-11-15. The exact weighted Mellin transform gives a normal-crossing power-log expansion for every fixed Mellin coefficient and explicit complete leading-power data for the zero moment and aligned first moment. The calculation below is a Laurent-residue derivation, not a numerical fit or a sign scan. Its boundary data complement [the full source-block classification](branch-source.md); they do not make the weaker pair of necessary equations $D_3+L_w$ uniquely solvable.

## Coordinate pole structure

The [physical transform](mellin-transform.md) is

\[
\widehat H(a,b,c;s,t)=\widehat{\mathcal J}(a,b,c;s,t)
\mathcal R(A,B,C),
\quad A=a+s+t,\quad B=b-t,\quad C=1-a-b,\quad T=1+s.
\]

The full rung factor in [the Dirichlet reduction](dirichlet-source.md) is

\[
\mathcal R=[\psi(A)-\psi(T)][\psi(B)-\psi(T)]-\psi_1(T)
+\mathcal D(A,T)+\mathcal D(B,T)-\zeta_2,
\]

\[
\mathcal D(A,T)=\sum_{n\ge1}\frac{(T-A)_n}{(T)_n n^2}.
\]

The marginal obeys the exact contiguity relation

\[
\boxed{
\mathcal D(A+1,T)-\mathcal D(A,T)
=-\frac{\psi(A+1)-\psi(T)}{A+1-T}.
}
\tag{1}
\]

To derive it, use $(x-1)_n-(x)_n=-n(x)_{n-1}$ in the series difference. The resulting beta integral has one logarithm; differentiating that beta integral gives the displayed divided digamma. The apparent singularity at $A+1=T$ is removable.

For $T$ near one, $\mathcal D(A,T)$ is regular at $A=0$, with value $\zeta_2$. Its only poles as a function of $A$ are simple poles at $A=-N$, $N\ge1$, with residues

\[
\boxed{\operatorname*{Res}_{A=-N}\mathcal D(A,T)
=\psi(T+N)-\psi(T).}
\tag{2}
\]

One direct justification uses the normalized beta integral of $\operatorname{Li}_2(1-p)$. At $p=0$,

\[
\operatorname{Li}_2(1-p)
=\zeta_2+\sum_{n\ge1}p^n\left(\frac{\log p}{n}-\frac1{n^2}\right).
\]

Subtract finitely many endpoint terms before continuation in $A$. The logarithmic terms give double beta-integral poles, and the zero of $1/\Gamma(A)$ reduces them to simple poles. At $p=1$ the dilogarithm has an ordinary Taylor series, and the zeros of $1/\Gamma(T-A)$ cancel the corresponding simple beta poles. Formula (1), starting from the regular neighborhood of $A=0$, fixes the residues in (2). It also controls the finite parts and their parameter derivatives by finite polygamma sums.

Therefore the rung factor adds no new left-hand oblique Mellin pole hyperplane. It increases the orders on the existing shifted coordinate families

\[
a+s+t=-N,\qquad b-t=-N,
\]

while the ordinary $a=-N,b=-N,c=-N,c-s=-N$ families and the right-hand pair-sum gamma poles remain those of the unweighted transform. The rung factor has at most one pole in each of $A,B$ separately; their product may occur.

Closing the Mellin contours toward the origin thus gives nonnegative integer powers, multiplied by the same small parameter-dependent coordinate powers as in the unweighted branch. At each fixed total Mellin degree $m$, coalescing coordinate poles produce logarithmic degree at most $m+5$. The extra residues and finite parts grow at most polynomially, with logarithmic factors, by (1)–(2). They do not change the geometric binomial bounds of the unweighted residue series. Hence a sufficiently small common origin polydisk has a convergent normal-crossing expansion, with termwise fixed-order differentiation on compact punctured subdomains. One may take a strict subpolydisk of $|u|,|v|,|w|<1/4$.

This establishes the solution class required by the weighted source-block argument. It does not assert that the leading polynomial of $H$ alone fixes its two separate source components.

## Aligned physical Mellin multiplier

Set $s=0$ and expand in $t$. Then $T=1$, $A=a+t$, $B=b-t$. The closed Dirichlet factor is

\[
R_t=\frac12\left[\psi_1(a+t)+\psi_1(b-t)
-(\psi(a+t)-\psi(b-t))^2\right]-3\zeta_2.
\]

At zero parameters put

\[
G_0=\Gamma(a)^2\Gamma(b)^2\Gamma(c)^2
\Gamma(1-a-b)\Gamma(1-a-c)\Gamma(1-b-c),
\quad d=\psi(a)-\psi(b).
\]

The exact transforms of $h_{00}=H(0,0)$ and $h_{01}=[t]H(0,t)$ are

\[
\widehat h_{00}=G_0R_0,
\]

\[
\boxed{
\widehat h_{01}=G_0\left[
\frac{\psi_2(a)-\psi_2(b)}2
-\frac d2\{\psi_1(a)+\psi_1(b)+d^2\}-3\zeta_2d
\right].
}
\tag{3}
\]

The $dR_0$ term from differentiating the normalized gamma product is included in (3). Dropping it would change even the highest logarithmic coefficient.

## Complete leading-power polynomial

Put $x=\log(1/u)$, $y=\log(1/v)$, $z=\log(1/w)$. Taking the triple residue at $a=b=c=0$ in (3) gives

\[
\begin{aligned}
20h_{00}\big|_{\rm LP}={}&5x^2y^2z
+10\zeta_2[x^2y+x^2z+xy^2+2xyz+y^2z]\\
&+10\zeta_3[x^2+y^2-2xz-2yz]
+\zeta_2^2[40x+40y+42z],
\end{aligned}
\tag{4}
\]

\[
\boxed{
\begin{aligned}
h_{01}\big|_{\rm LP}=\frac{y-x}{30}\Bigl\{
&5x^2y^2z
+10\zeta_2[x^2y+x^2z+xy^2+y^2z]-5\zeta_2xyz\\
&+10\zeta_3[x^2+y^2-2xy]
+\zeta_2^2[3x+3y+57z]+90\zeta_2\zeta_3
\Bigr\}.
\end{aligned}}
\tag{5}
\]

The first polynomial has weight five and the second has weight six. The aligned first moment is antisymmetric under $u\leftrightarrow v$, as is manifest in (5). Its highest logarithmic term is $x^2y^2z(y-x)/6$; the zeta-valued terms in the same equation are part of the physical branch data and are not optional homogeneous corrections.

The retained [residue script](branch-origin.py) performs this finite symbolic computation and saves [the exact polynomials](branch-origin.json). It uses

\[
G_0=\frac1{a^2b^2c^2}\exp\left\{
\sum_{n\ge2}\frac{\zeta_n}{n}
\left[2(-1)^n(a^n+b^n+c^n)+(a+b)^n+(a+c)^n+(b+c)^n\right]\right\}.
\]

Only total gamma-log degree six is required for (4)–(5). A Laurent monomial $a^ib^jc^k$ multiplying the displayed $a^{-2}b^{-2}c^{-2}$ contributes

\[
\frac{x^{1-i}y^{1-j}z^{1-k}}{(1-i)!(1-j)!(1-k)!}
\]

when $i,j,k\le1$, and contributes zero otherwise. This is direct Mellin inversion of $u^{-a}v^{-b}w^{-c}$. The code performs no kinematic continuation, numerical quadrature, coefficient sign test, or fit to a proposed pure basis.

## Use in identification

Equations (4)–(5) fix physical leading-power data through the aligned first moment. The transverse first moment has not been evaluated in this note; exchange symmetry fixes its antisymmetric part but not its complete leading polynomial.

For a complete branch comparison, the candidate must extend to the separate source functions and satisfy the additional contiguity closure and source-difference relation in [branch-source.md](branch-source.md), as well as all three weighted Horn equations. That full block has explicit low-weight homogeneous lifts. A candidate satisfying only $D_3+L_w$ need not satisfy those stronger conditions, even if its leading polynomial agrees with (5). The new data should therefore be used to normalize an already verified full-block solution or to reject a proposed candidate, rather than to assume uniqueness of the weaker system.

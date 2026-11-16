# Uniform leading tensor at the density origin

For every fixed pair of positive integers $i,j$, the actual four-loop density has the exact leading asymptotic

$$
\boxed{\mathcal W_{ij}(r)
=\frac{13}{640\,ij}\log^5\frac1r
+O_{i,j}\!\left(\log^4\frac1r\right),\qquad r\downarrow0.}
\tag{1}
$$

Thus each fixed density is positive sufficiently close to this endpoint. The leading coefficient is uniform as a formula in the indices; a common positive endpoint radius for all indices is not proved. The new result uses the exact source connection and the already established rational coefficient of $\mathcal W_{11}$, with no density samples or coefficient scans. The derivation awaits independent review.

## Cut convention and state

Use the [joint density generating function](density-generating.md),

$$
\mathscr W(x,y;r)=
\frac{\mathcal E^{(4)}(1-x,1-y,1-1/r-i0)
-\mathcal E^{(4)}(1-x,1-y,1-1/r+i0)}{2\pi i},
$$

$$
\mathcal W_{ij}(r)=[x^iy^j]\mathscr W(x,y;r).
$$

Let $\mathbf F$ be the analogous vector of raw source-function discontinuities, before dividing odd states by the normalized Gram root. Every matrix below is an unchanged exact rational coproduct matrix. The target projection is the supplied $\mathtt{euvw}[4]/16$.

Set

$$
Q=(1-r(x+y))^2+4r(1-r)xy,\qquad R=\sqrt Q,
\qquad R(0,0;r)=1.
$$

Near $r=x=y=0$, $R=1+O(r)$ is analytic and nonzero. The raw and normalized odd states therefore have the same leading-power endpoint coefficients. Working with raw pure states makes the absence of rational transverse prefactors transparent.

## Regular singularity with analytic transverse parameters

At fixed $u=1-x$, $v=1-y$, direct contraction of the ordinary alphabet gives the exact equation

$$
\begin{aligned}
r\partial_r\mathbf F={}&\Bigg[
\frac{M_w}{r-1}-M_{1-w}
+\frac{1+r(x-y)}R M_{y_u}
+\frac{1+r(y-x)}R M_{y_v}\\
&\hspace{27mm}
+\frac{1+r(x+y-2)}{(r-1)R}M_{y_w}
\Bigg]\mathbf F.
\end{aligned}
\tag{2}
$$

In particular, the residue at $r=0$ is the constant nilpotent matrix $-A_w$, where

$$
A_w=M_w+M_{1-w}-M_{y_u}-M_{y_v}+M_{y_w}.
\tag{3}
$$

All other coefficients in (2) are analytic in $r,x,y$ on a sufficiently small common polydisk. There are no $1/x$ or $1/y$ factors in this radial equation. The local transverse germ is the analytic germ used by the exact radial projection; continuation around the $w$ cut retains that germ near $x=y=0$, where the Gram root is nonzero.

The finite weight-triangular system proves the parameter-uniform regular-singular expansion directly. At each weight, integrate lower-weight terms of the form $r^{m-1}\log^p r$; the analytic coefficient expansions converge uniformly on smaller transverse disks. The density of the weight-zero constant vanishes. Consequently a source state of weight $w$ has a locally uniform expansion

$$
\mathbf F_w(x,y;r)
=\sum_{p=0}^{w-1}\mathbf f_{w,p}(x,y)L^p
+O_\rho\bigl(r(1+L)^{w-1}\bigr),
\qquad L=-\log r,
\tag{4}
$$

with every $\mathbf f_{w,p}$ analytic for $|x|,|y|<\rho$, for some fixed $\rho>0$. This argument excludes negative powers of $r$ and an unaccounted transverse boundary layer in the germ. It also justifies extracting any fixed transverse Taylor coefficient from the leading-power expansion.

The leading polynomial satisfies $\partial_L\mathbf F_{\rm LP}=A_w\mathbf F_{\rm LP}$. Thus it can be written as $e^{LA_w}$ acting on an endpoint-constant vector that may still depend on $x,y$. All powers truncate because the source matrices lower weight.

## Separated transverse connection

As $w\to-\infty$ on the fixed cut, the parity letters have the leading logarithms

$$
\begin{aligned}
\log y_u&=\log u+\log(1-v)-\log(-w)+\text{constant phase}+O(1/w),\\
\log y_v&=\log v+\log(1-u)-\log(-w)+\text{constant phase}+O(1/w),\\
\log y_w&=\log(-w)-\log(1-u)-\log(1-v)
+\text{constant phase}+O(1/w).
\end{aligned}
$$

Only their differentials are used, so the constant phases do not enter the transverse connection. Define

$$
\begin{aligned}
A_u&=M_u+M_{y_u},&
B_u&=M_{1-u}+M_{y_v}-M_{y_w},\\
A_v&=M_v+M_{y_v},&
B_v&=M_{1-v}+M_{y_u}-M_{y_w}.
\end{aligned}
$$

Every coefficient of the leading $r$-polynomial obeys

$$
\partial_x\mathbf f_p=
\left(\frac{B_u}{x}-\frac{A_u}{1-x}\right)\mathbf f_p,
\qquad
\partial_y\mathbf f_p=
\left(\frac{B_v}{y}-\frac{A_v}{1-y}\right)\mathbf f_p.
\tag{5}
$$

The matrices are constant. Flatness of the limiting source connection supplies compatibility of these separated equations and with $A_w$. Integrating along an $x$ segment and then a $y$ segment therefore expresses every component as a finite tensor sum of ordinary HPLs in $x$ and $y$, with the physical endpoint constants retained.

No rational prefactor is introduced by (5). Each integration consumes one source-weight step and uses only $dx/x$, $dx/(1-x)$ or their $y$ counterparts. Analyticity at the transverse origin eliminates unpaired $\log x$ and $\log y$ terms. A weight-$w$ cut coefficient of $L^p$ therefore has a tensor-HPL word-length bound

$$
\text{total transverse word length}\le w-p-1.
\tag{6}
$$

This bound follows from the weight-lowering system and the vanishing weight-zero density; it does not require an extra assumption about a uniform transcendental grading of the Taylor coefficients.

## Mixed leading coefficient

Project to the weight-eight amplitude and retain only terms containing both $x$ and $y$. By (6), the coefficients of $L^7$ and $L^6$ have no mixed part. At $L^5$, the total transverse word length is at most two. A nonconstant analytic factor in each variable needs at least one letter in each. The only possible tensor is therefore

$$
\left.\mathscr W(x,y;r)\right|_{L^5,\,\mathrm{mixed}}
=\kappa H_1(x)H_1(y)L^5.
\tag{7}
$$

Periods multiply shorter words or constants and cannot supply another mixed tensor at this length. This also rules out the putative rational-prefactor loophole. Exchange symmetry is consistent with (7), but the separated connection already fixes its functional form.

Since $[xy]H_1(x)H_1(y)=1$, the constant is exactly the leading coefficient of $\mathcal W_{11}$. The completed [endpoint calculation](density-sign-endpoint.md), with [exact polynomial data](density-sign-endpoint.json), gives

$$
\kappa=\frac{13}{640}.
$$

Equivalently, with $e_w$ the weight-one seed whose only nonzero entry is the density $G[1,3]=-\log w\mapsto1$, this constant has the finite residue expression

$$
\kappa=rac1{5!},
\operatorname{proj}_{\mathcal E^{(4)}}
A_vA_uA_w^5e_w.
\tag{8}
$$

The two minus signs from the $1/(1-x)$ and $1/(1-y)$ kernels cancel. Higher-weight endpoint seeds cannot contribute to five logarithms plus two transverse letters. Formula (8) is a structural identification; the existing exact $\mathcal W_{11}$ result fixes its value without rerunning that calculation.

Now $H_1(x)H_1(y)=\sum_{i,j\ge1}x^iy^j/(ij)$. Taking fixed coefficients in the locally uniform expansion (4) proves (1).

## Uniformity boundary

The generating-function statement is stronger than a collection of unrelated one-pair asymptotics:

$$
\mathscr W_{\mathrm{mixed}}(x,y;r)
=\frac{13}{640}H_1(x)H_1(y)L^5
+\sum_{p=0}^{4}f^{\mathrm{mixed}}_p(x,y)L^p
+O_\rho\bigl(r(1+L)^7\bigr)
$$

uniformly on sufficiently small compact transverse disks. A Cauchy estimate on a fixed disk gives constants of the schematic form

$$
\left|\mathcal W_{ij}(r)-\frac{13}{640ij}L^5\right|
\le C_\rho\rho^{-i-j}(1+L)^4
$$

for sufficiently large $L$. This establishes each fixed-pair endpoint sign but does not provide an index-independent cutoff: the displayed generic bound loses exponentially in $i+j$. No useful explicit $C_\rho$, common endpoint radius, or uniform bound on the lower-log coefficient tensors has been established here.

The remaining global density proof must control those lower tensors and the power-suppressed remainder uniformly in the indices, or combine them with a grouped moment or upper-primitive bound. Positive endpoint leading coefficients alone do not prove positivity on the full density interval or the four-loop bulk theorem.

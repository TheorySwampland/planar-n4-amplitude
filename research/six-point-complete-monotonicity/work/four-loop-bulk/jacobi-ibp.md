# Jacobi integration by parts for the physical density

The reversed mixed parity kernels admit exact Jacobi moment formulas, including the radial powers required by the physical transverse expansion. They give positive moments for every absolutely monotone source. They do **not** preserve a source cone containing even the nonnegative dilogarithm density $-\log r$: an explicit negative moment occurs at the sorted bulk indices $(3,3,3)$, and the same obstruction persists on an infinite balanced family. This is an obstruction to termwise kernel positivity, not an amplitude counterexample.

## Physical density pullback

Write a radial function as

$$
F(a,b,t)=\sum_{i,j\ge0}a^ib^jF_{ij}(t),\qquad
F_{ij}(t)=t^{i+j}f_{ij}(t).
$$

For the amplitude, $f_{ij}(t)=\sum_{k\ge0}c_{ijk}t^k$. If a radial state equation is

$$
\partial_tF_{ij}(t)=
\sum_{p,q}\kappa_{pq}(t)F_{i-p,j-q}(t),
$$

then its physically rescaled equation is exactly

$$
(t\partial_t+i+j)f_{ij}(t)
=\sum_{p,q}t^{1-p-q}\kappa_{pq}(t)f_{i-p,j-q}(t).
\tag{1}
$$

Let $\mu_{ij}(r)$ be the normalized discontinuity of $f_{ij}(t)$ on $t=1/r>1$, with the convention that $H_1(t)=-\log(1-t)$ has density $1$. Away from endpoint contributions, the mixed polynomial kernels give

$$
\boxed{
(i+j-r\partial_r)\mu_{ij}(r)
=\sum_{p,q}r^{p+q-1}\kappa_{pq}(1/r)\mu_{i-p,j-q}(r).
}
\tag{2}
$$

The factor $r^{p+q-1}$ is mandatory. It cannot be omitted when using a reversed-kernel moment. If (2) is integrated against $r^{k-1}$, the left side is

$$
(i+j+k)\int_0^1r^{k-1}\mu_{ij}(r)\,dr
-[r^k\mu_{ij}(r)]_0^1.
\tag{3}
$$

The endpoint term must be retained or supplied by a separate endpoint/atomic measure calculation. This note treats the mixed-kernel moments on the right, not the full endpoint closure of the state system.

## Actual Jacobi kernels

Assume $1\le p\le q$, and set

$$
m=p-1,\qquad d=q-p,\qquad
A_{pq}=\frac{2p}{p+q}\binom{p+q}{p},\qquad
B_{pq}=\frac{2q}{p+q}\binom{p+q}{p}.
$$

The [uniform radial formula](radial-kernel.md), followed by the finite Jacobi transformation, gives

$$
[a^pb^q](-K_{y_u})(1/r)
=A_{pq}r^{-m}P_m^{(0,d)}(2r-1),
$$

$$
[a^pb^q](-K_{y_v})(1/r)
=B_{pq}r^{-m}P_m^{(0,d)}(2r-1),
$$

$$
\boxed{
[a^pb^q]K_{y_w}(1/r)
=B_{pq}r^{-m}P_m^{(1,d)}(2r-1).
}
\tag{4}
$$

The last identity includes the exact averaging prefactor. Indeed,

$$
\sum_{\ell\ge0}
\frac{\binom m\ell\binom{q-1}\ell}{\ell+1}
(1-1/r)^\ell
=\frac{r^{-m}}{m+1}P_m^{(1,d)}(2r-1).
$$

The factor $m+1=p$ cancels the extra $p$ in the original $K_{y_w}$ prefactor. After the physical pullback, all three kernels therefore have the common power $r^q$:

$$
r^{p+q-1}[a^pb^q](-K_{y_u})(1/r)
=A_{pq}r^qP_m^{(0,d)}(2r-1),
$$

and similarly with $B_{pq}$ for $-K_{y_v}$ and with $B_{pq}P_m^{(1,d)}$ for $K_{y_w}$. Exchange of $p,q$ handles the other orientation.

## Integration by parts and endpoint remainder

For $\alpha=0,1$, define

$$
I_\alpha[f]=\int_0^1r^{k+q-1}
P_{p-1}^{(\alpha,q-p)}(2r-1)f(r)\,dr,
\qquad k\ge1.
$$

Put

$$
Q_\alpha(r)=r^{q-1}(1-r)^{p-1+\alpha},\qquad
G_\alpha(r)=\frac{r^{k+p-1}f(r)}{(1-r)^\alpha}.
$$

Rodrigues' formula gives the exact identity

$$
\boxed{
I_\alpha[f]=\frac1{(p-1)!}
\int_0^1Q_\alpha(r)G_\alpha^{(p-1)}(r)\,dr
+E_\alpha[f],
}
\tag{5}
$$

where the explicit boundary remainder is

$$
E_\alpha[f]=\frac1{(p-1)!}
\sum_{s=0}^{p-2}(-1)^{p-1+s}
\left[G_\alpha^{(s)}Q_\alpha^{(p-2-s)}\right]_0^1.
\tag{6}
$$

For $p=1$ the boundary sum is empty. Equations (5)–(6) may first be applied on a compact subinterval and then passed to its endpoint limits.

For finite HPL-type sources with at most logarithmic endpoint growth and the corresponding differentiated estimates, every term in (6) vanishes. At zero its product is $O(r^{k+q}\log^M r)$; at one it is $O((1-r)\log^M(1-r))$. These estimates also allow the transformed integrals in (5). Thus the failure discussed below is not caused by an omitted Rodrigues endpoint term.

If $f$ is absolutely monotone in $r$, then $r^{k+p-1}f$ and $r^{k+p-1}f/(1-r)$ are absolutely monotone. Equation (5) consequently gives $I_0[f],I_1[f]\ge0$ whenever the displayed integrals exist and the endpoint remainder vanishes. The physical powers make this true for every $k\ge1$; no assumption $k\ge q$ is needed for this particular source cone.

## Exact positive monomial moment

For $f(r)=r^n$, $n\ge0$, put

$$
L=k+p-1+n,\qquad K=k+p+q-1+n.
$$

Using the falling factorial $(x)_{\underline s}=x(x-1)\cdots(x-s+1)$, the exact moments are

$$
\boxed{
I_0[r^n]=\frac{(L)_{\underline{p-1}}}{(K)_{\underline p}}>0,
\qquad
I_1[r^n]=\frac1q\left(1-\frac{(L)_{\underline p}}{(K)_{\underline p}}\right)>0.
}
\tag{7}
$$

The first formula is a single beta integral in (5). For the second, Leibniz differentiation of $r^L/(1-r)$ gives

$$
I_1[r^n]=\sum_{s=0}^{p-1}
\frac{(L)_{\underline s}}{(K)_{\underline{s+1}}}.
$$

This telescopes because $K-L=q$. Hence a source $f(r)=\sum_{n\ge0}a_nr^n$ with $a_n\ge0$ has positive moments by summing the positive weights (7), under the stated convergence conditions. A finite positive HPL cone analytic at zero is contained in this absolutely monotone cone, although ordinary differentiation can leave the class of finite positive linear combinations of HPLs without rational factors.

## Failure for an actual HPL discontinuity

The source density of $H_{01}(t)=\operatorname{Li}_2(t)$ is

$$
\mu_{01}(r)=-\log r>0.
$$

It is not absolutely monotone in $r$. Without the physical powers, the already minimal test is

$$
\int_0^1r(12-6/r)(-\log r)\,dr=-3.
$$

Including the mandatory powers improves this case but does not repair the general cone. Take the sorted bulk indices $p=q=k=3$. Then

$$
A_{33}=20,\qquad P_2^{(0,0)}(2r-1)=6r^2-6r+1,
$$

so the actual pulled-back kernel moment is

$$
\begin{aligned}
&20\int_0^1r^5(6r^2-6r+1)(-\log r)\,dr\\
&\qquad=20\left(\frac6{8^2}-\frac6{7^2}+\frac1{6^2}\right)
=\boxed{-\frac{65}{3528}}<0.
\end{aligned}
\tag{8}
$$

Thus even a nonnegative weight-two HPL density is enough to defeat generic positive-moment preservation. The third index is already largest, and no endpoint term was dropped.

This obstruction persists uniformly. At $n=0$, equation (7) is

$$
I_0[1]=\frac{\Gamma(k+p)\Gamma(k+q)}
{\Gamma(k+1)\Gamma(k+p+q)}.
$$

Insertion of $-\log r$ is $-\partial_k$. Its sign is therefore the sign of

$$
\psi(k+1)+\psi(k+p+q)-\psi(k+p)-\psi(k+q).
$$

For $p=q=k=N$, this equals

$$
D_N=H_N+H_{3N-1}-2H_{2N-1}.
$$

One has $D_3=-13/840$, and

$$
\begin{aligned}
D_{N+1}-D_N
&=-\frac1{N(N+1)}
+\sum_{s=0}^2\frac1{3N+s}-\frac2{2N+1}\\
&\le-\frac1{N(N+1)}+\frac1{N(2N+1)}<0.
\end{aligned}
$$

Consequently this kernel/source moment is negative for every balanced index $N\ge3$. It cannot be treated as a finite exceptional corner followed by a positive uniform tail.

A further sufficient negative range follows without checking additional cases. Keep $p=q=N$, allow $k\ge N$, and set $K=k+2N-1$. Then

$$
M(K)=I_0[1]=\frac{(K-N)_{\underline{N-1}}}{K_{\underline N}},
$$

$$
-\frac{d}{dK}\log M(K)
=\frac1K-(N-1)\sum_{j=1}^{N-1}
\frac1{(K-j)(K-j-N+1)}
<\frac1K-\frac{(N-1)^2}{K^2}.
$$

All denominators are positive because $K>2N-2$. Therefore the log-source moment is strictly negative whenever

$$
N\le k<N^2-4N+2.
\tag{9}
$$

In particular, merely taking the third index largest, or bounding it below by a fixed multiple of the transverse index, cannot restore this termwise cone uniformly. The obstruction persists to an index scale quadratic in $N$.

## Remaining use

The Jacobi formula is useful for source combinations that can actually be put in the absolutely monotone cone, and (7) gives their exact positive weights. It also exposes the precise source-derivative signs that an amplitude-specific cancellation must control. But a generic cone containing the nonnegative HPL discontinuities is not preserved: equation (8) is already a counterexample, and its balanced family is unbounded.

The signed source matrices, compensation between the three parity kernels, endpoint data in (3), and the full amplitude's low-power cancellations remain essential. Nothing here refutes complete monotonicity of the actual amplitude. No amplitude coefficient scan, new boundary-family enumeration, or large solve was used.

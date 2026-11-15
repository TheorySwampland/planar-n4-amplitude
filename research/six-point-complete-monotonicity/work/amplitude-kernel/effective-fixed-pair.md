# Fixed-pair generating function

Research date: 2026-11-15. This note gives a finite exact HPL representation for every sequence $e_{ij,n}$ with fixed $i,j$, including the fourteen families $0\le i\le j\le4$ other than $(0,0)$. It reduces the physical rows to the one-index seed $w_n=g^W_{0n}$ and introduces no new weight-three or weight-four function as the fixed index increases. It also supplies a finite rational formula for each scalar-hexagon row. This is an exact reduction, not a positivity proof or a finite sign scan. The separate coefficient certificates and uniform inequalities determine the sign of these families.

Use the normalization and coefficient definitions of [effective-series.md](effective-series.md), and the one-index physical and Mellin identities in [effective-edge.md](effective-edge.md). The source-normalized triangular recurrences are also implemented in [the retained coefficient engine](../effective-index-boundary/recurrence.py). The present derivation solves those recurrences for one arbitrary index, rather than generating a square array with an increasing cutoff.

## Notation

Put $t=1-w$, $L(t)=-\log(1-t)$, and $q=(1-t)^{-1}$. For a fixed nonnegative integer $i$, define

\[
W_i(t)=\sum_{n\ge0}g^W_{i n}t^n,\qquad
M_i(t)=\sum_{n\ge0}g^m_{i n}t^n,\qquad
G_i(t)=W_i(t)+3M_i(t).
\]

Write $H_i^{(p)}=\sum_{r=1}^i r^{-p}$, $H_i=H_i^{(1)}$, $\delta_i=\zeta_2-H_i^{(2)}$, and $w_i=g^W_{i0}$. The exact boundary values are

\[
w_i=\frac74\zeta_4-\sum_{r=1}^i\frac{H_r\delta_r}{r},
\qquad
g^m_{i0}=\frac12\left[\delta_i(H_i^2+\zeta_2)+\zeta_4-H_i^{(4)}\right].
\tag{1}
\]

Every displayed generating function is holomorphic for $|t|<1$, with its apparent pole at $t=0$ interpreted by the defining series. All integrations below start at zero, so their constants are fixed.

## Rational seed row

Let $h_{in}$ be the coefficients of $I_0=\Psi^{(1)}/(1-u-v)$, and set $\mathcal H_i(t)=\sum_nh_{in}t^n$. The one-loop source is

\[
\Psi^{(1)}(1-x,1-t)=\operatorname{Li}_2(x)+\operatorname{Li}_2(t)+L(x)L(t)-\zeta_2.
\]

Since $1-u-v=-1+x+t$, its exact coefficient recurrence is

\[
h_{in}=h_{i-1,n}+h_{i,n-1}-[x^it^n]\Psi^{(1)},
\]

with negative indices zero. Summing at fixed $i$ gives

\[
\boxed{
\mathcal H_0=\frac{\zeta_2-\operatorname{Li}_2(t)}{1-t},\qquad
\mathcal H_i=\frac{\mathcal H_{i-1}-i^{-2}-L(t)/i}{1-t}\quad(i\ge1).
}
\tag{2}
\]

Consequently

\[
\mathcal H_i=q^i\mathcal H_0-
\sum_{r=1}^iq^{i-r+1}\left(\frac1{r^2}+\frac{L}{r}\right).
\tag{3}
\]

Thus the seed row is a rational combination of $1,L,\operatorname{Li}_2$, and $\zeta_2$ at every fixed index.

## Physical row without a new HPL

Define the fixed coefficient of the full, source-normalized pentaladder by

\[
P_i(t)=[x^i]\Psi^{(2)}(1-x,1-t),\qquad i\ge1.
\]

Its exact mixed source relation is

\[
[x^it^n]\Psi^{(2)}=\frac1{in}\sum_{a=0}^{i-1}\sum_{b=0}^{n-1}h_{ab}
\quad(i,n\ge1).
\]

It follows that

\[
P_i'(t)=\frac1{i(1-t)}\sum_{a=0}^{i-1}\mathcal H_a(t),
\qquad
P_i(0)=w_{i-1}-w_i=\frac{H_i\delta_i}{i}.
\tag{4}
\]

Substitution of (3) and a finite geometric sum give the particularly simple derivative

\[
\boxed{
P_i'=\frac1i\left[
\mathcal H_0\sum_{k=1}^iq^k
-\sum_{r=1}^{i-1}\left(\frac1{r^2}+\frac Lr\right)
\sum_{k=1}^{i-r}q^k\right].
}
\tag{5}
\]

The following elementary primitives make (5) a finite closed formula. For $k\ge1$, put

\[
C_1=L,\qquad C_k=\frac{q^{k-1}-1}{k-1}\quad(k\ge2),
\]

\[
B_1=\frac{L^2}{2},\qquad
B_k=\frac{Lq^{k-1}}{k-1}-\frac{q^{k-1}-1}{(k-1)^2}\quad(k\ge2),
\]

\[
A_k=\frac{(\zeta_2-\operatorname{Li}_2(t))q^k-\zeta_2
+\operatorname{Li}_2(t)+\sum_{p=1}^kB_p}{k}.
\tag{6}
\]

They satisfy $C_k'=q^k$, $B_k'=Lq^k$, and $A_k'=(\zeta_2-\operatorname{Li}_2(t))q^{k+1}$, and all vanish at zero. The last identity follows by integration by parts and

\[
\frac1{t(1-t)^k}=\frac1t+\sum_{p=1}^kq^p.
\]

Therefore

\[
\boxed{
P_i(t)=\frac{H_i\delta_i}{i}
+\frac1i\left[
\sum_{k=1}^iA_k
-\sum_{r=1}^{i-1}\left(\frac1{r^2}\sum_{k=1}^{i-r}C_k
+\frac1r\sum_{k=1}^{i-r}B_k\right)\right].
}
\tag{7}
\]

Only rational functions, $L$, $L^2$, $\operatorname{Li}_2$, and $\zeta_2$ appear. The full-function identity $\Psi^{(2)}=(1-u-v)I_W$ now gives

\[
\boxed{
W_i=q(W_{i-1}-P_i)
=q^iW_0-\sum_{r=1}^iq^{i-r+1}P_r\qquad(i\ge1).
}
\tag{8}
\]

For example,

\[
P_1=q(\zeta_2-\operatorname{Li}_2(t))
+\operatorname{Li}_2(t)+\frac{L^2}{2}-1.
\]

Its constant is $\zeta_2-1$, as required by (4). Formula (8) preserves the physical boundary normalization, rather than solving a mixed differential equation up to an unspecified univariate function.

The only weight-four seed can be written explicitly. Use the standard multiple polylogarithm convention

\[
\operatorname{Li}_{a_1,\ldots,a_d}(t)
=\sum_{n_1>\cdots>n_d>0}
\frac{t^{n_1}}{n_1^{a_1}\cdots n_d^{a_d}}.
\]

Then

\[
\boxed{
W_0=q\left[\frac74\zeta_4
-\zeta_2\left(\operatorname{Li}_2+\frac{L^2}{2}\right)
+\operatorname{Li}_{1,1,2}+\operatorname{Li}_{1,2,1}
+\operatorname{Li}_{1,3}+\operatorname{Li}_{3,1}
+\operatorname{Li}_{2,2}+\operatorname{Li}_4\right].
}
\tag{9}
\]

All functions in (9) have argument $t$. This is simply the generating form of $w_n-w_{n-1}=-H_n\delta_n/n$: expand $H_nH_n^{(2)}$ by splitting off the largest index, then use the harmonic product $H_{n-1}H_{n-1}^{(2)}=H_{n-1}(1,2)+H_{n-1}(2,1)+H_{n-1}^{(3)}$. No new function is needed for $i=1,2,3,4$, or for any larger fixed $i$.

In coefficient form, (8) is a finite shift reduction to the known edge sequence:

\[
g^W_{i n}
=\sum_{a=0}^n{n-a+i-1\choose i-1}w_a
-\sum_{r=1}^i[t^n]\bigl(q^{i-r+1}P_r(t)\bigr)
\quad(i\ge1).
\tag{10}
\]

The first sum may also be written

\[
{n+i\choose i}w_n
+\sum_{r=1}^n\left[{n+i\choose i}-{n-r+i\choose i}\right]\frac{H_r\delta_r}{r}.
\tag{11}
\]

For fixed $i$, the bracket is a polynomial in $r$ with zero constant. Hence (11) reduces to finitely many polynomial-weighted sums $\sum_{r\le n}r^pH_r\delta_r$, $0\le p<i$. Reordering the positive tail $\delta_r=\sum_{k>r}k^{-2}$ and applying finite power-sum identities reduces them to ordinary harmonic tails. Formula (10), or the more compact HPL form (8), already avoids an unbounded two-index recurrence.

## Mellin row

Let $\mathsf A_4(t)=-\operatorname{Li}_4(-t/(1-t))$, and define

\[
c_p(i)=[x^i]L(x)^p,
\qquad
a_i=[x^i]\mathsf A_4(x)
=\frac{H_i^3+3H_iH_i^{(2)}+2H_i^{(3)}}{6i}\quad(i\ge1).
\]

The finite constants are $c_p(i)=p!\left[{i\atop p}\right]/i!$, where the bracket is an unsigned Stirling number; $c_p(i)=0$ for $p>i$.

For the known numerator $N$ of $I_m=N/(1-u-v)$, its zero row is

\[
N_0(t)=\mathsf A_4(t)-\frac{L^4}{24}-\frac{\zeta_2L^2}{2}-\frac74\zeta_4.
\]

For $i\ge1$, the fixed row is the explicit polynomial

\[
\boxed{
N_i(t)=a_i
-\frac1{24}\sum_{p=1}^{\min(4,i)}{4\choose p}(-1)^pc_p(i)L^{4-p}
-\frac{\zeta_2}{2}\sum_{p=1}^{\min(2,i)}{2\choose p}(-1)^pc_p(i)L^{2-p}.
}
\tag{12}
\]

Therefore

\[
\boxed{
M_0=-qN_0,\qquad
M_i=q^iM_0-\sum_{r=1}^iq^{i-r+1}N_r.
}
\tag{13}
\]

Again the only weight-four function is the zero-row seed. The function $\mathsf A_4$ is itself the sum of the eight ordinary length-four HPLs with letters $0,1$ and last letter $1$, obtained recursively from $\mathsf A_1=L$ and $\mathsf A_p'=\mathsf A_{p-1}/[t(1-t)]$.

## Scalar row

The complementary derivation in [the fixed-index scalar note](effective-fixed-pair/scalar.md) gives an explicit formula requiring at most 24 source terms when $i,j\le4$. Put $T_n=2\zeta_2-H_n^{(2)}$. Then

\[
\boxed{\phi_{ij,n}=a_{ij}(n)T_n-b_{ij}(n),}
\tag{14}
\]

\[
a_{ij}(n)={i+j\choose i}
\frac{(n+1)_i(n+1)_j}{(n+1)_{i+j+1}},
\]

\[
b_{ij}(n)=\sum_{\substack{0\le r\le i,\,0\le s\le j\\r+s>0}}
c_{rs}{i+j-r-s\choose i-r}
\frac{(n+r+1)_{i-r}(n+s+1)_{j-s}}
{(n+r+s+1)_{i+j-r-s+1}},
\]

where $c_{r0}=r^{-2}$, $c_{0s}=s^{-2}$, and $c_{rs}=(rs)^{-1}$ for $r,s>0$. These rational functions have only simple poles at $n+c$, $1\le c\le i+j+1$. Their residues are finite rational products, given explicitly in the linked note.

Consequently $\Phi_{ij}(t)=\sum_n\phi_{ij,n}t^n$ lies in the rational span of $1,L,\operatorname{Li}_2(t),H_{101}(t)$ and their $\zeta_2$ multiples. No new HPL weight occurs as $i,j$ increase. Put

\[
\mathcal S_{ij}(t)=\sum_{a=0}^i\sum_{b=0}^j\Phi_{ab}(t).
\]

The full cumulative scalar term is

\[
\boxed{
\mathcal D_{ij}(t)=\sum_{n\ge0}D_{ij,n}t^n
=\frac{(t-2)\mathcal S_{ij}+\mathcal S_{i-1,j}+\mathcal S_{i,j-1}}{1-t},
}
\tag{15}
\]

where a negative fixed index means zero. This retains the negative face and edge contributions of the scalar numerator exactly.

## Complete fixed-pair coefficient generator

Define the pair sequence generator

\[
\mathcal P_i(t)=\sum_{n\ge0}A_{i n}t^n
=\frac{i+1}{1-t}G_i(t)
+\left(t\frac d{dt}+1\right)\sum_{a=0}^iG_a(t).
\tag{16}
\]

For the elementary subtraction let

\[
f_{ij}=\zeta_2+\frac12(H_i-H_j)^2-\frac12(H_i^{(2)}+H_j^{(2)}),
\qquad \lambda_i=H_{i+1}+\frac3{i+1}.
\]

Its variable-index factors have the exact generators

\[
\mathcal F_i(t)=\sum_{n\ge0}f_{in}t^n
=\frac{\tfrac12(L-H_i)^2+\zeta_2-\tfrac12H_i^{(2)}}{1-t},
\]

\[
\mathcal Q(t)=\sum_{n\ge0}\lambda_nt^n
=\frac{L(4-3t)}{t(1-t)},
\qquad
\mathcal J(t)=\sum_{n\ge0}\frac{\delta_n}{n+1}t^n
=\frac{\zeta_2L-H_{101}(t)}t,
\]

\[
\mathcal V(t)=\sum_{n\ge0}v_nt^n
=\frac{4H_{001}(t)+4H_{011}(t)+5H_{101}(t)+6H_{111}(t)+\zeta_2L}{t(1-t)}.
\tag{17}
\]

The complete fixed-pair subtraction is therefore

\[
\begin{aligned}
\mathcal B_{ij}(t)={}&\lambda_i\mathcal F_j+\lambda_j\mathcal F_i+f_{ij}\mathcal Q
+\mathcal V+3\mathcal J+\mathcal D_{ij}\\
&+\frac{v_i+v_j+3\delta_i/(i+1)+3\delta_j/(j+1)}{1-t}.
\end{aligned}
\tag{18}
\]

Finally,

\[
\boxed{
\sum_{n\ge0}e_{ij,n}t^n
=\frac1{16}\left[
\frac{A_{ij}}{1-t}+\mathcal P_i(t)+\mathcal P_j(t)-\mathcal B_{ij}(t)
\right].
}
\tag{19}
\]

All constants in (19) involve only the finitely many indices up to $\max(i,j)$; all dependence on the unbounded third index is encoded by the displayed HPLs. Equations (6)–(19) give a direct exact function for each of the fourteen specified families. The largest scalar pole shift is nine. The representation keeps the complete amplitude-normalization constants, the physical seed, and the scalar boundary terms.

## Scope

This reduction has no derivative or coefficient cutoff. It may be used either for a finite HPL positivity certificate or for exact harmonic-tail algebra. A finite prefix of its Taylor coefficients is not a proof for the rest of the sequence. In particular, sign claims should come from the uniform inequalities or certificates supplied by the complementary route, not from the finite dimensionality of this HPL representation alone.

The fixed-row coefficient implementation can use arrays of width $\max(i,j)+1$ and length $N+1$, together with a scalar slab of width $(i+1)(j+1)$. Its exact arithmetic cost is linear in $N$ for fixed $i,j$, before accounting for integer bit growth. The closed forms above avoid even that increasing prefix when an all-index argument is preferred.

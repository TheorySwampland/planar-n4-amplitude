# Effective-counterterm small-pair family

Research date: 2026-11-15. This note proves the four remaining zero-index families

$$
\boxed{e_{0,j,k}>0\qquad1\le j\le4,\quad k\ge j.}
$$

The proof is uniform for every $k\ge5$ and checks only the ten finite initial exceptions forced by that threshold. It also supplies the exact twenty-case positive-index core required by the separate positive-strip proofs. All new derivations await independent review.

The coefficients are those of the actual effective counterterm, with the unchanged normalization in [effective-series.md](amplitude-kernel/effective-series.md):

$$
-C_{\rm eff}(1-z,1-y,1-t)=\sum_{i,j,k\ge0}e_{ijk}z^iy^jt^k.
$$

Permutation symmetry is retained. The all-$k$ family $e_{00k}$ is already proved in [effective-edge.md](amplitude-kernel/effective-edge.md); the ten positive small pairs are handled by [effective-small-pair.md](amplitude-kernel/effective-small-pair.md).

## Starting zero-index inequality

Use the stronger zero-index gap derived from the physical pair bound, the retained Mellin variance, and the strong axis surplus in [effective-pair.md](amplitude-kernel/effective-pair.md). Its exact formal algebra is reproduced by [effective-domination.py](amplitude-kernel/effective-domination.py), and its large-$j,k$ use is recorded in [effective-zero-slab.md](amplitude-kernel/effective-zero-slab.md).

Write

$$
y=H_j,\quad z=H_k,\quad b=\frac1{j+1},\quad c=\frac1{k+1},\quad
q=\zeta_2,\quad d=\delta_j=q-H_j^{(2)},\quad f=\delta_k,
$$

$$
C_j=H_j^{(3)},\qquad
\xi_j=C_j-\sum_{r=1}^j\frac{H_{r-1}}{r^2}-H_j\delta_j,
\qquad
T_{jk}=\frac{j}{k(j+1)}+\frac{k}{j(k+1)}.
$$

For $j,k\ge1$, the established lower bound is

$$
\begin{aligned}
16e_{0jk}\ge{}&(4-2b-2c)yz+(q+2)(y+z)+4-C_j-C_k
+\frac32(\xi_j+\xi_k)\\
&-q[2(b+c)+3T_{jk}]
+2bc(b+c)+2(b^2+c^2)+2(b+c)\\
&+bc(y+z)+by+cz+2b^2(z-y)+2c^2(y-z)\\
&+d[-\tfrac52b-2c+2y-2z-5]
+f[-2b-\tfrac52c-2y+2z-5].
\end{aligned}
$$

The scalar-hexagon coefficient satisfies $D_{0jk}\le0$, so dropping its contribution in this lower bound is valid. No scalar term of uncontrolled sign is omitted.

## Uniform specialization

Fix $j\in\{1,2,3,4\}$ and let $k\ge5$. Then

$$
0<c\le\frac16,\qquad
0<f\le c+c^2\le\frac7{36},\qquad
C_k<\zeta_3<\frac54,\qquad \xi_k\ge0,
$$

and

$$
T_{jk}\le\frac1j+\frac{j}{5(j+1)}.
$$

Retain the exact finite values of $y,b,C_j,H_j^{(2)}$ and $\xi_j$. Replace only $C_k$, $\xi_k$, and $T_{jk}$ by the bounds just displayed. The result is affine in $z$:

$$
16e_{0jk}\ge A_j(c,f,q)\,H_k+B_j(c,f,q),
$$

where

$$
A_j=a_j-r_jc-2c^2+2f-q,
$$

$$
B_j=b_j+s_jc+t_jc^2-\frac52cf-4cq-u_jf-v_jq.
$$

The exact constants are:

| $j$ | $a_j$ | $r_j$ | $b_j$ | $s_j$ | $t_j$ | $u_j$ | $v_j$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | $15/2$ | $1/2$ | $25/2$ | $5$ | $5$ | $8$ | $181/20$ |
| 2 | $175/18$ | $5/3$ | $961/72$ | $47/9$ | $17/3$ | $26/3$ | $123/20$ |
| 3 | $811/72$ | $29/12$ | $1309/96$ | $191/36$ | $37/6$ | $55/6$ | $193/40$ |
| 4 | $22369/1800$ | $89/30$ | $12407/900$ | $9619/1800$ | $197/30$ | $287/30$ | $801/200$ |

All $s_j,t_j$ are positive. Using $q<5/3$, drop the positive $2f$, $s_jc$, and $t_jc^2$ terms, and maximize the factors in every remaining negative term. This gives rational constants $A_j\ge\alpha_j>0$, $B_j\ge\beta_j$:

| $j$ | $\alpha_j$ | $\beta_j$ | $\alpha_jH_5+\beta_j$ |
| --- | --- | --- | --- |
| 1 | $205/36$ | $-2303/432$ | $1657/216$ |
| 2 | $139/18$ | $95/432$ | $38561/2160$ |
| 3 | $329/36$ | $2263/864$ | $101461/4320$ |
| 4 | $18379/1800$ | $43829/10800$ | $2956213/108000$ |

Every last entry is positive. Since $H_k\ge H_5=137/60$, this proves

$$
\boxed{16e_{0jk}\ge\alpha_jH_k+\beta_j>0
\qquad(j=1,2,3,4,\ k\ge5).}
$$

These are all-index inequalities. No large-$k$ approximation, fitted coefficient, or finite sample of the tail is used. [zero-bound.py](effective-pair-family/zero-bound.py) performs the exact specialization and rational coefficient bounds; [zero-bound.json](effective-pair-family/zero-bound.json) retains the resulting polynomials and bounds.

## Finite initial zero-index region

Only $1\le j\le k\le4$ remains for these four families. The unchanged exact coefficient engine expresses each as $a\zeta_4+b\zeta_2+c$ with rational $a,b,c$. [initial.py](effective-pair-family/initial.py) computes exactly these ten cases and encloses them using rigorous rational zeta bounds. The results are retained in [initial.json](effective-pair-family/initial.json).

All ten lower endpoints are positive. The smallest is at $(0,1,1)$, where

$$
e_{011}=\frac{35}{4}\zeta_4-\frac{19}{6}\zeta_2-\frac{77}{24}
>1.0530370098905052.
$$

This completes every $k\ge j$ for each of the four fixed pairs. Symmetry supplies the corresponding permutations.

## Positive-index finite core

The separate positive-index bulk and strip proofs leave exactly the twenty ordered triples

$$
1\le i\le j\le k\le4.
$$

[positive-initial.py](effective-pair-family/positive-initial.py) certifies precisely these twenty cases, using the same unchanged exact engine and rational zeta enclosures. [positive-initial.json](effective-pair-family/positive-initial.json) records every exact triple and interval. All are positive; the smallest certified lower endpoint is at $(1,1,1)$ and exceeds $1.3013806252928074$.

Thus this note provides 30 finite certificates in total: ten zero-index initial cases and twenty positive-index core cases. The five sorted two-zero cases within the reference box are already covered by the analytic edge theorem and were not redundantly scanned. The finite regions are the exact complements of the proven infinite-index bounds, not an arbitrary coefficient-box test.

## Reproduction and scope

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/effective-pair-family/zero-bound.py
uv run --with sympy research/six-point-complete-monotonicity/work/effective-pair-family/initial.py
uv run --with sympy research/six-point-complete-monotonicity/work/effective-pair-family/positive-initial.py
```

The infinite-family argument needs only elementary bounds on zeta values. The finite certificates use the tighter rational intervals already defined in the HPL certificate utility; decimal displays do not determine any sign. All source identities, subtractions, and scalar terms remain those of the fixed effective counterterm.

The [fixed-pair generating-function derivation](amplitude-kernel/effective-fixed-pair.md) supplies a complementary exact harmonic/HPL representation. It was not needed to close these four families once the stronger zero-index gap was retained.

Together with the edge, zero-slab, positive bulk, and positive strip results cited above, these certificates supply the remaining pieces of the exhaustive all-index partition. The central effective-counterterm theorem should use that full partition; this note does not replace it with a finite test.

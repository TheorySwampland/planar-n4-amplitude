# Compensated product regrouping on the four-loop face

The actual face function is $F(x,y)=E^{(4)}(1-x,1-y,1)$, with the normalization and exact source in [radial.json](radial.json). Write $c_{ij}=[x^iy^j]F$. A five-product allocation, including compensation for shuffle words absent from the source, gives a new rigorous lower bound for $ijc_{ij}$. In particular, $c_{ij}>0$ whenever

$$
H_{i-1},H_{j-1}\ge \frac{53}{8}.
$$

Six asymmetric regions are also certified below. This is a tail result; it does not certify the remaining finite set of mixed coefficients or the full four-loop amplitude.

## Exact allocation

Use $H_w$ for a one-variable HPL with letters $0,1$, and set

$$
\mathcal S(A,B)=A(x)B(y)+B(x)A(y),\qquad
P_{ab}=H_{1^a}(x)H_{1^b}(y).
$$

The positive extracted product is

$$
\begin{aligned}
K={}&\frac14\mathcal S(H_{1001},H_{1111})
+\frac12\mathcal S(H_{11},H_{110001})
+\frac9{16}\mathcal S(H_{11},H_{111001})\\
&+\frac{21}{16}\mathcal S(H_{11},H_{111101})
+\frac1{16}H_{1101}(x)H_{1101}(y).
\end{aligned}
$$

Subtract its exact colored shuffle expansion from the 3184 mixed source words. For every negative remainder word, apply the covered-tail inequality used in [the original product bound](../four-loop-face.md): cut at the first zero following a prefix containing both colors, replace the convergent tail by its exact MZV endpoint, and remove any prefix zeros using the reciprocal of the remaining nonzero depth. The endpoint table in [principal_mzv.py](principal_mzv.py) is exact through weight six. Positive remainder words containing zero are discarded.

For each pair of color counts $(a,b)$, take the minimum of the resulting coefficients over all zero-free words with those counts. The exact reconstruction gives

$$
F_{\rm mixed}\succeq
K+\frac{15}{16}(P_{26}+P_{62})+\frac9{16}P_{44}
+\sum_{a,b}\rho_{ab}P_{ab},
$$

where $\succeq$ denotes coefficientwise domination. The nonzero lower-weight coefficients are listed below; $\rho_{ba}=\rho_{ab}$, and all omitted coefficients vanish. Here $q=\zeta_2$, $s=\zeta_3$, and $t=\zeta_5$.

| $(a,b)$ | $\rho_{ab}$ |
| --- | --- |
| $(1,1)$ | $-6589q^3/1680-3q^2/32-11qs/8+11s^2/16-t$ |
| $(1,2)$ | $-127q^2/240-2qs-31t/4$ |
| $(1,3)$ | $-37q^2/40-s/16$ |
| $(1,4)$ | $-q/20-17s/4$ |
| $(2,2)$ | $-91q^2/40-s/16$ |
| $(2,3)$ | $-q/40-13s/8$ |
| $(2,4)$ | $-3q/4-1/32$ |
| $(3,4)$ | $-1/64$ |

Every displayed $\rho_{ab}$ is strictly negative. The script verifies that each selected group minimum is below every coefficient in that group, using rational zeta enclosures. This checks the exact rational allocation independently of the floating LP that discovered it.

## Harmonic polynomial

Let $X=H_{i-1}$, $Y=H_{j-1}$, and define

$$
E_m(Z)=\frac{Z^m-\binom m2qZ^{m-2}}{m!},\qquad
\overline E_m(Z)=\frac{(Z-1)^m-\binom m2(q-1)(Z-1)^{m-2}}{m!}
\quad(m\ge2).
$$

The elementary symmetric sum of order $m$ is bounded below by the corresponding expression: expand the $m$-th power of the sum, then subtract all tuples having any specified repeated pair. This is the union bound, with the second power sum at most $q$, or $q-1$ when the index 1 is omitted.

For $r,s\ge1$, fixing the innermost summation index of $H_{1^r0^s1}$ to 1 gives

$$
n[x^n]H_{1^r0^s1}(x)
\ge e_{r-1}\left(\frac12,\ldots,\frac1{n-1}\right)
\qquad(n\ge2).
$$

Also $n[x^n]H_{1^a}=e_{a-1}(1,1/2,\ldots,1/(n-1))\le X^{a-1}/(a-1)!$. Applying the upper bound to negative $\rho_{ab}$ and the lower bounds to the extracted products yields $ijc_{ij}\ge Q(X,Y)$, where

$$
\begin{aligned}
Q(X,Y)={}&\frac{15}{16}\{XE_5(Y)+YE_5(X)\}
+\frac9{16}E_3(X)E_3(Y)\\
&+\sum_{a,b}\rho_{ab}\frac{X^{a-1}Y^{b-1}}{(a-1)!(b-1)!}
+\frac14\{E_3(X)+E_3(Y)\}\\
&+\frac12\{X(Y-1)+Y(X-1)\}\\
&+\frac9{16}\{X\overline E_2(Y)+Y\overline E_2(X)\}\\
&+\frac{21}{16}\{X\overline E_3(Y)+Y\overline E_3(X)\}
+\frac1{16}(X-1)(Y-1).
\end{aligned}
$$

This lower bound is valid when $\min(X,Y)\ge1$ and $\max(X,Y)\ge3$. Multiplication of lower bounds requires care: the only product with two possibly signed lower bounds is $E_3(X)E_3(Y)$. At least one factor is positive on this domain; if the other is negative, the proposed product lower bound is negative and hence automatic. The two factors $X-1,Y-1$ are nonnegative. Every other nonconstant lower factor is multiplied by an exact positive linear coefficient, or by the constant lower bound 1; in the latter case a negative proposed bound is again automatic.

## Uniform region

For every row below, all coefficients of $Q(a+U,b+V)$, as a polynomial in $U,V$, have certified nonnegative rational lower bounds. The constant lower bound is strictly positive. Symmetry supplies the transposed region as well.

| $a$ | $b$ | Certified constant lower bound |
| --- | --- | --- |
| $53/8$ | $53/8$ | $>13.7527$ |
| $3/2$ | $47/4$ | $>76.2240$ |
| $2$ | $11$ | $>156.6910$ |
| $3$ | $10$ | $>237.1808$ |
| $4$ | $9$ | $>116.7134$ |
| $5$ | $33/4$ | $>138.3629$ |
| $6$ | $29/4$ | $>33.1426$ |

Thus $c_{ij}>0$ whenever $(H_{i-1},H_{j-1})$ lies in one of these upper rectangles or its transpose. At $X=Y=6$, the allocation improves the same exact-endpoint baseline by more than 163.655, but $Q(6,6)<0$; the allocation alone does not prove that smaller symmetric threshold.

## Artifact

The discovery LP has 21 product candidates, 2918 negative-remainder slack variables, and 3158 inequality rows. It evaluates no amplitude coefficient grid. Its floating solution is used only to choose rational product coefficients. [product-regroup.py](product-regroup.py) reconstructs all word remainders exactly, verifies the coefficientwise lower bound, and certifies every shifted polynomial coefficient with the rational zeta interval routine from [common.py](../hpl-certificate/common.py). The source hash, allocation, product coefficients, polynomial, and rational shifted-coefficient lower bounds are stored in [product-regroup.json](product-regroup.json).

Run the exact certificate from the repository root without repeating LP discovery:

```sh
uv run --with scipy --with sympy research/six-point-complete-monotonicity/work/four-loop-face/product-regroup.py --certificate-only
```

Omitting `--certificate-only` reruns the bounded LP before exact reconstruction. No claim is made that this candidate family gives the best possible regrouping.

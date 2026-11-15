# Four-loop principal harmonic structure

Status: the highest harmonic layers of the four-loop principal tensor are proved nonnegative at every pair of Taylor indices. The remaining lower-degree harmonic combination and the leading-zero terms are unresolved. This is a bounded analytic checkpoint; **uniform positivity of the full principal tensor is not claimed**. The new derivation awaits independent review.

## Exact input

The input is [normal-family-principal-tensor.json](normal-family-principal-tensor.json), the 422-term tensor-HPL expression for the nonconstant principal generating function of the actual four-loop amplitude $\mathcal E^{(4)}=E_{\rm source}^{(4)}/16$. The derivation and scope of this principal extraction are in [normal-family.md](normal-family.md). The genuine weight-eight multiple zeta value in the amplitude constant does not occur in this tensor expression.

Let $S_4(x,y)$ denote this principal tensor, and normalize its mixed coefficient by

$$
P_{ij}=ij[x^iy^j]S_4(x,y),\qquad i,j\ge1.
$$

For an HPL composition $\boldsymbol a=(a_1,\ldots,a_d)$,

$$
i[x^i]H_{0^{a_1-1}1\cdots0^{a_d-1}1}(x)
=i^{1-a_1}H_{i-1}(a_2,\ldots,a_d),
$$

where $H_N(\boldsymbol a)$ is a strict finite harmonic sum. There are 165 terms with both HPL words beginning in $1$; call their normalized sum $K_{ij}$. The remaining 257 terms contain at least one leading zero and carry explicit inverse powers of $i$ or $j$.

## Finite harmonic regularization

Set

$$
h=H_{i-1}(1),\qquad k=H_{j-1}(1).
$$

Every finite harmonic sum beginning with $1$ can be reduced to a polynomial in $h$ or $k$ with coefficients made from convergent finite sums, whose first index is at least two. The reduction uses only finite stuffle identities. For example,

$$
H_N(1)H_N(1,1)=3H_N(1,1,1)+H_N(2,1)+H_N(1,2).
$$

In general, multiply $H_N(1)$ by the tail of a leading-one composition and solve for that composition. Its multiplicity is the number of initial ones; every other term has fewer initial ones. This gives a terminating exact recursion.

[principal-structure.py](principal-structure.py) applies that recursion to all 165 core terms. [principal-structure.json](principal-structure.json) records the resulting polynomial in $h,k$, together with all 257 leading-zero terms. No finite-index scan is used.

## Positive highest layers

Write

$$
q=\zeta_2,\qquad b=H_{i-1}^{(2)},\qquad c=H_{j-1}^{(2)},
\qquad\delta=2q-b-c\ge0.
$$

The core contains degrees six, four, three, two, one, and zero in $h,k$. Degree five vanishes exactly. Its degree-six layer is

$$
\boxed{K_6=\frac{hk(h^2+k^2)^2}{128}\ge0.}
$$

The complete degree-four layer is

$$
\boxed{
\begin{aligned}
K_4={}&\frac{5\delta}{128}(h^4+4h^2k^2+k^4)\\
&+\frac{hk}{8}(b+c-q)(h^2+k^2)
+\frac{hk}{64}(b-c)(h^2-k^2).
\end{aligned}}
$$

This identity retains the finite harmonic tail $\delta$ rather than replacing it by zero. The final factor also has a definite sign: $H_N(1)$ and $H_N(2)$ are both increasing in the same integer cutoff, hence

$$
(b-c)(h^2-k^2)\ge0.
$$

If $i,j\ge2$, then $b,c\ge1$, while $q<5/3<2$. Therefore

$$
K_4\ge\frac{2-q}{8}hk(h^2+k^2)
>\frac1{24}hk(h^2+k^2).
$$

If one index equals one, its corresponding $h$ or $k$ vanishes; the two terms carrying $hk$ vanish and the remaining $\delta$ term is still nonnegative. Thus both displayed highest layers are nonnegative at every pair of indices, including boundary indices.

This is the four-loop counterpart of the tail-preserving cancellation that proved the three-loop principal tensor. At four loops it does not yet control the whole coefficient: the remaining degree-at-most-three polynomial has signed coefficients involving finite sums through weight six.

## Why the endpoint replacement is insufficient

To make the remaining correlation issue explicit, replace each convergent finite harmonic sum in $K$ by its limiting multiple zeta value, keeping $h,k$ as formal variables. Let $s=\zeta_3$ and $t=\zeta_5$. The resulting exact polynomial is

$$
\begin{aligned}
K_\infty={}&\frac{hk(h^2+k^2)^2}{128}
+\frac q8hk(h^2+k^2)
-\frac{3s}{32}h^3+\frac{s}{32}k^3
+\frac{5s}{32}(h^2k-hk^2)\\
&-\frac{13q^2}{160}h^2-\frac{q^2}{20}k^2
+\frac{17q^2}{16}hk\\
&+\left(\frac{3qs}{16}-\frac{3t}{2}\right)h
+\left(\frac{qs}{8}+\frac{5t}{8}\right)k
-\frac{1061q^3}{1120}+\frac{3s^2}{16}.
\end{aligned}
$$

At the formal point $h=k=1$, it is negative, approximately $-1.34774915$. A rigorous rational enclosure with negative upper endpoint is saved in the structure record. This point is **not** a physical finite-index configuration with the substituted endpoint values: $h=1$ fixes a small cutoff whose convergent sums have not reached their zeta limits. Consequently the negative value is not a principal-part or amplitude counterexample. It demonstrates why the endpoint polynomial, considered independently of the finite-cutoff correlations, cannot certify positivity for all $h,k\ge1$.

The endpoint MZV table through weight six is derived in [principal_mzv.py](principal_mzv.py) from shuffle, stuffle, duality, and the known single-zeta values. Only this low-weight table is needed here; the four-loop genuine weight-eight constant remains absent.

## Remaining requirement

The exact highest-layer result leaves two coupled tasks:

* Bound the degree-at-most-three core terms using inequalities among finite harmonic sums at the same cutoff, while retaining the positive tails and the cutoff-order correlation displayed above.
* Include the 257 leading-zero terms, whose inverse-index factors and signs must be combined with the core before asserting positivity of $P_{ij}$.

No broad coefficient scan or large finite core was used for this checkpoint. The result is an exact positive high-layer decomposition and a precise obstruction to discarding finite-cutoff correlations. Neither a uniform lower bound for the full principal tensor nor a counterexample to it has been obtained.

## Reproduction

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-face/principal-structure.py
```

The command reconstructs the exact harmonic polynomial, checks both displayed highest-layer identities and the vanishing degree-five layer, derives the endpoint polynomial using the exact MZV table, and certifies the sign of its formal diagnostic value. The source hash is retained in `principal-structure.json`.

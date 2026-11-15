# Uniform four-loop principal certificate

Status: **all mixed Taylor coefficients of the complete 422-term four-loop principal tensor are proved positive**, including the 257 terms with a leading-zero HPL word. The proof supplies a uniform quantitative reserve and has no derivative cutoff. Its stronger polynomial bound is subsequently combined with the remainder in the [complete four-loop mixed face proof](face-uniform.md). The present result concerns the principal tensor itself. This new derivation awaits independent review.

## Result

Let $S_4(x,y)$ be [normal-family-principal-tensor.json](normal-family-principal-tensor.json), with the actual noncosmic coupling normalization. In the notation of [normal-family.md](normal-family.md),

$$
S_4(x,y)=\sum_{j\ge1}\bigl(A_j(x)-A_j(0)\bigr)y^j.
$$

The result is the coefficientwise inequality

$$
\boxed{
S_4(x,y)\succeq\frac{10691}{500}H_1(x)H_1(y).
}
$$

Equivalently,

$$
\boxed{
ij[x^iy^j]S_4\ge\frac{10691}{500}=21.382
\qquad(i,j\ge1).
}
$$

It follows that, for every normal order $j$,

$$
A_j(x)-A_j(0)\succeq\frac{10691}{500j}H_1(x).
$$

The HPL series converge for $|x|,|y|<1$. Thus for $r,s\ge1$ and $0<x,y<1$,

$$
\partial_x^r\partial_y^sS_4(x,y)
\ge\frac{10691}{500}
\frac{(r-1)!(s-1)!}{(1-x)^r(1-y)^s}>0.
$$

This reserve may be used to dominate a negative part of the lower-polynomial remainder; that remainder need not be proved separately positive.

## Exact coefficient reduction

For strict finite harmonic sums, write

$$
H_N(a_1,\ldots,a_d)=
\sum_{N\ge n_1>\cdots>n_d\ge1}
\frac1{n_1^{a_1}\cdots n_d^{a_d}}.
$$

The coefficient identity

$$
i[x^i]H_{0^{a_1-1}1\cdots0^{a_d-1}1}(x)
=i^{1-a_1}H_{i-1}(a_2,\ldots,a_d)
$$

turns the 422 tensor terms into an exact expression for

$$
P_{ij}=ij[x^iy^j]S_4.
$$

Finite stuffle identities eliminate every leading-one harmonic sum in favor of powers of

$$
h=H_{i-1}(1),\qquad k=H_{j-1}(1)
$$

and convergent finite sums $H_{i-1}(\boldsymbol a)$, $H_{j-1}(\boldsymbol a)$ with $a_1\ge2$. The result is a polynomial in $h,k$, inverse indices $r_i=1/i,r_j=1/j$, and these convergent sums. All weights needed for the convergent sums are at most six.

For every admissible composition, make the **exact** substitution

$$
H_{i-1}(\boldsymbol a)=\zeta(\boldsymbol a)-t_{i,\boldsymbol a},
\qquad t_{i,\boldsymbol a}\ge0,
$$

and similarly for the second index. The endpoint values are the exact low-weight MZV expressions derived in [principal_mzv.py](principal_mzv.py). The resulting full coefficient polynomial has 487 additive terms.

This substitution is performed before interval bounds are applied. In particular,

$$
2\zeta_2-H_{i-1}^{(2)}-H_{j-1}^{(2)}
=t_{i,(2)}+t_{j,(2)}
$$

remains nonnegative algebraically. No finite harmonic sum is simply replaced by its endpoint value. Once these cancellations are retained, the proof succeeds on a larger rectangular parameter set, so no assumption on the ordering of $i$ and $j$ is needed.

## Infinite bulk region

For every $i,j\ge8$, define

$$
h_0=H_7=\frac{363}{140},\qquad h=h_0+X,\quad k=h_0+Y,
\qquad X,Y\ge0.
$$

The remaining parameters satisfy

$$
0\le r_i,r_j\le\frac18,
$$

and, for each admissible composition,

$$
0\le t_{i,\boldsymbol a},t_{j,\boldsymbol a}
\le\zeta(\boldsymbol a)-H_7(\boldsymbol a).
$$

Expand the exact coefficient polynomial in $X,Y$. It has 24 nonzero coefficients. Each coefficient is a polynomial in the bounded inverse-index and tail parameters and the zeta constants. Exact rational interval arithmetic proves every coefficient nonnegative throughout the displayed parameter box. The constant coefficient has a lower bound greater than $34.4761976863$.

Therefore

$$
P_{ij}>34\qquad(i,j\ge8).
$$

The decimal only summarizes a stored rational bound. This covers the whole infinite bulk region, not a collection of sampled large indices. The stronger positive polynomial before discarding $X,Y$ is retained explicitly in [principal-bulk-reserve.json](principal-bulk-reserve.json). Each row gives an exact rational coefficient lower bound and a simpler downward-rounded alternative. The leading coefficients $1/128$ of $X^5Y,XY^5$ and $1/64$ of $X^3Y^3$ are preserved exactly. This polynomial can be combined with a remainder bound before taking a constant reserve.

## Infinite edge region

There are fourteen remaining infinite strips:

$$
i=r,\ j\ge8\quad\text{or}\quad j=r,\ i\ge8,
\qquad r=1,\ldots,7.
$$

For each fixed index, its inverse, harmonic number, and every finite harmonic sum are substituted **exactly** before bounding the other index. For the free index, use the same nonnegative harmonic shift and tail box as above.

The coefficient polynomial on each strip is a polynomial of degree at most five in one nonnegative shifted harmonic number. All six coefficients on each of the fourteen strips have nonnegative rigorous rational bounds. The smallest constant lower bound among the strips is greater than $27.0629208910$.

Thus

$$
P_{ij}>27
$$

on every infinite edge strip. This step treats all normal orders simultaneously; it does not enumerate separate normal-family functions.

## Forced finite corner

Only the 49 pairs

$$
1\le i,j\le7
$$

remain after the analytic regions are covered. Their normalized coefficients are computed as exact polynomials in the zeta constants, using the finite harmonic coefficient formula directly. Every one has a positive rational enclosure.

The smallest lower bound occurs at $(i,j)=(2,2)$ and is greater than $21.3827892475$. Rounding this rational lower bound downward to denominator $1000$ gives $10691/500$. The bulk and strip bounds are larger, which proves the stated uniform reserve.

The 49 calculations are a finite base case forced by the analytic covering argument. They are not used to infer behavior at untested indices.

## Arithmetic certificate

All polynomial transformations, finite harmonic sums, shifts, and interval operations are exact rational arithmetic. For $s\in\{2,3,5,7\}$, the existing elementary zeta enclosure uses

$$
N=10000,\quad D=10^{30},\quad
A_s=\sum_{n=1}^{N}\left\lfloor D/n^s\right\rfloor,
$$

and

$$
\frac{A_s}{D}+\frac1{(s-1)(N+1)^{s-1}}
\le\zeta_s\le
\frac{A_s+N}{D}+\frac1{(s-1)N^{s-1}}.
$$

Every endpoint MZV is first expressed exactly in these single zeta values. Its tail upper bound is the rational endpoint upper bound minus the exact finite harmonic sum through cutoff seven.

Each bounded-parameter polynomial is expanded into monomials. All parameters in these monomials have nonnegative intervals. Positive monomials use lower endpoints for the lower bound; negative monomials use upper endpoints. Summing these rational contributions gives a rigorous enclosure. Dependencies may enlarge the interval, but cannot invalidate it; the important cancellations were performed symbolically before this step.

The [machine certificate](principal-uniform-new.json) contains:

* The source SHA-256 and the exact arithmetic method.
* Bounds for all 24 bulk polynomial coefficients.
* Bounds for all 84 edge polynomial coefficients.
* The 49 exact corner polynomials and their rational enclosures.
* The common normalized coefficient reserve.

Reproduce it with

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-face/principal-uniform-new.py
```

The command fails if any required interval sign or corner sign fails. It reconstructs the complete normalized coefficient from the 422-term source; it does not rely on the earlier highest-layer check or on a numerical coefficient scan.

## Remaining scope

This closes the uniform principal-part problem left open in [principal-structure.md](principal-structure.md). The actual face amplitude also contains the lower-polynomial normal remainder. The present theorem provides a positive reserve for its comparison; the subsequent [principal-residual bound](principal-residual.md), directional bounds, and finite certificate complete the [full mixed face theorem](face-uniform.md).

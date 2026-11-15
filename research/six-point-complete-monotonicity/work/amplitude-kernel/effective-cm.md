# Complete monotonicity of the effective counterterm

Date: 2026-11-15. The effective counterterm in the exact three-loop decomposition is now proved completely monotone on the entire unit cube. This closes the all-index coefficient inequality that was left open in [effective-series.md](effective-series.md). The proof combines uniform analytic bounds for every infinite family with exact rational certificates for the finite complement. It has not been independently reviewed.

## Theorem

Use the functions and fixed amplitude normalization in [amplitude-kernel.md](../amplitude-kernel.md). Define

\[
F(u,v,w)=-C_{\rm eff}(u,v,w),
\qquad C_{\rm eff}=C+C_{\rm b}+C_{\rm R}.
\]

For every multiindex \(\alpha\in\mathbb Z_{\ge0}^3\),

\[
\boxed{
(-1)^{|\alpha|}\partial^\alpha F(u,v,w)>0
\qquad (u,v,w)\in(0,1)^3.
}
\]

The function is smooth there. The statement includes the zeroth derivative. Its domain is intentionally bounded: the established negative large-diagonal asymptotic of \(F\) excludes an extension to the whole positive octant.

The established decomposition

\[
\partial_u\partial_v\partial_w\mathcal E^{(3)}
=\mathcal I_\eta+F
\]

and [complete monotonicity of \(\mathcal I_\eta\)](../amplitude-kernel.md) therefore imply

\[
\boxed{
(-1)^{|\beta|}\partial^\beta
\bigl(\partial_u\partial_v\partial_w\mathcal E^{(3)}\bigr)>0
\qquad\text{on }(0,1)^3
}
\]

for every \(\beta\ge0\). Equivalently, every signed derivative of \(-\mathcal E^{(3)}\) involving all three variables has the required sign on that cube. [The full three-loop synthesis](../three-loop-cm.md) combines this bulk result with the boundary derivative and value arguments to complete the amplitude theorem on the simplex.

## Coefficient reduction

Put \(z=1-u\), \(y=1-v\), \(t=1-w\). The exact representations give a holomorphic function in the polydisk \(|z|,|y|,|t|<1\), with

\[
F(1-z,1-y,1-t)=\sum_{i,j,k\ge0}e_{ijk}z^iy^jt^k.
\]

The coefficients are symmetric in the three indices. The full derivation in [the coefficient note](effective-series.md) gives

\[
16e_{ijk}=A_{ij}+A_{jk}+A_{ki}-E_{ijk}-D_{ijk},
\qquad A=A^W+3A^m.
\tag{1}
\]

Here \(A^W\) is the physical pair moment, \(A^m\) the second centered Mellin pair moment, \(E\) the exact elementary subtraction, and \(D\) the scalar-hexagon cumulative term. Every term of the amplitude counterterm is retained in (1).

The proof uses three uniform ingredients:

* [The elementary grouping](effective-elementary.md) writes \(E\) as a cubic harmonic polynomial plus controlled finite harmonic tails.
* [The pair bounds](effective-pair.md) retain the Mellin variance correction and the exact axis surplus. With the physical moment bound, they give the exact harmonic lower gap in [effective-domination.md](effective-domination.md). The variance correction cancels harmonic constants that a Jensen-only estimate would miss.
* [The scalar-hexagon bound](effective-hexagon-bound.md) controls \(D\) by a compact positive parameter integral. In particular \(D_{0jk}\le0\); for positive indices it is bounded by a cubic polynomial in shifted harmonic numbers.

This argument uses the cyclic sum before applying uniform bounds. Neither a constant comparison between the physical and enveloping ladders nor monotonicity of \(e_{ijk}\) in its indices is assumed.

## Exhaustive index partition

By symmetry take \(0\le i\le j\le k\). The following disjoint cases exhaust all triples.

| Index region | Proof | Strict positive certificate |
| --- | --- | --- |
| \(i=j=0\), any \(k\ge0\) | [Exact edge theorem](effective-edge.md) | \(e_{000}>1/600\); \(16e_{00k}>3H_k+99/200\) for \(k\ge1\) |
| \(1\le i\le j\le k\le4\) | [Twenty exact finite cases](../effective-pair-family/positive-initial.json) | Every rational lower enclosure is positive |
| \(i=0\), \(1\le j\le k\le4\) | [Ten exact finite cases](../effective-pair-family/initial.json) | Every rational lower enclosure is positive |
| \(5\le i\le j\le k\) | [Uniform interior theorem](effective-domination.md) | \(16e_{ijk}>176603/108000\) |
| \(1\le i\le4\), \(5\le j\le k\) | [One small positive index](effective-small-strip.md) | Four increasing bilinear bounds; minimum margin \(201/40\) |
| \(1\le i\le j\le4\), \(k\ge5\) | [A fixed positive pair](effective-small-pair.md) | Ten increasing affine bounds; minimum margin \(43/270\) |
| \(i=0\), \(5\le j\le k\) | [Zero slab](effective-zero-slab.md) | A uniformly positive bilinear bound |
| \(i=0\), \(1\le j\le4\), \(k\ge5\) | [A fixed zero-containing pair](../effective-pair-family.md) | Four increasing affine bounds; minimum margin \(1657/216\) |

Margins for the infinite-family inequalities in the last five rows bound \(16e\), not \(e\). The finite certificates use \(e\) directly. The fixed-positive-pair formulas include the constant subtraction \(-H_{i-1}H_{j-1}\) from the scalar bound; its omission in the initial exploratory table was corrected before this theorem was assembled.

The cut at five is an analytic partition threshold. There is no assumption that a finite coefficient box controls an unproved tail: each unbounded region has a separate uniform proof, including arbitrarily unequal indices.

## Finite certificate

Exactly thirty ordered triples remain after the infinite-family arguments: twenty positive triples and ten triples containing exactly one zero. The five ordered triples in the reference box with two zeros are already covered by the edge theorem.

Every remaining coefficient is computed from the exact finite formula (1) as

\[
e_{ijk}=a_{ijk}\zeta_4+b_{ijk}\zeta_2+c_{ijk},
\qquad a_{ijk},b_{ijk},c_{ijk}\in\mathbb Q.
\]

Using \(\zeta_4=2\zeta_2^2/5\), rational interval arithmetic proves each sign. The zeta enclosure comes from a finite rational sum with integral-test remainder, as used in the earlier HPL certificate; no floating-point sign is used. Each record preserves the rational triple, the resulting polynomial, both rational enclosure endpoints, and the source hash.

For example,

\[
e_{011}=\frac{35}{4}\zeta_4-\frac{19}{6}\zeta_2-\frac{77}{24},
\]

\[
e_{111}=\frac{63}{4}\zeta_4-\frac{151}{24}\zeta_2-\frac{259}{48}.
\]

These are the smallest certified coefficients within their respective finite groups, with positive lower enclosures approximately \(1.0530370098\) and \(1.3013806252\). The decimals are descriptive only; the [zero-containing certificate](../effective-pair-family/initial.json) and [positive certificate](../effective-pair-family/positive-initial.json) contain the exact bounds.

The finite reproduction scripts are [initial.py](../effective-pair-family/initial.py) and [positive-initial.py](../effective-pair-family/positive-initial.py). The uniform affine zero-containing bounds are reproduced by [zero-bound.py](../effective-pair-family/zero-bound.py). The all-large harmonic identity is reproduced by [effective-domination.py](effective-domination.py); the two positive small-index reductions have [one-small](effective_small_strip.py) and [two-small](effective_small_pair.py) rational-arithmetic scripts. These calculations were run during the derivations; no additional numerical scan is part of the proof.

## Passage to every derivative

The exhaustive partition proves \(e_{ijk}>0\) for all indices. Absolute convergence on compact subpolydisks permits termwise differentiation. For \(\alpha=(p,q,r)\),

\[
\begin{aligned}
(-1)^{p+q+r}\partial_u^p\partial_v^q\partial_w^r F
=\sum_{i\ge p,j\ge q,k\ge r}
e_{ijk}\frac{i!j!k!}{(i-p)!(j-q)!(k-r)!}
z^{i-p}y^{j-q}t^{k-r}.
\end{aligned}
\]

Every summand is nonnegative for \(0<u,v,w<1\), and the term \((i,j,k)=(p,q,r)\) is strictly positive. This proves the theorem, including smoothness and strictness for each fixed derivative order. The argument is uniform in the sense that there is no maximum derivative order; it does not assert a common lower bound over all orders or all points.

The failed stronger properties recorded in the coefficient and counterterm route notes remain valid: the numerator without its \((uvw)^{-1}\) factor need not be CM, the coefficient array need not increase in every index, and the cube theorem does not extend to the positive octant.

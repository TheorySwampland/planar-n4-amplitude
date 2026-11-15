# Uniform face proof

Status: **all mixed-derivative signs of the actual three-loop amplitude on the face $w=1$ are proved**. The argument combines an analytic bound valid at every sufficiently large pair of indices, the already-proved first normal family, and a finite directed-integer certificate for the exact remaining region. The new result awaits independent review.

## Theorem

In the task's noncosmic BDS-like normalization and coupling $a$, let

$$
F(x,y)=-\mathcal E^{(3)}(1-x,1-y,1),\qquad 0<x,y<1.
$$

Then

$$
[x^iy^j]F(x,y)>0\qquad(i,j\ge1).
$$

Consequently,

$$
\boxed{(-1)^{i+j}\partial_u^i\partial_v^j
[-\mathcal E^{(3)}](u,v,1)>0
\quad(0<u,v<1,\ i,j\ge1).}
$$

The value and pure derivatives are not inferred from this mixed-sector argument. The face lies outside the original domain $P$; this theorem supplies the mixed boundary data needed for a separate transport argument from full-support bulk signs.

## Exact input

The finite radial representation [radial.json](radial.json), derived by [derive.py](derive.py) from the unchanged noncosmic author coproduct system, writes $F$ in iterated integrals $G_w(x,y)$ with kernels

$$
\omega_0=dt/t,\qquad
\omega_1=x\,dt/(1-tx),\qquad
\omega_2=y\,dt/(1-ty).
$$

Each word ends in $1$ or $2$, has nonnegative Taylor coefficients, and is analytic on $|x|,|y|<1$. The mixed sector contains 262 words. Its word coefficients are exactly invariant under $1\leftrightarrow2$, so its Taylor coefficients satisfy $c_{ij}=c_{ji}$.

Words containing only one color, and the constant term, do not contribute to any $c_{ij}$ with $i,j\ge1$. All comparisons below concern this mixed sector. Write $A\succeq B$ for coefficientwise nonnegativity of $A-B$.

## Covered-tail lemma

Let $p=a_1\cdots a_k$ be a word using only the letters $1,2$, containing each color appearing in a tail $w$. Suppose $G_w(1,1)=M<\infty$. Then

$$
\boxed{G_{pw}(x,y)\preceq M\,G_p(x,y).}
$$

Here is a coefficient proof. Expand the tail into nonnegative monomials $x^ry^s$. A contribution obtained by integrating this monomial through the prefix chooses positive increments $n_1,\ldots,n_k$, of the corresponding colors. Its nested denominator is

$$
\prod_{a=1}^k\left(r+s+\sum_{b=a}^k n_b\right).
$$

Transfer the tail degree $r$ to the innermost occurrence of color $1$ in the prefix, and the tail degree $s$ to the innermost occurrence of color $2$. The resulting positive prefix increments have exactly the same final bidegree. Every resulting nested denominator is no larger than the displayed denominator: a tail degree remains in an inner sum only when its assigned prefix occurrence belongs to that sum. Thus the corresponding contribution to $G_p$ is at least as large. For a fixed $(r,s)$, this is an injection into the prefix increment choices, so the prefix integral of $x^ry^s$ is bounded coefficientwise by $G_p$. Summing the nonnegative tail coefficients gives the factor $M$.

The certificate uses this lemma only by splitting a negative mixed word immediately before its first zero. Its prefix contains both colors, and its tail has length at most four and begins with zero. Setting $x=y=1$ turns both nonzero colors into the ordinary HPL letter $1$. The required endpoint values are

| Tail after identifying $2$ with $1$ | Endpoint |
| --- | --- |
| $01$ | $\zeta_2$ |
| $001$, $011$ | $\zeta_3$ |
| $0001$, $0111$ | $\zeta_4$ |
| $0011$ | $\zeta_4/4$ |
| $0101$ | $3\zeta_4/4$ |

These are the standard weight-at-most-four Euler, shuffle/stuffle, and duality identities used in the previous HPL proofs. The exact relation $\zeta_4=2\zeta_2^2/5$ is retained.

## Global coefficient lower bound

Put $q=\zeta_2$, $s=\zeta_3$, and write $H_{1^r}(x)=(-\log(1-x))^r/r!$. Applying the lemma to every negative word containing zero, dropping positive words containing zero, and grouping the remaining binary shuffles gives the exact bound

$$
\boxed{
\begin{aligned}
F_{\rm mixed}(x,y)\succeq{}&
\frac38\bigl[H_{1111}(x)H_{11}(y)+H_{11}(x)H_{1111}(y)\bigr]\\
&-\frac q4H_{11}(x)H_{11}(y)\\
&-\frac{3s}{4}\bigl[H_{11}(x)H_1(y)+H_1(x)H_{11}(y)\bigr]\\
&-\frac{11q^2}{40}H_1(x)H_1(y).
\end{aligned}}
$$

This is a bound on the complete physical mixed combination, not a sign claim for isolated ladders. [uniform-certificate.py](uniform-certificate.py) checks its finite word algebra exactly. The output records every covered-tail gap, every dropped positive word, and the nonnegative binary-word residual. In particular, the negative constants in this lower bound have not been discarded.

For an index $i\ge1$, set

$$
h_i=H_{i-1},\qquad
p_i=H_{i-1}^{(2)},\qquad
r_i=H_{i-1}^{(3)}.
$$

The coefficients of $H_1$, $H_{11}$, and $H_{1111}$ are respectively $1/i$, $h_i/i$, and

$$
\frac{e_{3,i}}i,
\qquad e_{3,i}=\frac{h_i^3-3h_ip_i+2r_i}{6}
\ge\frac{h_i^3}{6}-\frac{q h_i}{2}.
$$

Therefore, for every $i,j\ge1$,

$$
\boxed{
\begin{aligned}
ij\,c_{ij}\ge{}&h_ih_j
\left[\frac{h_i^2+h_j^2}{16}-\frac{5q}{8}\right]\\
&-\frac{3s}{4}(h_i+h_j)-\frac{11q^2}{40}.
\end{aligned}}
$$

For $i,j\ge2$, both harmonic numbers are positive. Dividing the right-hand side by $h_ih_j$ gives

$$
\Psi(a,b)=\frac{a^2+b^2}{16}-\frac{5q}{8}
-\frac{3s}{4}\left(\frac1a+\frac1b\right)
-\frac{11q^2}{40ab},\qquad a,b>0.
$$

This function is strictly increasing in each argument. That fact makes the bound uniform rather than an asymptotic approximation.

## Infinite region and finite remainder

Exact rational harmonic sums give $H_{31}>4$ and $H_{255}>6$. Rigorous rational zeta bounds give

$$
\Psi(6,1)=\frac{37}{16}-\frac{5q}{8}-\frac{7s}{8}
-\frac{11q^2}{240}>0.1086002102132425,
$$

$$
\Psi(4,4)=2-\frac{5q}{8}-\frac{3s}{8}
-\frac{11q^2}{640}>0.4746387896786881.
$$

The following cases cover all pairs of positive indices:

| Index region | Reason for positivity |
| --- | --- |
| $\min(i,j)=1$ | The previously proved [first normal family](strip-proof.md), with exact symmetry |
| $\max(i,j)\ge256$ and $\min(i,j)\ge2$ | Monotonicity of $\Psi$ and the bound at $(6,1)$ |
| $\min(i,j)\ge32$ | Monotonicity of $\Psi$ and the bound at $(4,4)$ |
| $2\le j\le31$, $j\le i\le255$, and the transposed region | Finite exact directed-interval certificate |

The finite region contains exactly

$$
\sum_{j=2}^{31}(256-j)=7185
$$

index pairs after symmetry. Its size is a consequence of the analytic bounds. It is not an arbitrarily chosen derivative cutoff.

## Directed-integer certificate

For a word $w$, the exact coefficient recurrences are

$$
c_{0w}(i,j)=\frac{c_w(i,j)}{i+j},\quad
c_{1w}(i,j)=\frac{\sum_{r<i}c_w(r,j)}{i+j},\quad
c_{2w}(i,j)=\frac{\sum_{s<j}c_w(i,s)}{i+j}.
$$

The base coefficient is one at $(0,0)$ and zero elsewhere. The program encloses each coefficient between integers divided by $10^{60}$. Every addition is exact; every division is rounded downward for the lower endpoint and upward for the upper endpoint. Negative amplitude weights reverse the interval endpoints in the usual way. The zeta intervals are the same finite rational sums plus integral-test tail used in the earlier certificates.

All **7,185** lower endpoints are strictly positive. The smallest lower endpoint in this finite region occurs at $(255,31)$ and is greater than $0.01262780761807552$. This number is a lower bound only for the checked finite region, not for all coefficients at arbitrarily large indices. The saved [uniform-certificate.json](uniform-certificate.json) contains the integer enclosure for every required pair, the source hash, the exact analytic-tail data, and the zeta bounds.

The computation uses no floating-point arithmetic for a sign claim. Decimals in this note merely display conservative versions of positive rational bounds.

## From coefficients to derivatives

Every radial word is analytic and absolutely convergent on the bidisk $|x|,|y|<1$. Thus arbitrary mixed derivatives can be taken termwise. Terms involving only one color disappear after differentiating in both variables. Every surviving coefficient is positive by the exhaustive index partition above, and the term with precisely the requested bidegree is already strictly positive. Hence every requested mixed derivative is strictly positive throughout $0<x,y<1$, proving the theorem.

No sign assumption about the three-loop logarithm is used. No independent-variable derivative is inferred from a diagonal restriction. The prescribed amplitude constant is retained, although it does not enter this mixed sector.

## Uniform principal-part byproduct

A separate complementary derivation proves the 53-term principal tensor generating function from [normal-family.md](normal-family.md) satisfies

$$
S(x,y)\succeq\frac{16739}{48000}H_1(x)H_1(y).
$$

The [principal-part proof](principal-uniform.md) keeps the harmonic tails symbolic and uses finite stuffle identities, without an index scan. The full face theorem above does not require separate positivity of the lower-polynomial remainder: it controls the complete radial combination directly. The principal-part reserve remains useful for seeking a simpler analytic representation or extending the method to higher weights.

## Reproduction

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/three-loop-face/uniform-certificate.py
```

This reproduces the finite word decomposition, the exact threshold inequalities, and the directed certificate for precisely the remaining index region. It uses the already established first-normal-family theorem as the boundary case. The radial representation itself is reproduced by `three-loop-face/derive.py` from the retained author coproduct data.

The result resolves the full bivariate face requirement. Bulk full-support derivative signs and the all-loop amplitude proposition are separate requirements.

# Refined four-loop face tail

The complete principal tensor, rather than only its highest harmonic layer, gives a substantially smaller analytic complement. The directional bounds below apply to the actual noncosmic amplitude

$$
F(x,y)=\mathcal E^{(4)}(1-x,1-y,1),
\qquad c_{ij}=[x^iy^j]F,
$$

with the exact source and normalization retained in [the face note](../four-loop-face.md). Every statement here concerns mixed coefficients, $i,j\ge1$. The finite complement has subsequently been certified in [the complete face proof](face-uniform.md); the present note supplies its infinite directional region. No three-variable bulk derivative theorem is asserted. The new derivations await independent review.

## Principal compensation

Let $S_4$ be the exact 422-term principal tensor from [the all-normal reduction](normal-family.md), and define

$$
S_{\mathrm{sym}}(x,y)=\frac12\{S_4(x,y)+S_4(y,x)\},
\qquad R=F_{\mathrm{mixed}}-S_{\mathrm{sym}}.
$$

The exact colored-word subtraction and its coefficientwise residual bounds are stored in [principal-residual.json](principal-residual.json) and the [residual generator](principal-residual.py). The [uniform principal theorem](principal-uniform-new.md) proves all mixed coefficients of $S_4$ positive, and retains much more information than its constant reserve: its normalized coefficients are bounded below by explicit polynomials in shifted harmonic numbers.

Write

$$
h=H_{i-1},\quad k=H_{j-1},\quad h_0=H_7=\frac{363}{140}.
$$

For $i,j\ge8$, let $B(X,Y)$ denote the rational positive-coefficient polynomial in [principal-bulk-reserve.json](principal-bulk-reserve.json), and set

$$
B_{\mathrm{sym}}(X,Y)=\frac12\{B(X,Y)+B(Y,X)\}.
$$

Then

$$
ij[x^iy^j]S_{\mathrm{sym}}
\ge B_{\mathrm{sym}}(h-h_0,k-h_0).
$$

For a fixed index $j=r\in\{1,\ldots,7\}$, the principal certificate instead provides two exact rational lower polynomials, one for each tensor orientation. Their average, denoted $B_r(h-h_0)$, is valid for every free index $i\ge8$. This preserves the five leading harmonic powers on each strip; replacing the principal part by its constant reserve would lose precisely the growth needed here.

For either $N=3$ or $N=8$, the residual certificate gives

$$
R\succeq\sum_{a,b}\rho_{ab}^{(N)}H_{1^a}(x)H_{1^b}(y)
\qquad\text{on coefficients with }i,j\ge N.
$$

All displayed $\rho_{ab}^{(N)}$ are negative. The bounds use exact endpoint MZVs through weight six and the covered-tail inequality. When deleting a zero letter, the inner degree is at least $2N$ if neither color has occurred outside it, at least $N$ if only one color has occurred, and at least the remaining nonzero depth in every case. These index-aware factors are applied before the zero-free color-word minima are taken. The exact residual tables are [the $N=3$ table](principal-residual-tail-3.json) and [the $N=8$ table](principal-residual-tail-8.json).

## Symmetric bulk bound

The [principal-residual bulk certificate](principal-residual-bulk-64.json) combines the full positive polynomial with the residual bound at minimum index $64$. It proves

$$
c_{ij}>0\qquad\text{if }H_{i-1},H_{j-1}\ge\frac{81}{16}.
$$

Every coefficient of the resulting lower polynomial after the two harmonic shifts by $81/16$ has a strictly positive exact rational enclosure. The smallest enclosure is $1/128$, and the constant exceeds $27.4523$. The threshold is self-consistent with the index range used in the residual: it forces both indices at least $90$, because

$$
H_{88}<\frac{81}{16}<H_{89}.
$$

Thus the simple index condition $i,j\ge90$ is covered. The [principal-residual note](principal-residual.md) gives the complete combination and its exact reproducible source. The directional estimates below cover the infinite strips with a smaller normal index, leaving a substantially smaller finite complement than the earlier direct radial bound.

## Directional harmonic bound

Let

$$
e_m(n)=e_m\left(1,\frac12,\ldots,\frac1n\right),
\qquad e_0(n)=1.
$$

The coefficient identity and elementary upper bound are

$$
i[x^i]H_{1^a}(x)=e_{a-1}(i-1)
\le\frac{h^{a-1}}{(a-1)!}.
$$

The finite sums $e_m(n)$ are monotone in $n$. Thus, throughout a normal-index band $l\le j\le u$ with $l\ge8$,

$$
\begin{aligned}
ijc_{ij}\ge P_{l,u}(h)
={}&B_{\mathrm{sym}}(h-h_0,H_{l-1}-h_0)\\
&+\sum_{a,b}\rho_{ab}^{(8)}
\frac{h^{a-1}}{(a-1)!}e_{b-1}(u-1).
\end{aligned}
$$

The positive principal polynomial uses the lower normal endpoint; the negative residual uses the exact elementary moments at the upper endpoint. Both inequalities have the required direction. For the five fixed strips $j=r=3,\ldots,7$, replace the first term by $B_r(h-h_0)$ and the residual coefficients by $\rho_{ab}^{(3)}$.

These are degree-at-most-five polynomials in $h$, with exact rational and zeta coefficients. [principal-band.py](principal-band.py) constructs them without evaluating any amplitude Taylor coefficient. It proves the following thresholds by expanding $P_{l,u}(a+T)$ and enclosing every coefficient from below by a nonnegative rational number. The constant enclosure is strictly positive in every row. Exchange symmetry supplies the transposed strip or band.

| Normal index $j$ | Sufficient $H_{i-1}$ |
| --- | --- |
| $3$ | $67/8$ |
| $4$ | $33/4$ |
| $5$ | $33/4$ |
| $6$ | $65/8$ |
| $7$ | $8$ |
| $8$–$11$ | $31/4$ |
| $12$–$15$ | $59/8$ |
| $16$–$23$ | $57/8$ |
| $24$–$31$ | $27/4$ |
| $32$–$47$ | $53/8$ |
| $48$–$63$ | $49/8$ |
| $64$–$95$ | $6$ |
| $96$–$127$ | $11/2$ |
| $128$–$191$ | $43/8$ |
| $192$–$255$ | $19/4$ |

The entire finite symbolic certificate, including the lower polynomial and every shifted coefficient enclosure, is [principal-band.json](principal-band.json). These regions combine with the independent symmetric principal-residual bound and the already proved first two normal families. The actual finite complement is covered by the subsequent [rigorous interval certificate](certificate-engine.md); positivity there is not inferred from the growth of the lower polynomial outside these regions.

## Positive inner-index retention

A complementary refinement preserves five explicit positive shuffle products before applying covered-tail bounds. [The compensated product proof](product-regroup.md) gives their exact allocation and negative residual coefficients. It improves the symmetric harmonic threshold from $7$ to $53/8$ without an amplitude coefficient grid.

The product bound can be strengthened further by retaining several inner summation indices. For $r,s\ge1$ and $n>M$, the exact positive sum gives

$$
n[x^n]H_{1^r0^s1}(x)
\ge\sum_{m=1}^{M}\frac1{m^{s+1}}
 e_{r-1}\left(\frac1{m+1},\ldots,\frac1{n-1}\right).
$$

With $h=H_{n-1}$, each elementary factor of order $d\ge2$ obeys

$$
e_d\left(\frac1{m+1},\ldots,\frac1{n-1}\right)
\ge\frac{(h-H_m)^d-\binom d2(\zeta_2-H_m^{(2)})(h-H_m)^{d-2}}{d!}.
$$

This follows from the repeated-index union bound, with the second power sum bounded by its positive infinite tail. Orders zero and one are exact. No finite tail is replaced by a fixed positive lower constant.

Taking $M=8$ in the five extracted products gives a rigorous symmetric threshold $h,k\ge13/2$ and the asymmetric corners

$$
(h,k)\ge(3,75/8),\ (4,69/8),\ (5,63/8),\ (6,7),
$$

together with their transposes. These rectangles have both indices greater than $M$. Multiplication of lower bounds is justified as follows: the depth-four pure factors are nonnegative for harmonic number at least $3$; the two depth-two backbone factors have nonnegative linear bounds once the harmonic number is at least $H_8$; every other potentially signed lower factor is multiplied by an exact nonnegative linear factor or a strictly positive constant.

Exact finite normal moments also produce the banded lower polynomials recorded in [refined-band.json](refined-band.json). For these bands only the free index must exceed $M$; the normal factor is evaluated exactly before applying its monotone lower endpoint. Every free-index lower factor is nonnegative for $h\ge5$, verified in the same exact polynomial arithmetic. This establishes the conditions needed when multiplying by a normal-endpoint lower bound.

[refined-band.py](refined-band.py) reproduces the entire bounded calculation. The principal-residual method gives stronger thresholds, so this product refinement is retained as a constructive subsidiary mechanism rather than as the current finite-complement boundary.

## Artifact

The earlier [refined-tail.py](refined-tail.py) and [refined-threshold.py](refined-threshold.py) replace coarse endpoint estimates by exact MZVs and use the same index-aware zero denominators directly on the original radial expression. They improve lower-polynomial constants but leave the earlier integer thresholds $7$ and $12$ unchanged. Their output is preserved to distinguish this bounded refinement from the stronger compensation mechanism above.

Run the new directional and positive-inner-index certificates from the repository root with

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-face/principal-band.py
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-face/refined-band.py
```

Both use the existing exact rational zeta interval routine and fail if any asserted sign does not hold. They calculate symbolic harmonic lower bounds only. No finite amplitude region is implicitly counted as verified by these commands.

# Principal compensation for the four-loop mixed tail

The complete four-loop face satisfies

$$
c_{ij}=[x^iy^j]\mathcal E^{(4)}(1-x,1-y,1)>0
\qquad(i,j\ge90).
$$

This is a statement about the actual amplitude, including the remainder of its principal normal-family expression. It supplies the infinite bulk part of the [complete mixed face theorem](../four-loop-face.md), together with the [normal-family theorem](normal-family.md), [principal-band certificate](principal-band.json), and rigorous finite complement. The derivation awaits independent review.

## Exact subtraction

Write $S(x,y)$ for the 422-term principal tensor in [normal-family-principal-tensor.json](normal-family-principal-tensor.json), and set

$$
S_{\mathrm{sym}}(x,y)=\tfrac12\{S(x,y)+S(y,x)\},\qquad
R(x,y)=F_{\mathrm{mixed}}(x,y)-S_{\mathrm{sym}}(x,y).
$$

The colored shuffle identity converts $S_{\mathrm{sym}}$ into 4,188 words. Exact subtraction leaves 3,724 residual words, recorded in [principal-residual.json](principal-residual.json). This is an algebraic identity in the same convergent radial iterated integrals as the original face. No amplitude coefficient has been sampled in constructing it.

The [uniform principal proof](principal-uniform-new.md) establishes positivity of the whole principal tensor, retaining its finite harmonic-tail correlations. For $i,j\ge8$, its stronger output is

$$
ij[x^iy^j]S(x,y)\ge Q(h-h_7,k-h_7),
\qquad h=H_{i-1},\quad k=H_{j-1},\quad h_7=\frac{363}{140}.
$$

The 24 exact rational coefficients of $Q$ are in [principal-bulk-reserve.json](principal-bulk-reserve.json). In particular its leading part is $(X^5Y+XY^5)/128+X^3Y^3/64$, and every remaining coefficient is positive. Symmetrizing this lower bound gives

$$
ij[x^iy^j]S_{\mathrm{sym}}\ge
Q_{\mathrm{sym}}(h-h_7,k-h_7).
$$

## Residual domination

For $i,j\ge N$, [principal-residual.py](principal-residual.py) constructs a coefficientwise lower bound

$$
R\succeq \sum_{a,b}\rho_{ab}^{(N)}
H_{1^a}(x)H_{1^b}(y),\qquad \rho_{ab}^{(N)}<0,
$$

where the comparison is restricted to this index region. The construction retains every zero-free word, discards only nonnegative zero-containing terms, and bounds negative words by the following two established positive-kernel rules.

* If a prefix ends in a nonzero letter and contains both colors, a subsequent convergent zero-led tail is bounded by its exact MZV endpoint times the prefix. Every endpoint needed here has weight at most six and is retained exactly.
* A removed zero divides a coefficient by the total degree of its suffix. This denominator is at least the number of nonzero suffix letters. It is also at least $2N$ if neither color occurs before that zero, and at least $N$ if exactly one color occurs before it. The larger valid lower bound is used. Once both colors occur before the zero, only the suffix-depth bound is used.

After these operations, for each pair $(a,b)$ the least coefficient among its zero-free colored words multiplies their complete shuffle sum $H_{1^a}(x)H_{1^b}(y)$. Every comparison of symbolic zeta coefficients is checked by rational interval arithmetic. For $N=64$, this yields the 17 negative coefficients $\rho_{ab}^{(64)}$ in [principal-residual-tail-64.json](principal-residual-tail-64.json).

The elementary symmetric harmonic sums obey

$$
i[x^i]H_{1^a}(x)=H_{i-1}(\{1\}^{a-1})
\le\frac{h^{a-1}}{(a-1)!}.
$$

Since every $\rho_{ab}^{(64)}$ is negative, the inequality direction gives the explicit complete-amplitude bound

$$
ijc_{ij}\ge P(h,k):=
Q_{\mathrm{sym}}(h-h_7,k-h_7)
+\sum_{a,b}\rho_{ab}^{(64)}
\frac{h^{a-1}k^{b-1}}{(a-1)!(b-1)!}
\qquad(i,j\ge64).
$$

Thus the negative residual terms are compensated by the retained principal polynomial. Bounding the principal only by its uniform constant would lose this compensation.

## Exact harmonic threshold

[principal-residual-bulk.py](principal-residual-bulk.py) expands

$$
P\left(\frac{81}{16}+X,\frac{81}{16}+Y\right).
$$

All 24 nonzero polynomial coefficients have strictly positive exact rational lower endpoints. The smallest is $1/128$, and the constant exceeds $27.4523$. The full polynomial and its directed coefficient bounds, together with hashes of both input certificates, are in [principal-residual-bulk-64.json](principal-residual-bulk-64.json).

Consequently $c_{ij}>0$ whenever $h,k\ge81/16$. This condition entails $i,j\ge64$, so the residual estimate's hypothesis is satisfied. More precisely,

$$
H_{88}<\frac{81}{16}<H_{89},
$$

and hence the stated integer region is exactly $i,j\ge90$.

The retained constant also gives the simple quantitative bound $c_{ij}>27/(ij)$ throughout this region.

This calculation is finite polynomial algebra followed by an infinite-region inequality. It neither presumes positivity in the remaining strips nor replaces their required certificate by numerical samples.

## Reproduction

```sh
uv run --with sympy python research/six-point-complete-monotonicity/work/four-loop-face/principal-residual.py --minimum-index 64
uv run --with sympy python research/six-point-complete-monotonicity/work/four-loop-face/principal-residual-bulk.py
```

The earlier $N=1,3,8$ residual bounds remain available for the narrow normal-index strips. Direct subtraction followed by a constant principal reserve is too coarse; retaining the full positive principal polynomial is the step that lowers the bulk harmonic threshold from the previous value $7$ to $81/16$.

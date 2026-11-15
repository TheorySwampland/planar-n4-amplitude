# Four-loop uniform remainder source

Status: the lower normal remainder has an exact finite representation by positive moment operators and **42 explicit sources**, valid for every integer normal order. Twenty sources preserve one joint harmonic tail, and twelve further sources reduce to five positive moment atoms. The physical multipliers are signed. Neither the full remainder nor the combined deepest source contribution is claimed nonnegative: the latter has an exact negative mixed coefficient. The derivation is new and awaits independent review.

## Scope

Write $F(x,y)=\mathcal E^{(4)}(1-x,1-y,1)$, with the physical normalization $\mathcal E^{(4)}=E_{\mathrm{source}}^{(4)}/16$. The input is the mixed-word part of [radial.json](radial.json). The genuine weight-eight multiple zeta value occurs only in the omitted amplitude constant and is not altered here.

For a colored radial word, set $g_{j,w}(x)=[y^j]G_w(x,y)$. Let $A_{j,w}$ be the coefficient multiplying the formal polynomial power $x^j$ in the polynomial-times-HPL expression for $x^jg_{j,w}$. This is the previously derived principal projection, not Taylor coefficient extraction from its HPL factors. Define

$$
B_{j,w}=g_{j,w}-A_{j,w},\qquad j\ge1,
$$

and use $B_{0,w}=0$: the $j=0$ one-variable HPL is taken entirely into the principal initial condition. The [principal tensor](normal-family-principal-tensor.json) is the generating function of $A_j(x)-A_j(0)$ for the physical linear combination.

At the root, apply $\pi_x f=f(x)-f(0)$ to the generating function of $B_j$. This gives the unsymmetrized remainder $F_{\mathrm{mixed}}-S_4(x,y)$. Averaging it with its $x\leftrightarrow y$ image gives the symmetric remainder in [normal-family-remainder.json](normal-family-remainder.json). Projection is applied at the root; it is not commuted through the moment operators.

## Exact moment identity

On binary HPL words, let $D_aH_{aw}=H_w$ and let $D_a$ annihilate words not beginning with $a$. Both operators annihilate the empty word. Set

$$
L=D_1-D_0,\qquad
T_j=(j-L)^{-1}
=\sum_{r\ge0}\frac{L^r}{j^{r+1}}.
$$

The sum terminates on every finite HPL expression. Introduce three positive operators, for $j\ge1$,

$$
\begin{aligned}
M_j f(x)&=\int_0^1 s^{j-1}f(xs)\,ds,\\
V_j f(x)&=\int_0^1\frac{s^{j-1}f(xs)}{1-xs}\,ds,\\
W_j f(x)&=V_jf(x)-M_jf(x)
=\int_0^1\frac{x s^j f(xs)}{1-xs}\,ds.
\end{aligned}
$$

All preserve nonnegative Taylor coefficients. The exact identity connecting the true moment and its principal part is

$$
\boxed{M_jf=T_jf-V_jD_1T_jf.}
$$

Indeed, $x\partial_x=-L+(1-x)^{-1}D_1$ on binary HPLs, so

$$
\frac{d}{dx}\bigl(x^jT_jf(x)\bigr)
=x^{j-1}\left(f(x)+\frac{D_1T_jf(x)}{1-x}\right).
$$

Integration from zero proves the identity. No limiting replacement of finite harmonic sums is involved.

For $f(x)=\sum_{n\ge0}f_nx^n$, these operators have the particularly simple exact coefficient kernels

$$
\begin{aligned}
[x^n]M_jf&=\frac{f_n}{n+j},\\
[x^n]W_jf&=\frac{\sum_{m=0}^{n-1}f_m}{n+j},\\
[x^n]V_jf&=\frac{\sum_{m=0}^{n}f_m}{n+j}.
\end{aligned}
$$

Thus the representation is also an all-index lattice recurrence with positive transfer coefficients.

## Finite source graph

Let $c_w$ be the physical mixed radial coefficient. For each colored prefix $p$, form the suffix state $F_p=\sum_w c_{pw}G_w$, and denote its principal and remainder normal functions by $A_{p,j}$ and $B_{p,j}$. The colored-word recurrence and the moment identity give

$$
\boxed{
\begin{aligned}
B_{p,j}={}&M_jB_{p0,j}+W_jB_{p1,j}
+M_j\sum_{k=0}^{j-1}B_{p2,k}
+V_jC_{p,j},\\
C_{p,j}={}&A_{p1,j}-D_1A_{p,j}.
\end{aligned}}
$$

An absent child is zero. This is a finite Duhamel expansion: every propagator is positive, while the source retains the physical cancellations.

[remainder-uniform.py](remainder-uniform.py) constructs every source exactly in the finite basis

$$
c\,j^{-r}H_{j-1}(a_1,\ldots,a_d)H_w(x),
$$

with strict finite harmonic sums. Of 5804 raw prefix states, only **42 have nonzero sources**. Every ancestor of a nonzero source is among these 42 states, so all other branches have identically zero remainder and are removed. There are 892 source terms in total. The active state counts by prefix length are

| Prefix length | Source count |
| --- | --- |
| 0 | 1 |
| 1 | 3 |
| 2 | 6 |
| 3 | 12 |
| 4 | 20 |

The complete compact graph, child map, rational-zeta coefficients, and physical source hash are retained in [remainder-uniform.json](remainder-uniform.json). This construction enumerates the finite exact expression; it does not scan normal orders or a bivariate coefficient box.

## Joint tail at the deepest source

Put $q=\zeta_2$, $h=H_{j-1}$, and

$$
\delta_j(x)=2q-H_{j-1}^{(2)}-\operatorname{Li}_2(x).
$$

All twenty sources at prefix length four are rational multiples of $\delta_j(x)/j$. After applying $V_j$, the common source has coefficients

$$
\boxed{
d_{n,j}=[x^n]V_j\frac{\delta_j(x)}j
=\frac{2q-H_{j-1}^{(2)}-H_n^{(2)}}{j(n+j)}>0,
\quad n\ge0,\ j\ge1.
}
$$

The numerator is the sum of two exact positive tails, $\tau_j+\tau_{n+1}$, where $\tau_m=\sum_{r\ge m}r^{-2}$. In particular it must not be replaced by a fixed endpoint margin independent of $n,j$.

There is also a positive joint moment representation. With $\ell(t)=-\log t/(1-t)$,

$$
d_{n,j}=\int_{[0,1]^3}\ell(t)
\left[b^n(abt)^{j-1}+(bt)^n(ab)^{j-1}\right],da\,db\,dt.
$$

This is a moment representation for this source sequence only, not for the full amplitude. It preserves both integer-index tails and supplies a possible starting point for bounding signed source combinations.

More generally, if $f(x)$ has nonnegative coefficients and $F_n=\sum_{m\le n}[x^m]f$, then

$$
\boxed{
[x^n]V_j(\delta_j f)
\ge\frac{q-H_{j-1}^{(2)}}{n+j}F_n\ge0.
}
$$

To prove this, the cumulative coefficient of $\operatorname{Li}_2(x)f(x)$ is $\sum_{r=1}^n r^{-2}F_{n-r}\le qF_n$. Thus the positive-kernel conclusion survives multiplication by any positive-series HPL, despite the negative nonconstant coefficients of $\delta_j$ itself.

## Next source layer

Every source at prefix length three belongs to the five-atom span

$$
\left(
\frac{h\delta_j}{j},\quad
\frac{H_1(x)\delta_j}{j},\quad
\frac{\delta_j}{j^2},\quad
\frac{\operatorname{Li}_3(x)}j,\quad
\frac{H_{011}(x)}j
\right).
$$

Each atom becomes coefficientwise nonnegative after $V_j$, by the preceding bound or direct positivity. Their exact physical multipliers are:

| Prefix | First | Second | Third | Fourth | Fifth |
| --- | --- | --- | --- | --- | --- |
| 011 | $-3/8$ | $1/8$ | $0$ | $-1/4$ | $0$ |
| 012 | $3/8$ | $0$ | $1/8$ | $1/4$ | $1/4$ |
| 021 | $1/4$ | $-1/8$ | $0$ | $3/8$ | $1/8$ |
| 022 | $-1/4$ | $1/4$ | $1/8$ | $-3/8$ | $1/8$ |
| 111 | $-5/16$ | $1/16$ | $-1/16$ | $-1/16$ | $1/16$ |
| 112 | $5/16$ | $1/16$ | $3/16$ | $1/16$ | $3/16$ |
| 121 | $3/16$ | $1/16$ | $1/16$ | $1/16$ | $3/16$ |
| 122 | $-3/16$ | $-1/16$ | $-1/16$ | $-1/16$ | $-3/16$ |
| 211 | $-1/16$ | $1/16$ | $1/16$ | $-3/16$ | $-1/16$ |
| 212 | $1/16$ | $-1/16$ | $-1/16$ | $3/16$ | $1/16$ |
| 221 | $1/16$ | $-3/16$ | $-1/16$ | $5/16$ | $-1/16$ |
| 222 | $-1/16$ | $5/16$ | $3/16$ | $-5/16$ | $5/16$ |

For example,

$$
C_{011,j}=\frac{(H_1(x)-3h)\delta_j(x)-2\operatorname{Li}_3(x)}{8j}.
$$

The table follows from finite stuffle and ordinary HPL shuffle identities and is reconstructed by exact linear algebra in the script. It reduces 32 of the 42 sources to six positive moment types; ten shallower sources remain in the complete exact basis. Positivity of the atoms does not give positivity of the signed physical combination.

The sharper post-kernel reduction in [principal-remainder.md](principal-remainder.md) also gives exact signs for two terminal active states. Put $\Delta_{n,j}=2q-H_{j-1}^{(2)}-H_n^{(2)}>0$. Their coefficients are

$$
\begin{aligned}
[x^n]B_{111,j}&=\frac{(H_n-5H_{j-1}-1/j)\Delta_{n,j}}{16j(n+j)},\\
[x^n]B_{222,j}&=\frac{(5H_n-H_{j-1}+3/j)\Delta_{n,j}}{16j(n+j)}.
\end{aligned}
$$

For instance $[x]B_{111,2}=-3(q-1)/32<0$. Thus induction asserting positivity of every intermediate state is impossible, even on nonconstant coefficients. This does not decide the sign of the root remainder; the positive transfer graph combines several signed states.

## Grouping obstruction

The entire deepest contribution can be grouped compactly. On the bivariate generating function, let $Z,X,Y$ denote the transfer operators for prefix letters $0,1,2$, respectively; their action on a normal sequence is $M_j$, $W_j$, and $M_j\sum_{k<j}$. Products act from right to left. Let $D(x,y)=\sum_{j\ge1}y^jV_j(\delta_j/j)$. Define

$$
\begin{aligned}
Q={}&Z(X^2-2XY-2YX+Y^2)\\
&-X^2Y-XYX+XY^2+YX^2-YXY-Y^2X.
\end{aligned}
$$

The twenty deepest paths sum exactly to

$$
B^{[4]}=\frac18Q(X-Y)D.
$$

The operator $Q$ is invariant under $X\leftrightarrow Y$. Consequently the symmetric combination is

$$
\frac{B^{[4]}(x,y)+B^{[4]}(y,x)}2
=\frac1{16}Q(X-Y)\bigl(D(x,y)-D(y,x)\bigr).
$$

This removes redundant paths but does **not** yield a positive coefficient kernel. The first supported homogeneous mixed layer is exactly

$$
\boxed{
\frac q{128}(x^3y+xy^3)-\frac{5q}{384}x^2y^2.
}
$$

In particular the combined, symmetrized deepest contribution has a negative $x^2y^2$ coefficient. It cannot be discarded as a nonnegative part. This is a component obstruction, not an amplitude or full-remainder counterexample. The exact three coefficients belong to a single analytically selected homogeneous layer and are retained in the source record.

There is a separate obstruction to splitting by radial word length. [remainder-layer.md](remainder-layer.md) proves that the rational length-eight symmetric remainder has diagonal behavior $-qL^6/36+O(L^5)$, where $L=-\log(1-t)$ and $x=y=t$. Its lower-length zeta partner restores the exact positive-tail coefficient $(q-\operatorname{Li}_2(t))/36$. The full diagonal remainder instead begins $+\zeta_3L^5/12$. Thus both the normal-source grouping and the radial-length grouping require compensation between signed pieces.

## Remaining use

This result replaces an unrestricted normal-family expansion by a finite positive-kernel source problem and records the exact correlations needed for a bound. It does not prove root remainder positivity, nor the estimate $ij[x^iy^j]R>-10691/500$ that would let the uniform constant part of the principal reserve absorb it. Such a bound must combine signed source paths, possibly using the stronger harmonic principal polynomial. It cannot follow from separate positivity of the deepest source group or of the rational length-eight block.

## Reproduction

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-face/remainder-uniform.py
```

The command reconstructs the compact graph, verifies every deepest-source template and every next-layer basis reduction, and computes only the first mixed homogeneous layer of the deepest component. It does not evaluate an amplitude coefficient rectangle.

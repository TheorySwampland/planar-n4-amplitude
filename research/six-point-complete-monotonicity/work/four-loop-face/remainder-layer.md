# Four-loop remainder layer

Status: the rational length-eight part of the symmetric normal remainder is proved negative near the diagonal endpoint. The complete remainder has a positive leading diagonal asymptotic, because a lower-length zeta term cancels the negative leading logarithm exactly. These results rule out a layerwise positivity shortcut; they do not decide mixed coefficient positivity of the complete remainder or amplitude. The new deduction awaits independent review.

## Definition

Use the actual physical four-loop face

$$
F(x,y)=\mathcal E^{(4)}(1-x,1-y,1),\qquad 0<x,y<1,
$$

with the normalization $\mathcal E^{(4)}=E_{\mathrm{source}}^{(4)}/16$. Let $S(x,y)$ be the all-normal principal tensor in [normal-family-principal-tensor.json](normal-family-principal-tensor.json), and define

$$
R(x,y)=F_{\mathrm{mixed}}(x,y)-\frac{S(x,y)+S(y,x)}2.
$$

The exact colored-word expression is [normal-family-remainder.json](normal-family-remainder.json). The genuine $\zeta(5,3)$ amplitude constant is absent from this mixed remainder. Write $R_\ell$ for the sum of words of length $\ell$ in that expression. Every term still has total transcendental weight eight: the subscript $\ell$ counts iterated-integral letters, not total weight. The nonempty length layers are $\ell=3,4,6,8$.

The radial kernels for colors $1,2$ become identical on $x=y=t$. Hence

$$
G_w(t,t)=H_{w|_{2\mapsto1}}(t).
$$

The 3724 colored words reduce to 159 binary HPL words after combining equal diagonal words. The computation below uses this exact collapse rather than a coefficient scan.

## Exact logarithmic separation

Set

$$
L=-\log(1-t)=H_1(t),\qquad q=\zeta_2,\quad s=\zeta_3,\quad z=\zeta_5.
$$

The shuffle identity

$$
H_1(t)H_v(t)=\sum_{w\in 1\shuffle v}H_w(t)
$$

eliminates initial $1$ letters recursively. Each diagonal HPL becomes a finite sum of $L^pH_v(t)$, where $v$ is empty or begins with $0$ and ends with $1$. Such nonempty $v$ has a finite endpoint. The recursion is triangular in the number of initial $1$ letters; multiplicities in the shuffle are retained exactly.

For the full remainder, this gives the exact finite form

$$
R(t,t)=A_6(t)L^6+A_5(t)L^5+A_4(t)L^4+\sum_{p=0}^3A_p(t)L^p,
$$

with each $A_p$ a finite combination of convergent HPLs and zeta constants. The first three coefficient functions are

$$
\boxed{A_6(t)=\frac{q-H_{01}(t)}{36}\ge0,}
$$

$$
A_5(t)=\frac{3H_{011}(t)-H_{001}(t)}{24},
$$

and

$$
\begin{aligned}
A_4(t)={}&\frac{21q^2}{80}-\frac q{12}H_{01}(t)
-\frac1{32}H_{0001}(t)-\frac{13}{96}H_{0011}(t)\\
&-\frac7{96}H_{0101}(t)-\frac5{16}H_{0111}(t).
\end{aligned}
$$

Every HPL in the negative part of $A_4$ is positive and increasing. Using

$$
H_{01}(1)=q,\quad H_{0001}(1)=\zeta_4,\quad
H_{0011}(1)=\frac{\zeta_4}{4},\quad
H_{0101}(1)=\frac{3\zeta_4}{4},\quad
H_{0111}(1)=\zeta_4,\quad \zeta_4=\frac{2q^2}{5},
$$

proves the uniform pointwise lower bound

$$
\boxed{A_4(t)\ge\frac{q^2}{160}>0.}
$$

These are pointwise identities and inequalities in $t$. In particular, the positive tail $q-H_{01}(t)$ is not coefficientwise nonnegative as a Taylor series in $t$, so the first boxed identity alone is not a mixed-coefficient certificate. Also $A_5(t)=-t/24+O(t^2)$ near zero; it cannot be discarded as a globally positive coefficient function.

## Obstruction to layerwise positivity

The exact coefficient of $L^6$ in the rational length-eight block is

$$
[L^6]R_8(t,t)=-\frac{H_{01}(t)}{36}.
$$

The length-six block supplies

$$
[L^6]R_6(t,t)=\frac q{36}.
$$

No length-eight word without a zero occurs in $R$, so its shuffle-regularized diagonal has no logarithmic powers above six. All its remaining convergent HPL coefficients are bounded at $t=1$. Consequently

$$
\boxed{R_8(t,t)=-\frac{q}{36}L^6+O(L^5)\longrightarrow-\infty
\quad(t\uparrow1).}
$$

This proves that $R_8$ is not pointwise nonnegative on the square and cannot have all its bivariate Taylor coefficients nonnegative. Indeed, such coefficients would make $R_8(t,t)\ge0$ for every $0<t<1$. No finite coefficient search is needed for this obstruction.

Thus a positive decomposition of the complete remainder cannot first demand positivity of its rational length-eight block. It must retain compensation from the lower-length zeta block. The exact combined $L^6$ term is the nonnegative harmonic tail displayed above.

## Full diagonal asymptotic

For a convergent binary HPL beginning with $0$, its endpoint difference is $O((1-t)(1+L^m))$ for some fixed $m$. This follows by integrating its derivative $H_v(t)/t$ near $t=1$, since a fixed HPL grows at most polynomially in $L$. Therefore replacing the convergent HPL factors by their endpoints changes the finite logarithmic polynomial by $o(1)$.

Using only endpoint multiple zeta values through weight six gives

$$
\boxed{
\begin{aligned}
R(t,t)={}&\frac{s}{12}L^5+\frac{q^2}{160}L^4
+\left(\frac{25qs}{48}+\frac{49z}{96}\right)L^3\\
&+\left(\frac{53q^3}{48}-\frac{s^2}{2}\right)L^2+O(L).
\end{aligned}}
$$

In particular, the full remainder is positive on the diagonal sufficiently close to $t=1$. The $L^6$ endpoint coefficient vanishes exactly. This is compatible with the negative rational block because its leading divergence is compensated before the endpoint is taken.

As one targeted check at the opposite endpoint, the first mixed coefficient is

$$
[x y]R=\frac{21q^2}{20}-\frac{qs}{2}+\frac q2+\frac{5z}{4}>3.9710730.
$$

It is certified by rational zeta intervals. This single coefficient is not used to infer any infinite family.

## Artifact

[remainder-layer.py](remainder-layer.py) performs the exact diagonal shuffle regularization, separates its word-length layers, certifies the displayed algebraic identities, and encloses the one targeted mixed coefficient. [remainder-layer.json](remainder-layer.json) records the 159-term diagonal HPL expression, its exact 154-term logarithmic regularization, the endpoint coefficients of powers at least two, and the source hash. The low-weight endpoint table is the existing exact [principal_mzv.py](principal_mzv.py); no four-loop multiple zeta constant is substituted.

The input remainder currently contains a few finite dyadic decimal literals generated by default-zero arithmetic in its construction. This script parses them with `rational=True`, preserving their exact rational values and asserting that no floating-point constants remain.

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-face/remainder-layer.py
```

No broad finite-index scan, additional normal family, or large finite core is used. The remaining uniform task is to bound the full coupled remainder against the principal reserve while preserving the compensating tails.

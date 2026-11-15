# Four-loop normal family

Status: the second normal family is proved at every positive tangential derivative order. The exact all-normal-order principal generating function has also been reduced to 422 tensor products of ordinary HPLs. Its full sign, and the remaining bivariate face theorem, are unresolved. The new derivations await independent review.

## Second normal theorem

Use the actual amplitude with $\mathcal E^{(4)}=\mathtt{euvw[4]}/16$ and set

$$
F(x,y)=\mathcal E^{(4)}(1-x,1-y,1),\qquad
g_j(x)=[y^j]F(x,y).
$$

The new result is

$$
[x^n]g_2(x)>0\qquad(n\ge1),
$$

and therefore

$$
\boxed{(-1)^{i+2}\partial_u^i\partial_v^2
\mathcal E^{(4)}(u,1,1)>0
\qquad(i\ge1,\ 0<u<1).}
$$

The factor relating the displayed derivatives to $g_2^{(i)}$ is $2!$. The constant term of $g_2$ is excluded; this theorem concerns mixed derivatives. The [first normal theorem](first-normal.md) remains a separate previously established result and is not recomputed here.

The genuine $\zeta(5,3)$ amplitude constant is retained in the source radial representation. Normal differentiation removes it exactly; no cosmic renormalization or replacement by ordinary zeta values is used.

## Parameter-dependent recurrence

For the radial words $G_w(x,y)$ with kernels $dt/t$, $x\,dt/(1-tx)$, and $y\,dt/(1-ty)$, define

$$
h_{j,w}(x)=x^j[y^j]G_w(x,y).
$$

For every integer $j\ge1$,

$$
\begin{aligned}
h_{j,0w}&=I_0h_{j,w},\\
h_{j,1w}&=I_1h_{j,w},\\
h_{j,2w}&=\sum_{k=0}^{j-1}\int_0^x t^{j-k-1}h_{k,w}(t)\,dt.
\end{aligned}
$$

At $j=0$, the function is the usual HPL if the word contains no $2$, and zero otherwise. These formulas follow directly by expanding the positive radial kernels; every step lowers the word length. Moment integrals reduce by parts to polynomials in $x$ times HPLs. [normal-family.py](normal-family.py) implements this all-$j$ recurrence but constructs only the additional second family for the present proof.

The result has 204 terms and the exact form

$$
x^2g_2(x)=\sum_{p=0}^2x^pA_p(x).
$$

All three HPL expressions are retained in [normal-family.json](normal-family.json). No individual third or fourth normal family is enumerated.

## Uniform coefficient tail for the second family

The same two coefficientwise bounds used in the first-normal proof apply:

$$
H_{0w}\preceq H_w,\qquad
H_{1^bw}\preceq H_w(1)H_{1^b},
$$

when the tail is convergent. The multiple-zeta sum formula bounds every admissible tail of weight $r$ by $\zeta_r$; the sharper weight-four endpoint values are retained. Applying these bounds to every negative term of each $A_p$ and dropping other positive terms gives

$$
A_p\succeq \sum_{b=1}^6K_{p,b}H_{1^b}
$$

for positive-degree coefficients. The finite exact list of $K_{p,b}$ and the individual bounds are recorded in [normal-family-tail.json](normal-family-tail.json). Some $K_{p,b}$ are negative; they are treated with upper coefficient bounds below.

For a coefficient of degree $n\ge1$ in $g_2$, the HPL degree in the $p$th block is $n+s_p$, with $s_p=2-p$. Let $H=H_{n-1}$ and let $e_d(n)$ be the degree-$d$ elementary symmetric polynomial in $1,1/2,\ldots,1/(n-1)$. Then

$$
[x^m]H_{1^b}(x)=\frac{e_{b-1}(m)}m.
$$

For $d\ge2$, a union bound on tuples with a repeated index gives

$$
e_d(n)\ge U_d(H):=
\frac{H^d-\binom d2\zeta_2H^{d-2}}{d!}.
$$

Set $U_0=1$ and $U_1=H$. The upper bound is $e_d(n)\le H^d/d!$. These are exact inequalities, not asymptotic expansions.

Fix $N=1536$ and $H_0=39/5$. For $n\ge N$,

$$
H_{n+s_p-1}\le H+\frac{s_p}{N},\qquad
\frac{n}{n+s_p}\ge\frac{N}{N+s_p}.
$$

Also $H\ge H_{1535}>39/5$. For all degrees needed here, $U_d(H)$ is nonnegative on this interval. Separating the positive and negative $K_{p,b}$ therefore gives the valid lower bound

$$
\begin{aligned}
n[x^n]g_2\ge P_N(H):={}&
\sum_{K_{p,b}>0}K_{p,b}\frac{N}{N+s_p}U_{b-1}(H)\\
&+\sum_{K_{p,b}<0}K_{p,b}
\frac{(H+s_p/N)^{b-1}}{(b-1)!}.
\end{aligned}
$$

Every scalar sign in this separation is certified with rational zeta bounds. The second sum uses an upper bound because its coefficient is negative; the shift and denominator factors are retained explicitly.

Writing $H=39/5+R$, $R\ge0$, exact coefficient enclosures give the simple positive polynomial bound

$$
\boxed{
P_{1536}(39/5+R)\ge
\frac3{512}R^5+\frac6{25}R^4+\frac{363}{100}R^3
+\frac{2493}{100}R^2+\frac{334}{5}R+\frac{15}{4}>0.
}
$$

Thus every coefficient with $n\ge1536$ is strictly positive. The threshold is derived analytically and fixes the finite initial region.

## Exact finite complement

Only $1\le n\le1535$ remains. [normal-family-certificate.py](normal-family-certificate.py) encloses these coefficients using integer endpoints divided by $10^{70}$. HPL coefficient addition is exact; every division is rounded outward; negative scalar weights reverse the interval endpoints. The scalar zeta intervals are rigorous rational bounds.

All 1,535 lower endpoints are positive. The smallest, at $n=1535$, exceeds $0.2653113858286822$. [normal-family-certificate.json](normal-family-certificate.json) stores every interval, the source hash, and the positive polynomial bound above. This is a one-variable finite complement of a proved tail, not a bivariate coefficient-box scan.

Convergence of the HPL series for $|x|<1$ permits arbitrary termwise differentiation. Since every nonconstant coefficient is positive, the second normal theorem follows.

## All-normal principal generating function

There is also a finite exact reduction retaining $j$ as a parameter. In the polynomial-times-HPL normal form of $h_j=x^jg_j$, let $A_j(x)$ be the coefficient multiplying the formal polynomial factor $x^j$, holding the HPL factors fixed for this algebraic extraction. Define

$$
T_jH_w=
\sum_{r=0}^{|w|}
\frac{(-1)^{\#\{0\text{ among the first }r\text{ letters of }w\}}}{j^{r+1}}
H_{w_{r+1}\cdots w_{|w|}}.
$$

It is the top polynomial coefficient of $\int_0^x t^{j-1}H_w(t)dt$. The parameter recurrence gives

$$
A_{j,0w}=T_jA_{j,w},\qquad
A_{j,1w}=-T_jA_{j,w},\qquad
A_{j,2w}=T_j\sum_{k=0}^{j-1}A_{k,w}.
$$

Therefore each principal term is a finite sum of

$$
c\,j^{-p}H_{j-1}(m_1,\ldots,m_d)H_w(x),
$$

with strict finite harmonic sums. [normal-family-principal.py](normal-family-principal.py) derives 591 such terms directly from the physical radial expression, without enumerating normal orders. The identity

$$
\sum_{j\ge1}\frac{y^j}{j^p}H_{j-1}(m_1,\ldots,m_d)
=H_{0^{p-1}1\,0^{m_1-1}1\cdots0^{m_d-1}1}(y)
$$

turns the nonconstant principal generating function into exactly **422 tensor products of ordinary HPLs**, saved in [normal-family-principal-tensor.json](normal-family-principal-tensor.json).

The complementary [principal structure note](principal-structure.md) retains the positive harmonic tails in the leading layers. In particular, its leading homogeneous polynomial and its quartic tail factors are positive, but the remaining lower-degree finite-harmonic correlations have not been controlled uniformly. Endpoint replacement of all finite sums loses those correlations and does not establish positivity.

[normal-family-remainder.py](normal-family-remainder.py) records the exact difference between the full mixed face and the symmetrized principal tensor. Its 3,724 radial terms have no zero-free weight-eight layer. It still contains weight-eight words with zeros and signed lower layers, so this cancellation is not a positivity proof or a reduction to weight six.

## Reproduction and remaining gap

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-face/normal-family.py
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-face/normal-family-tail.py
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-face/normal-family-certificate.py
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-face/normal-family-principal.py
```

The first two normal families now cover all mixed Taylor coefficients with minimum index at most two. No corresponding uniform theorem is asserted for the full principal part or the lower normal remainder. The remaining face task is to retain their compensation at arbitrary normal order, or improve the full colored-word bound enough to make its analytically forced finite complement practical. No huge bivariate core was computed in this batch.

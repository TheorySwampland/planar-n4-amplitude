# Normal derivative family

Status: this note proves the second normal derivative family at every tangential order and derives the exact all-normal-order recurrence. The subsequent [uniform face proof](face-uniform.md) establishes the complete mixed face theorem by bounding the full radial combination. The [principal tensor proof](principal-uniform.md) also resolves the finite principal-part positivity problem below. The new derivations await independent review.

## Definition and result

Use the actual noncosmic amplitude and set

$$
F(x,y)=-\mathcal E^{(3)}(1-x,1-y,1),\qquad
g_j(x)=[y^j]F(x,y).
$$

The previously established first family is $g_1$. The new result is

$$
\boxed{g_2^{(i)}(x)>0\qquad(i\ge0,\ 0<x<1).}
$$

Equivalently,

$$
\boxed{(-1)^{i+2}\partial_u^i\partial_v^2
[-\mathcal E^{(3)}](u,1,1)>0
\qquad(i\ge0,\ 0<u<1).}
$$

The factor relating the two formulas is the positive factor $2!$. Permutation symmetry gives the corresponding boundary families. This is an infinite-order boundary theorem, not a theorem throughout the bivariate face.

## Recurrence for every normal order

Let $G_w(x,y)$ denote a radial word from [radial.json](radial.json), and define

$$
h_{j,w}(x)=x^j[y^j]G_w(x,y).
$$

For $j=0$, this is the ordinary HPL $H_w(x)$ if $w$ contains no $2$, and zero otherwise. For $j\ge1$, the integral kernels give the exact recurrences

$$
\boxed{
\begin{aligned}
h_{j,0w}&=I_0h_{j,w},\\
h_{j,1w}&=I_1h_{j,w},\\
h_{j,2w}&=\sum_{k=0}^{j-1}\int_0^x t^{j-k-1}h_{k,w}(t)\,dt.
\end{aligned}}
$$

They follow by expanding $y/(1-ty)$ and tracking the factor $t^j$ from the radial substitution. The word length decreases at each step, so this is a finite recursion at any $j$, with depth at most six for the amplitude. Every operator displayed has a positive kernel; the remaining difficulty is the signed linear combination of radial words in the physical amplitude.

For $p\ge0$, define $J_p(w)=\int_0^x t^pH_w(t)dt$. Integration by parts gives

$$
J_p(\emptyset)=\frac{x^{p+1}}{p+1},\qquad
J_p(0w)=\frac{x^{p+1}H_{0w}-J_p(w)}{p+1},
$$

$$
J_p(1w)=\frac{x^{p+1}H_{1w}-H_{1w}+\sum_{r=0}^{p}J_r(w)}{p+1}.
$$

Consequently every $h_j=x^jg_j$ has a finite polynomial-times-HPL expression, with polynomial degree at most $j$. [normal-family.py](normal-family.py) implements the all-$j$ recurrence and retains only $j=1,2$ explicitly in [normal-family.json](normal-family.json). No separate third- or fourth-family enumeration is used in the proof or uniform analysis.

## Second family decomposition

For $j=2$, the exact result is

$$
x^2g_2(x)=A_0(x)+xA_1(x)+x^2A_2(x).
$$

All 44 terms are recorded exactly in `normal-family.json`. Write $D=A_0+xA_1$, and let $q=\zeta_2$, $s=\zeta_3$, $r=\zeta_4=2q^2/5$. The proof shows separately that $A_2$ has nonnegative coefficients and that $D$ has strictly positive coefficients from degree two onward, with its constant and linear coefficients vanishing.

### Principal term

The convergent-tail HPL bounds proved in [strip-proof.md](strip-proof.md) apply again. One additional coefficient inequality is

$$
H_{111}+\frac{q+1}{2}H_1\succeq H_{11}.
$$

At degree $n$, multiplying the coefficient difference by $n$ gives

$$
\frac12\left[(H_{n-1}-1)^2+q-H_{n-1}^{(2)}\right]\ge0.
$$

After applying the tail bounds to $A_2$, its only remaining problematic pair is

$$
aH_{111}-bH_{11},\qquad
a=\frac{3(q-1)}{16},\quad
b=\frac s4-\frac{23}{128}>0.
$$

The displayed inequality rewrites this pair as a nonnegative gap plus $(a-b)H_{111}-b(q+1)H_1/2$. In the full expression, the resulting $H_1$ coefficient is

$$
c_1=\frac{43q^2}{80}-\frac{3q}{8}-\frac1{16}
-\frac{q+1}{2}\left(\frac s4-\frac{23}{128}\right)>0,
$$

and

$$
\delta=a-b=\frac{3q}{16}-\frac s4-\frac1{128}
>0.0000984108066751.
$$

Every other remaining HPL coefficient is positive, including the constant $-3q^2/10+11q/64+91/64$. The rational zeta enclosures and exact decomposition are stored in [normal-certificate.json](normal-certificate.json). Thus $A_2$ has nonnegative Taylor coefficients. In particular, the small positive value of $\delta$ is certified by rational arithmetic, not rounded numerics.

### Lower polynomial term

For $m\ge3$, group the two potentially troublesome differences in $D$ before bounding coefficients:

$$
[x^m](x-1)H_{11}
=\frac{H_{m-2}-1}{m(m-1)}\ge0,
$$

and

$$
[x^m](1-x)H_{1101}
=\frac{H_{m-2}^{(2)}-\sum_{k=1}^{m-2}H_{k-1}^{(2)}/k}{m(m-1)}
\ge-\frac{qH_{m-2}}{m(m-1)}\ge-\frac qm.
$$

The last, deliberately coarse bound is sufficient. Retain the positive $H_1$, $xH_1$, and $H_{101}$ terms, using $H_{m-1}^{(2)}\ge1$, and drop the other positive terms. Bound the negative tails by

$$
H_{101}\preceq qH_1,\quad
H_{10101}\preceq\tfrac34rH_1,\quad
H_{1001},H_{1011}\preceq sH_1,
$$

and $H_{0001},H_{0011}\preceq H_{01}$. Direct substitution yields

$$
\begin{aligned}
m[x^m]D\ge{}&\frac{15q}{32}-\frac7{32}-\frac{3r}{64}
-\frac{m}{m-1}\left(\frac{3q}{32}+\frac s4\right)\\
&-\frac{m}{(m-1)^2}\left(\frac q8+\frac1{64}\right).
\end{aligned}
$$

The two rational functions of $m$ decrease for $m>1$. Therefore for every $m\ge20$ the right-hand side is at least

$$
K_{20}=-\frac{3q^2}{160}
+\frac{4195q}{11552}-\frac{5s}{19}-\frac{2537}{11552}
>0.0106619952590658.
$$

This controls the entire infinite tail. The remaining degrees $2\le m\le19$ are exact polynomials in $q$ and have strictly positive rational enclosures. The first four are

$$
\frac{11q}{64}-\frac7{128},\quad
\frac{3q}{16}-\frac7{64},\quad
\frac{29q}{192}-\frac{37}{384},\quad
\frac{89q}{720}-\frac{827}{10368}.
$$

The constant and linear coefficients vanish exactly. Thus $D/x^2$ has strictly positive Taylor coefficients. Together with the principal-term result this proves the claim for $g_2$ by convergence on $|x|<1$.

## Uniform principal-part reduction

The recurrence also yields an exact finite description that keeps the normal order $j$ symbolic. Let $A_j(x)$ denote the coefficient of $x^j$ in the polynomial-times-HPL form of $h_j(x)$, and define the finite operator

$$
T_jH_w=\sum_{r=0}^{|w|}
\frac{(-1)^{\#\{0\text{ in the first }r\text{ letters of }w\}}}{j^{r+1}}
H_{w_{r+1}\cdots w_{|w|}}.
$$

It is exactly the coefficient of $x^j$ in $J_{j-1}(w)$. At the word level, the principal coefficients obey

$$
A_{j,0w}=T_jA_{j,w},\qquad
A_{j,1w}=-T_jA_{j,w},\qquad
A_{j,2w}=T_j\sum_{k=0}^{j-1}A_{k,w}.
$$

Summation over $k$ turns $k^{-p}H_{k-1}(\boldsymbol m)$ into the strict harmonic sum $H_{j-1}(p,\boldsymbol m)$. Thus the complete principal part is a finite sum of terms

$$
\frac{c}{j^p}H_{j-1}(m_1,\ldots,m_d)\,H_w(x),
$$

where $c$ is a rational zeta polynomial. [top-normal.py](top-normal.py) derives all 93 terms without enumerating normal orders. They are retained in [top-normal.json](top-normal.json).

The generating function of these principal coefficients is particularly simple. Since

$$
\sum_{j\ge1}\frac{y^j}{j^p}H_{j-1}(m_1,\ldots,m_d)
=H_{0^{p-1}1\,0^{m_1-1}1\cdots0^{m_d-1}1}(y),
$$

its part that depends nontrivially on $x$ is a sum of just **53 tensor products of ordinary one-variable HPLs**, listed in [top-normal-tensor.json](top-normal-tensor.json). Proving coefficient positivity of this fixed tensor expression would control the principal part for every normal order simultaneously.

The product-HPL cone tested in [top-search.py](top-search.py), including convergent-tail bounds and harmonic-square inequalities, was insufficient. The later [principal tensor proof](principal-uniform.md) resolves this finite problem with a uniform positive reserve. Separate coefficient positivity of the lower-polynomial remainder $D_j=h_j-x^jA_j$ is still not established at every order; the full [uniform face proof](face-uniform.md) avoids that extra requirement by controlling the complete combination.

One explicit reason to retain the parameter dependence is the principal coefficient of $H_{111}$ after its standard tail subtraction:

$$
\frac{3}{8j}\bigl(q-H_{j-1}^{(2)}\bigr)>0.
$$

It shrinks as $O(j^{-2})$. Replacing harmonic sums by their limiting zeta values would erase this margin, and a fixed-normal-order positivity margin cannot serve as a uniform induction. The finite harmonic-sum description provides the appropriate objects for a sharper comparison.

## Reproduction and remaining scope

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/three-loop-face/normal-family.py
uv run --with sympy research/six-point-complete-monotonicity/work/three-loop-face/normal-certificate.py
uv run --with sympy research/six-point-complete-monotonicity/work/three-loop-face/top-normal.py
```

The second command checks the exact principal-term identity, all scalar signs with rigorous rational zeta bounds, the finite initial coefficients of $D$, and the positive infinite-tail constant. It does not use the earlier bivariate scan. The third command establishes the all-$j$ harmonic-sum identity and its finite tensor generating function.

This batch proves $j=2$ and reduces the principal generating function to a fixed finite tensor expression. The subsequent [uniform face proof](face-uniform.md) supplies all mixed derivative orders without requiring the lower-polynomial remainders to be positive separately.

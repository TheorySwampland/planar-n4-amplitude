# Four-loop face coefficient tail

Status: an analytic bound proves positivity in an infinite set of mixed Taylor indices and confines every possible mixed-coefficient defect to a finite region. That remaining region has not been certified. No arbitrary coefficient box is evaluated in this argument. The new derivation awaits independent review.

## Product bound

Set

$$
F(x,y)=\mathcal E^{(4)}(1-x,1-y,1),\qquad
c_{ij}=[x^iy^j]F,
$$

and write $P_{ab}=H_{1^a}(x)H_{1^b}(y)$, $q=\zeta_2$, $s=\zeta_3$, $t=\zeta_5$. The exact radial-word representation gives the coefficientwise lower bound

$$
\begin{aligned}
F_{\rm mixed}\succeq{}&\frac{15}{16}(P_{26}+P_{62})+\frac9{16}P_{44}
-A P_{11}-B(P_{12}+P_{21})\\
&-C(P_{13}+P_{31})-D P_{22}-E(P_{14}+P_{41})\\
&-J(P_{23}+P_{32})-K(P_{24}+P_{42})-\frac1{64}(P_{34}+P_{43}),
\end{aligned}
$$

where

$$
\begin{aligned}
A&=\frac{729q^3}{112}+\frac{3q^2}{32}+\frac{7qs}{4}+\frac t2,\\
B&=\frac{127q^2}{240}+\frac{17qs}{4}+\frac{39t}{8},\\
C&=\frac{51q^2}{80}+\frac s{16},\qquad
D=\frac{11q^2}{5}+\frac s{16},\\
E&=\frac q{20}+\frac{13s}{8},\qquad
J=\frac q{40}+\frac{13s}{8},\qquad
K=\frac{3q}{4}+\frac1{32}.
\end{aligned}
$$

Every named constant is positive. The derivation uses the physical signed combination, not positivity of the raw HPL coefficients.

For each negative word, first cut off a convergent tail after a regular prefix that contains both colors. The coefficientwise covered-tail bound is $G_{pw}\preceq G_w(1,1)G_p$. The prefix may contain zeros but must end in a nonzero letter; the degree-transfer injection in the three-loop proof still decreases every nested denominator, including those belonging to zero letters. Endpoint values through weight four are retained exactly. For weights five and six the multiple-zeta sum formula supplies $G_w(1,1)\le\zeta_{|w|}$, as explained in [first-normal.md](first-normal.md).

Any zeros remaining in the prefix can be removed in an upper bound using

$$
G_{p0w}\preceq\frac1{d(w)}G_{pw},
$$

where $d(w)$ is the number of nonzero letters in $w$. The coefficient degree entering $I_0$ is at least $d(w)$, so its division by that degree is bounded by $1/d(w)$. For the twenty negative words without an admissible covered-tail cut, apply this zero-removal bound directly. Finally group binary shuffles into $P_{ab}$, taking an exact scalar lower bound for the coefficient of each shuffle word. All positive words containing zeros are currently dropped; retaining them is a concrete way to sharpen the result.

[tail-lower.py](tail-lower.py) verifies the scalar signs and finite algebra with rational zeta enclosures and writes every replacement to [tail-lower.json](tail-lower.json).

## Uniform large-index square

Let

$$
X=H_{i-1},\qquad Y=H_{j-1},
$$

and let $e_m(i)$ be the elementary symmetric polynomial in $1,1/2,\ldots,1/(i-1)$. Then

$$
i[x^i]H_{1^a}=e_{a-1}(i),\qquad
0\le e_m(i)\le\frac{X^m}{m!}.
$$

A union bound for repeated indices in the expansion of $X^m$ gives

$$
e_m(i)\ge\frac{X^m-\binom m2qX^{m-2}}{m!}.
$$

In particular,

$$
e_3(i)\ge\frac{X^3-3qX}{6},\qquad
 e_5(i)\ge\frac{X^5-10qX^3}{120}.
$$

For $X,Y\ge5$, both lower bounds are nonnegative. Substitute them in the three positive terms of the product bound, and use the upper elementary bounds in every negative term. This gives an explicit symmetric polynomial $Q(X,Y)$ with

$$
ij\,c_{ij}\ge Q(X,Y).
$$

The full polynomial is retained in [tail-threshold.json](tail-threshold.json). Every coefficient of $Q(7+R,7+S)$ is strictly positive, certified with rational zeta intervals. Its constant obeys

$$
Q(7,7)>109.5767898135111.
$$

Consequently,

$$
\boxed{c_{ij}>0\quad\text{if }H_{i-1}\ge7\text{ and }H_{j-1}\ge7.}
$$

This is an infinite-index theorem with no asymptotic extrapolation.

## Uniform edge tail

It remains to consider $1\le Y\le7$, since $j=1$ is separately covered by the first-normal-family proof. Keep only the positive $P_{62}$ term. After division by $Y$, use

$$
Y^{b-2}\le7^{\max(b-2,0)}\qquad(1\le Y\le7)
$$

in each negative term. If $C_{ab}>0$ is the magnitude of its product coefficient in the first display, define

$$
P(X)=\frac{X^5-10qX^3}{128}
-\sum_{(a,b)\ {m negative}}
\frac{C_{ab}\,7^{\max(b-2,0)}}{(a-1)!(b-1)!}X^{a-1}.
$$

Then

$$
ij\,c_{ij}\ge YP(X),\qquad X\ge5,\quad1\le Y\le7.
$$

Every coefficient of $P(13+R)$ is strictly positive, and

$$
P(13)>490.3957740186715.
$$

[edge-threshold.py](edge-threshold.py) checks this exact polynomial statement and retains it in [edge-threshold.json](edge-threshold.json). Thus, by symmetry,

$$
\boxed{c_{ij}>0\quad\text{if }\min(i,j)\ge2
\text{ and }\max(H_{i-1},H_{j-1})\ge13.}
$$

Together with the square bound and the proven first normal family, every possible negative mixed coefficient lies in the finite set

$$
i,j\ge2,\qquad
\max(H_{i-1},H_{j-1})<13,\qquad
\min(H_{i-1},H_{j-1})<7.
$$

This statement does not assert that the finite set is positive or that it contains a defect. The coarse set is too large for an unoptimized word-by-word certificate, so no such box has been launched.

## Banded improvement

A stronger edge polynomial follows by retaining the exact elementary harmonic sums at the normal index. For an index band $j_0\le j\le j_1$, use $e_r(j_0)$ in positive factors and $e_r(j_1)$ in negative factors, while keeping the analytic variable $X=H_{i-1}$. [banded-threshold.py](banded-threshold.py) proves the following sufficient thresholds without evaluating amplitude coefficients:

| Normal-index band | Sufficient $H_{i-1}$ |
| --- | --- |
| $j=2$ | 12 |
| $j=3$ | 11 |
| $4\le j\le7$ | 12 |
| $8\le j\le15$ | 11 |
| $16\le j\le31$ | 10 |
| $32\le j\le63$ | 10 |
| $64\le j\le127$ | 10 |
| $128\le j\le255$ | 9 |
| $256\le j\le639$ | 9 |

The exact polynomials and positive shifted constants are in [banded-threshold.json](banded-threshold.json). These bounds improve the finite-region description but still leave too many indices for a convenient complete certificate. Positive zero-containing shuffle products, and the all-normal-family harmonic representation, retain information deliberately discarded by the present coarse bound.

## Refinement after the second normal theorem

The [second normal theorem](normal-family.md) now proves all $c_{i,2}>0$ for $i\ge1$, in addition to the first normal family. Hence only $i,j\ge3$ remain, and the smaller harmonic number satisfies $Y\ge H_2=3/2$. In the edge estimate, replace the upper bound $Y^{-1}\le1$ by $Y^{-1}\le2/3$ while retaining $Y\le7$ in the positive powers.

The resulting degree-five polynomial is recorded and certified by [edge-after-second.py](edge-after-second.py). Every coefficient after the shift $X=12+R$ is positive; the constant lower bound exceeds $252.7114835697686$. Consequently,

$$
\boxed{c_{ij}>0\quad\text{if }i,j\ge3
\text{ and }\max(H_{i-1},H_{j-1})\ge12.}
$$

The current unresolved finite region is therefore narrowed to

$$
i,j\ge3,\qquad\max(H_{i-1},H_{j-1})<12,
\qquad\min(H_{i-1},H_{j-1})<7.
$$

The original $j=2$ band is superseded by the all-order theorem. The remaining banded thresholds can still strengthen particular portions of this region. No large mixed-coefficient box was evaluated.

## Bounded product extraction

The [positive-word catalog](zero-product.json) examines symmetrized products of two ordinary one-variable HPLs of total weight eight, requiring every shuffle word to have a strictly positive available source coefficient. Only seven products qualify: $H_{011}H_{00011}$, $H_{011}H_{00101}$, $H_{011}H_{01001}$, $H_{011}H_{01111}$, $H_{0011}^2$, $H_{0011}H_{0101}$, and $H_{0101}^2$, with the two variables and symmetrization specified in the catalog.

Both factors begin with zero in every qualifying product. Their degree-$n$ coefficients multiplied by $n$ therefore tend to zero. Thus these products do not supply the nondecaying elementary-harmonic lower terms needed to improve the present large-index bound. This rules out only the stated simple extraction class; more general regrouping can still use the positive words.

The catalog records the maximum coefficient of each product separately. These maxima cannot be allocated simultaneously without accounting for overlapping shuffle words. No simultaneous packing or amplitude coefficient box was performed.

## Scope

The current result proves the first two mixed normal families and an infinite large-index mixed sector, and it proves that any remaining mixed-coefficient defect is confined to a finite region. The full four-loop face mixed-CM theorem remains unproved. The separate negative pure-line coefficients exclude the stronger all-nonzero-derivative cube extension, but do not invalidate this mixed-sector analysis or constitute a counterexample on $P$.

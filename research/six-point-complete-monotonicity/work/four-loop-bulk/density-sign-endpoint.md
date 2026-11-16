# Positive endpoint of the first mixed density

Let $W(r)=\mathcal W_{11}(r)$ be the exact physical density in [coefficient-density.md](coefficient-density.md), with upper-minus-lower discontinuity. The exact endpoint calculation proves

\[
\boxed{W(r)>0\quad\text{for}\quad
0<r\le\delta\ \text{or}\ 1-\delta\le r<1,
\qquad \delta=\frac1{4096}.}
\]

The bounds are analytic and uniform on both intervals. They use no density point samples. The complementary compact-interval certificate is assembled separately in [density-sign.md](density-sign.md).

The inputs are the saved [physical $F_{11}$ expression](../four-loop-bulk-line/hpl.json), the independently constructed [real density](density/w11.json), and its [exact MZV endpoint reduction](density/mzv-reduction.json). [density-sign-endpoint.py](density-sign-endpoint.py) records their hashes and produces [density-sign-endpoint.json](density-sign-endpoint.json). It does not reconstruct the discontinuity or inversion transform.

## Exact endpoint polynomial

Write $A=-\log r$ at the origin and $B=-\log(1-r)$ at the threshold. The complete leading-power polynomials are

\[
\begin{aligned}
P_0(A)={}&\frac{13A^5}{640}-\frac{5A^4}{64}
+\frac{9\zeta_2A^3}{16}
-\left(\frac{21\zeta_2}{16}+\zeta_3\right)A^2\\
&+\left(\frac{161\zeta_2^2}{32}+\frac{3\zeta_2}{8}
+\frac{11\zeta_3}{8}-\frac12\right)A
-\frac{167\zeta_2^2}{40}-\frac{25\zeta_2\zeta_3}{8}
-\frac{5\zeta_3}{8}-\frac{47\zeta_5}{8},
\end{aligned}
\]

\[
\begin{aligned}
P_1(B)={}&\frac{5(\zeta_2-1)}{64}B^4
+\left(\frac{3\zeta_3}{8}-\frac{5\zeta_2}{32}\right)B^3\\
&+\left(\frac{39\zeta_2^2}{32}-\frac{9\zeta_2}{16}
-\frac{11\zeta_3}{16}\right)B^2\\
&+\left(-\frac{93\zeta_2^2}{80}+\frac{\zeta_2\zeta_3}{2}
-\frac{3\zeta_2}{8}+\zeta_3+\frac{49\zeta_5}{8}-\frac12\right)B\\
&+\frac{1427\zeta_2^3}{280}-\frac{107\zeta_2^2}{80}
-\frac{3\zeta_2\zeta_3}{8}-\frac{\zeta_3^2}{4}-\zeta_3-4\zeta_5.
\end{aligned}
\]

Thus both endpoint leading coefficients are strictly positive. The statements below control the remainders and give the explicit common cutoff, rather than relying only on this asymptotic sign.

There is also a direct threshold extraction from $F_{11}$, before using the real density. At $t\to1$, put $L=-\log(1-t)$ and combine the polynomial prefactors at $t=1$. The two highest coefficients of $F_{11}$ are

\[
[L^5]F_{11}=\frac{\zeta_2-1}{64},\qquad
[L^4]F_{11}=\frac{12\zeta_3-5\zeta_2}{128}.
\]

The leading-one shuffle reduction uses the regularized identity $H_{101}(1)=-2\zeta_3$. Continuing $L$ to $L\pm i\pi$ and taking the normalized discontinuity gives $P_1$, including its lower coefficients. The exact result agrees with the endpoint reduction of the real density. The logarithm on the cut is $\log(r/(1-r))$; replacing it by $B$ changes only terms suppressed by $1-r$.

## Elementary HPL bound

The shuffle algebra removes trailing zeros in the form

\[
H_w(r)=\sum_{j,v}d_{w;j,v}\log^j r\,H_v(r),
\]

where every nonempty $v$ ends in one. Such HPLs are nonnegative on $(0,1)$. If $v$ contains $m\ge1$ ones, induction using the two positive integration kernels gives

\[
0\le H_v(r)\le\frac1{m!}\left(\frac r{1-r}\right)^m.
\]

Consequently, on $0<r\le1/2$,

\[
0\le H_v(r)\le\frac r{1-r}\le2r.
\tag{1}
\]

At the other endpoint, a word starting in zero and ending in one has a convergent MZV value. For its index tuple $(s_1,\ldots,s_d)$, with $s_1\ge2$, positivity of the nested sums gives

\[
0<H_v(1)=\zeta(s_1,\ldots,s_d)
\le\zeta(2,1,\ldots,1)=\zeta(d+1)<2.
\]

The last equality follows directly from
$H_{0,1^d}(1)=\frac1{d!}\int_0^\infty x^d/(e^x-1)\,dx$.
For a convergent word ending in zero, remove its trailing zeros first. On $1/2\le r<1$, the extra powers satisfy $|\log r|\le\log2<1$. This supplies an explicit rational bound $C_v$ for every convergent word occurring here.

Leading-one shuffle reduction expresses any remaining HPL as powers of $B$ times convergent HPLs. If a nonempty convergent word is $v=0\omega$, then

\[
|H_v(r)-H_v(1)|
\le2\int_r^1|H_\omega(t)|\,dt.
\tag{2}
\]

After bounding the convergent factors, the integrand is a polynomial with nonnegative rational coefficients in $-\log(1-t)$. Its integral is exact term by term:

\[
\int_0^q(-\log s)^j\,ds
=q\,j!\sum_{k=0}^j\frac{(-\log q)^k}{k!}.
\tag{3}
\]

These estimates also handle the polynomial prefactor through $|r^p-1|\le p(1-r)$.

## Explicit remainder

Applying (1)–(3) to the finite density expression yields

\[
|W(r)-P_0(A)|\le rR_0(A),\qquad0<r\le\frac12,
\]

\[
|W(r)-P_1(B)|\le(1-r)R_1(B),\qquad\frac12\le r<1,
\]

where

\[
R_0(A)=\frac{5A^6}{576}+\frac{109A^5}{960}
+\frac{197A^4}{96}+\frac{387A^3}{16}
+\frac{8321A^2}{40}+\frac{48471A}{40}+\frac{359966}{105},
\]

\[
R_1(B)=\frac{439B^5}{48}+\frac{3679B^4}{64}
+\frac{5479B^3}{12}+\frac{29987B^2}{10}
+\frac{7909673B}{480}+\frac{87210503}{2240}.
\]

For these absolute majorants, each period monomial was bounded using $0<\zeta_2,\zeta_3,\zeta_5<2$ and the triangle inequality. The sharper positivity certificates use the exact rational intervals

\[
\frac{41}{25}<\zeta_2<\frac{33}{20},\qquad
\frac65<\zeta_3<\frac{121}{100},\qquad
\frac{103}{100}<\zeta_5<\frac{26}{25}.
\tag{4}
\]

Each enclosure is checked by the rational partial sum through 256 and the integral tail bound $1/((p-1)256^{p-1})$ for $\zeta_p$. No numerical period approximation is needed.

## Origin certificate

For $r\le\delta$, use the trailing-zero expression, retain its scalar $r^0$ polynomial, and discard positive contributions. First combine the finite polynomial in $r$ multiplying each $A^jH_v(r)$. A polynomial with smallest power $r^m$ is certified nonnegative by bounding its negative higher coefficients at $r=\delta$. For example, the scalar degree-six contribution is

\[
\frac{r(39-11r)}{5760}A^6>0;
\]

its two terms must be grouped before it is discarded. This prevents an artificial negative degree-six tail bound.

For a remaining negative coefficient, (1) gives

\[
r^pH_v(r)\le\frac{\delta^{p+1}}{1-\delta}
\quad(v\ne\varnothing),\qquad
r^p\le\delta^p\quad(p\ge1).
\]

Combining these estimates with (4) produces an explicit rational polynomial $Q_0$ satisfying $W(r)\ge Q_0(A)$. The complete polynomial is retained in the JSON. Its shifted form is

\[
\begin{aligned}
Q_0(8+x)={}&\frac{4192807}{206438400}x^5
+\frac{788221867}{1073479680}x^4
+\frac{30648545479}{2683699200}x^3\\
&+\frac{784177927202447}{8455716864000}x^2
+\frac{8334322812104363}{21139292160000}x
+\frac{768811441386879253}{1099243192320000}.
\end{aligned}
\]

Every coefficient is strictly positive. Since $\log4096=12\log2>8$—the bound $\log2>2/3$ follows by strict convexity of $1/x$ on $[1,2]$—we have $A>8$ throughout this endpoint interval. Therefore $W(r)>0$ there.

## Threshold certificate

Coefficientwise application of (4) gives $P_1(B)\ge\underline P_1(B)$ for $B\ge0$, where

\[
\underline P_1(B)=\frac{B^4}{20}+\frac{123B^3}{640}
+\frac{30359B^2}{20000}+\frac{134691B}{32000}
+\frac{1729560669}{140000000}.
\]

Every coefficient is positive. The Taylor sum for $e^8$ through degree 32 is greater than 2980, and exact rational arithmetic gives

\[
\underline P_1(8)-\frac{R_1(8)}{2980}
=\frac{2085340701209}{31290000000}>0.
\]

For $B\ge8$, positivity of the coefficients of $R_1$ implies $R_1'/R_1\le5/B$. Hence

\[
\frac{d}{dB}\log\frac{e^{-B}R_1(B)}{\underline P_1(B)}
\le-1+\frac5B-\frac{\underline P_1'(B)}{\underline P_1(B)}<0.
\]

The endpoint comparison therefore holds for every $B\ge8$, proving positivity for $1-e^{-8}\le r<1$. In particular it covers $1-\delta\le r<1$.

## Exact reflected representation

For the separate compact-interval proof, [density-sign-reflected.json](density-sign-reflected.json) records the exact expression for $W(1-q)$ in the same format as the density input: a sum of `q^power H_word(q)` with exact period-polynomial coefficients. It uses the scanner's [tangential endpoint table](density/endpoint.json), retaining trailing-zero words rather than discarding logarithmic terms.

If $\bar w$ swaps every zero and one in $w$, the finite reflection identity is

\[
\boxed{H_w(1-q)=\sum_{k=0}^{|w|}(-1)^k
H_{\overline{w[:k]}}(q)\,\operatorname{reg}H_{w[k:]}(1).}
\]

Indeed, differentiation gives $d_qH_{a\omega}(1-q)=-f_{1-a}(q)H_\omega(1-q)$, and the displayed expression obeys the same recurrence. Its tangential constant at $q=0$ is the prescribed regularized endpoint, so the difference is zero. Expanding the original prefactor $(1-q)^p$ gives the exported density expression. This is a change of argument of the already constructed density, not a second discontinuity calculation.

## Reproduction

```sh
uv run --with sympy python research/six-point-complete-monotonicity/work/four-loop-bulk/density-sign-endpoint.py
```

The script performs finite shuffle reductions, exact MZV substitution, rational coefficient bounds, and positive-polynomial checks. It outputs the endpoint polynomial, both majorants, both endpoint certificates, and the reflected representation. The global density theorem uses these analytic tails together with the separately documented compact interval certificate.

# Four-loop boundary line

Status: the stronger nonzero-derivative cube extension fails at four loops. The exact line $\mathcal E^{(4)}(u,1,1)$ has a finite set of seven negative Taylor coefficients. Every other positive-degree coefficient is proved positive. This is an obstruction outside $P$, not a counterexample to the specified amplitude conjecture. The new derivations await independent review.

## Exact function and normalization

Let

$$
G(x)=\mathcal E^{(4)}(1-x,1,1)=\sum_{n\ge0}c_nx^n.
$$

[derive.py](four-loop-line/derive.py) applies the exact line coproduct equation to [system-exact.json](four-loop-scan/system-exact.json). The source amplitude projection is already $\mathtt{euvw[4]}/16$, in the task's coupling, with no cosmic factor. Only the physical weight-eight combination is constructed after the lower-weight states.

The result is an exact 172-term HPL expression in [hpl.json](four-loop-line/hpl.json). Its constant is retained as

$$
c_0=-\frac{5477}{350}\zeta_2^4-\frac32\zeta_2\zeta_3^2
-\frac52\zeta_3\zeta_5+\frac32\zeta(5,3).
$$

The genuine multiple zeta value occurs only in this constant. All nonzero derivative conclusions below are independent of its numerical evaluation. The derivation parses symbolic boundary expressions and does not use precision-marked numerical strings.

The first two coefficients are

$$
c_1=\frac{577}{210}\zeta_2^3+\zeta_2^2+\zeta_2
-\frac12\zeta_3^2+\frac{15}{2}>0,
$$

$$
\boxed{
\begin{aligned}
c_2={}&-\frac{81}{40}\zeta_2^3+\frac{33}{80}\zeta_2^2
+\frac38\zeta_2\zeta_3+\frac{27}{32}\zeta_2\\
&-\frac38\zeta_3^2-\frac{15}{16}\zeta_5+\frac{3467}{512}<0.
\end{aligned}}
$$

A rigorous rational enclosure gives

$$
-0.5099639598411<c_2<-0.5099636393655.
$$

## Complete finite-defect classification

The exact result is

$$
\boxed{c_n<0\ \text{exactly for }n=2,3,\ldots,8;
\qquad c_n>0\ \text{for }n=1\text{ and every }n\ge9.}
$$

The proof has two parts. The finite range $1\le n\le255$ is classified by exact directed-integer intervals. An analytic polynomial lower bound proves every coefficient for $n\ge256$. Thus the negative set is exhaustively determined; it is not inferred from a finite scan.

The [certificate](four-loop-line/certificate.json) retains all finite enclosures and the exact expressions for $c_1,\ldots,c_8$. Its `exact_low_degree` field is a compact source for the defect polynomial

$$
P_{\rm bad}(x)=\sum_{n=2}^8c_nx^n.
$$

After subtracting this polynomial, the nonconstant part of $G$ has strictly positive Taylor coefficients at every degree present. The prescribed constant is not changed in the amplitude itself.

## Analytic coefficient tail

Put $q=\zeta_2$, $s=\zeta_3$, $z_5=\zeta_5$, and $h=H_{n-1}$. The five negative nonconstant HPL weights are

$$
\begin{array}{c|c}
\text{word}&\text{coefficient}\\\hline
11&-1139q^3/210-s^2/2\\
111&q s-5z_5/2\\
011&3q s/2-15z_5/4\\
1111&-51q^2/20\\
0101&-11q^2/10.
\end{array}
$$

Every other nonconstant word weight is nonnegative, as checked with rational zeta enclosures. The negative HPL coefficients themselves obey

$$
\begin{aligned}
n[x^n]H_{11}&=h,\qquad
n[x^n]H_{111}\le h^2/2,\qquad
n[x^n]H_{1111}\le h^3/6,\\
n[x^n]H_{011}&\le1,\qquad
n[x^n]H_{0101}\le q.
\end{aligned}
$$

To retain a positive part of the expression, use the words with initial ones followed by zeros and a final one. Restricting the innermost summation index to one gives

$$
n[x^n]H_{1^{m+1}0^r1}\ge e_m(1/2,1/3,\ldots,1/(n-1)),
\qquad r\ge1.
$$

For $m\ge2$, a union bound on repeated indices in $(h-1)^m$ yields

$$
e_m\ge B_m(h):=
\frac{(h-1)^m-\binom m2(q-1)(h-1)^{m-2}}{m!}.
$$

Also set $B_0=1$, $B_1=h-1$. The union bound is rigorous: the total weight of tuples with a repeated pair is at most $\binom m2(H_{n-1}^{(2)}-1)(h-1)^{m-2}$, while distinct tuples contribute $m!e_m$.

Twelve positive HPL words in the exact expression give the combined multipliers

$$
\begin{aligned}
v_0&=15/2+q+q^2,&v_1&=27/4+q+3q^2/2,\\
v_2&=23/4+3q/2,&v_3&=43/8+15q/8,\\
v_4&=45/8,&v_5&=105/16.
\end{aligned}
$$

Define

$$
\begin{aligned}
P(h)={}&\sum_{m=0}^5v_mB_m(h)
-\left(\frac{1139q^3}{210}+\frac{s^2}{2}\right)h
-\left(\frac{5z_5}{2}-qs\right)\frac{h^2}{2}\\
&-\frac{51q^2}{20}\frac{h^3}{6}
-\left(\frac{15z_5}{4}-\frac{3qs}{2}\right)
-\frac{11q^3}{10}.
\end{aligned}
$$

Then $nc_n\ge P(H_{n-1})$. The exact selected-word list and polynomial are in [tail.json](four-loop-line/tail.json). Every coefficient of $P(6+t)$ is strictly positive. From constant through degree five, certified lower bounds are respectively greater than

$$
172.94,\quad256.36,\quad101.56,\quad18.26,\quad1.60,\quad0.0546.
$$

Since the exact rational harmonic sum satisfies $H_{255}>6$, this proves $c_n>0$ for every $n\ge256$. All zeta-valued scalar inequalities use rational enclosures; displayed decimals only summarize their margins.

## Finite certificate

For an HPL word ending in one, its Taylor coefficients satisfy

$$
[x^n]H_{0w}=\frac{[x^n]H_w}{n},\qquad
[x^n]H_{1w}=\frac1n\sum_{k=0}^{n-1}[x^k]H_w.
$$

[certificate.py](four-loop-line/certificate.py) propagates these positive recurrences with integer endpoints divided by $10^{60}$, rounding every division outward. It then combines the exact HPL weights using rational zeta intervals. The coefficients $2$ through $8$ have strictly negative upper endpoints; degree one and degrees $9$ through $255$ have strictly positive lower endpoints. The finite range is exactly the complement of the proved tail.

## Explicit curvature obstruction

The negative $c_2$ already implies wrong curvature for $u<1$ sufficiently close to one. A simple coefficient majorant gives an explicit interval. Every binary HPL ending in one has each Taylor coefficient at most one: at depth $d$, its coefficient is bounded by

$$
\frac1n e_{d-1}(1,1/2,\ldots,1/(n-1)),
$$

and the sum of these nonnegative quantities over all depths equals one, since $\prod_{k=1}^{n-1}(1+1/k)=n$.

Let $S$ be the certified upper bound on the sum of the absolute HPL weights in the nonconstant expression. Then $|c_n|\le S$ for every $n$. Because $c_3,\ldots,c_8<0$, for $0\le x\le R=1/100$,

$$
G''(x)\le2c_2+
SR^7\left[\frac{72}{1-R}+\frac{18R}{(1-R)^2}
+\frac{2R^2}{(1-R)^3}\right].
$$

The exact certificate makes this upper bound smaller than $-1.01992727812099$. Hence

$$
\boxed{\partial_u^2\mathcal E^{(4)}(u,1,1)<0
\qquad99/100\le u\le1.}
$$

In particular, $(u,v,w)=(99/100,1,1)$ is an explicit boundary-line counterexample to the stronger cube-boundary claim. Analytic continuity also gives wrong curvature at points inside the cube sufficiently close to this line. These points lie outside $P$, so the original conjecture is not refuted.

## Positive derivative information retained

The first derivative remains correctly signed everywhere on the line. Since the bad coefficients are negative and $0\le x<1$,

$$
G'(x)\ge c_1+\sum_{n=2}^8n c_n
>0.3148399657508.
$$

Thus $-\partial_u\mathcal E^{(4)}(u,1,1)>0$ for $0<u<1$. Every derivative of order at least nine also has the required sign, because differentiating annihilates the entire negative polynomial and leaves strictly positive Taylor coefficients.

The derivative orders two through eight fail near $u=1$, as $G^{(p)}(0)=p!c_p<0$. They form a finite defect that a simplex or positive-twistor proof must compensate using mixed-variable contributions. The [conditional simplex repair](four-loop-simplex.md) now gives seven exact allocations absorbing this entire polynomial, together with a positive value lower bound, conditional on the remaining mixed face and bulk signs. The [four-loop face exploration](four-loop-face.md) retains those mixed contributions; the false blanket cube-boundary condition is not used as an induction hypothesis.

## Reproduction

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-line/derive.py
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-line/tail.py
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-line/certificate.py
```

This reconstructs the exact function, proves the analytic tail, classifies the finite complement, and certifies the explicit curvature obstruction and retained first-derivative bound. It does not repeat the earlier interior four-loop jet calculation.

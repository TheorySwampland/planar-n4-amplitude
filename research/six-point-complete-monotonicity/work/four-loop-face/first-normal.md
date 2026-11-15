# Four-loop first normal derivative

Status: the first normal derivative family of the actual four-loop amplitude is completely controlled at every tangential derivative order. The proof uses a uniform harmonic tail and twelve exact initial coefficients. It has not been independently reviewed.

## Claim and exact HPL form

Set

$$
g(x)=[y]\mathcal E^{(4)}(1-x,1-y,1),\qquad 0<x<1.
$$

Every Taylor coefficient of $g$ at zero is strictly positive. Therefore

$$
\boxed{(-1)^{i+1}\partial_u^i\partial_v
\mathcal E^{(4)}(u,1,1)>0
\qquad(i\ge0,\ 0<u<1).}
$$

This controls a mixed boundary family. It makes no claim about pure derivative signs of $\mathcal E^{(4)}(u,1,1)$ or all mixed derivatives throughout the face.

The exact [radial representation](radial.json) uses $\mathcal E^{(4)}=\mathtt{euvw[4]}/16$, with its genuine $\zeta(5,3)$ constant retained. Extracting one power of $y$ by the established radial integration rule gives

$$
g(x)=C(x)/x+B(x).
$$

[First-normal.json](first-normal.json) records the complete HPL expressions. Every HPL uses the alphabet $0,1$, ends in $1$, and has argument $x$. The genuine depth-two zeta constant drops out of this derivative without any normalization change. The extraction is reproduced by [first-normal.py](first-normal.py).

## Coefficient domination

Write $A\succeq B$ when every Taylor coefficient of $A-B$ is nonnegative. Two elementary operations suffice:

* A leading zero can be deleted in an upper bound: $H_{0w}\preceq H_w$, since it divides the coefficient of degree $n\ge1$ by $n$.
* If $H_w(1)=M<\infty$, then $H_{1w}\preceq MH_1$, since its degree-$n$ coefficient is $n^{-1}\sum_{r<n}[x^r]H_w\le M/n$. Prepending further $1$ letters preserves the inequality.

For an admissible tail of weight $m$, the multiple-zeta sum formula gives the uniform bound $H_w(1)\le\zeta_m$. Indeed, the sum over all admissible compositions of fixed weight and depth equals $\zeta_m$, and every summand is positive. We use this standard theorem as recorded in equation (2) of [Guo–Xie, arXiv:0809.5110v1](https://arxiv.org/html/0809.5110v1). At weight four we retain the sharper values $H_{0011}(1)=\zeta_4/4$ and $H_{0101}(1)=3\zeta_4/4$.

Consequently, if a negative HPL term has word $0^a1^bw$, with either an empty tail or an admissible tail beginning with zero, it can be bounded by a negative multiple of $H_{1^b}$. This is applied only as an upper bound on the positive HPL being subtracted. All dropped terms have positive scalar coefficients and nonnegative HPL coefficients.

Put $q=\zeta_2$, $s=\zeta_3$, $t=\zeta_5$, and $r=\zeta_4=2q^2/5$. The resulting lower bound on $C$ is

$$
C\succeq c_1H_1+c_2H_{11}+c_3H_{111},
$$

$$
\begin{aligned}
c_1&=-\frac{13q^3}{140}+\frac{17q^2}{20}+q>0,\\
c_2&=-\frac{9qs}{8}-\frac s4+\frac{5t}{2}>0,\\
c_3&=\frac{q^2}{8}+\frac{5q}{16}>0.
\end{aligned}
$$

All three signs have rigorous rational zeta enclosures; the narrowest margin is $c_2>0.0673377$. Thus $C$ has nonnegative Taylor coefficients, with zero constant term, and division by $x$ preserves coefficient positivity.

## Lower bound for the remaining term

The same operation gives

$$
B\succeq K_0+\sum_{b=1}^{6}K_bH_{1^b},
$$

where

$$
\begin{aligned}
K_0={}&\frac{577q^3}{210}-\frac{q^2}{20}-\frac{s^2}{2}+\frac{15}{2},\\
K_1={}&\frac{397q^3}{140}-\frac{247q^2}{160}-\frac{5q}{8}
-\frac{3s}{2}-\frac{3t}{2}-\frac54,\\
K_2={}&\frac{243q^2}{160}-\frac{qs}{4}-\frac{7q}{16}
+\frac s4-\frac{51t}{8}-\frac54,\\
K_3={}&\frac{79q^2}{40}-\frac q4-\frac9{16},\\
K_4={}&\frac{9q}{8}-\frac{3s}{2}-\frac38,\\
K_5={}&\frac{15q}{16},\qquad K_6=\frac{15}{16}.
\end{aligned}
$$

Here $K_0,K_1,K_3,K_5,K_6$ are positive, while $K_2,K_4$ are negative. The finite exact certificate records every individual domination rule producing this bound; it does not assume the remaining negative coefficients have the desired sign.

Let $H=H_{n-1}$ and let $e_b$ be the elementary symmetric polynomial of degree $b$ in $1,1/2,\ldots,1/(n-1)$. Then

$$
n[x^n]H_{1^b}=e_{b-1}.
$$

The elementary identities imply

$$
e_2\ge\frac{H^2-q}{2},\qquad
e_3\le\frac{H^3}{6},\qquad
e_4\ge\frac{H^4}{24}-\frac{qH^2}{4}-\frac r4,
$$

and $e_5\ge0$. For example,

$$
24e_4=H^4-6H^2H_{n-1}^{(2)}+3(H_{n-1}^{(2)})^2
+8HH_{n-1}^{(3)}-6H_{n-1}^{(4)},
$$

which proves its lower bound by dropping only positive terms. The signs of $K_3,K_4,K_5$ are accounted for when substituting these inequalities. Thus

$$
n[x^n]B\ge P(H),
$$

$$
P(H)=K_1+K_2H+\frac{K_3}{2}(H^2-q)
+\frac{K_4}{6}H^3
+K_5\left(\frac{H^4}{24}-\frac{qH^2}{4}-\frac r4\right).
$$

Every coefficient of the polynomial $P(3+R)$ in $R$ is strictly positive, as certified by exact rational zeta intervals. In particular,

$$
P(3)>2.49207086928882.
$$

Since $H_{11}>3$, all coefficients of $B$ at degrees $n\ge12$ are strictly positive. Since $C/x$ already has nonnegative coefficients, this proves the entire infinite tail of $g$.

## Finite initial certificate

Only degrees $0\le n\le11$ remain. Each is computed exactly from the two HPL expressions and enclosed with rational bounds for the ordinary zeta values. All twelve lower endpoints are positive; the smallest exceeds $7.80757589350149$. The first mixed coefficient is

$$
[x]g(x)=\frac{286}{35}\zeta_2^3
-\frac12\zeta_2\zeta_3+\frac54\zeta_5>0.
$$

The finite region is fixed by the analytic tail proof, so no derivative cutoff is being promoted to an all-order conclusion. Absolute convergence for $|x|<1$ permits arbitrary termwise differentiation, completing the theorem.

## Reproduction

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-face/first-normal.py
uv run --with sympy research/six-point-complete-monotonicity/work/four-loop-face/first-normal-certificate.py
```

[First-normal-certificate.json](first-normal-certificate.json) stores the source hash, every negative-term upper bound and dropped positive term, the exact $K_b$, the positive shifted-polynomial coefficients, and the twelve exact initial enclosures. The source-dependent sign claims use rational arithmetic; displayed decimals are only readable summaries.

The full bivariate face and the original all-loop proposition require additional work. This proof supplies the entire first normal family at four loops.

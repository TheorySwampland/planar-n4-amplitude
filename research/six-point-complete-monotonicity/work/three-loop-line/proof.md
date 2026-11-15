# Three-loop line derivative proof

Status: all nonzero pure derivative signs of $-\mathcal E^{(3)}(u,1,1)$ are proved for $0<u<1$, conditional only on the exact HPL restriction in [hpl.json](hpl.json), which was derived from the author coproduct system by [derive.py](derive.py). The new proof has not been independently reviewed. It supplies boundary data outside $P$ and does not establish signs of mixed derivatives inside $P$.

## Claim

Set $z=1-u$ and

$$
F(z)=-\mathcal E^{(3)}(1-z,1,1)
-\bigl[-\mathcal E^{(3)}(1,1,1)\bigr].
$$

The removed constant is

$$
-\mathcal E^{(3)}(1,1,1)
=-\frac{59}{15}\zeta_2^3-\zeta_3^2<0.
$$

Every coefficient of $z^n$ in $F$ is strictly positive for $n\ge1$. Therefore the nonconstant function $F(1-u)$ is CM on $(0,1)$, and

$$
(-1)^j\frac{d^j}{du^j}
[-\mathcal E^{(3)}(u,1,1)]>0
\qquad(j\ge1,\ 0<u<1).
$$

The negative boundary constant is retained in the full amplitude. This proof deliberately does not assert positivity of the full line restriction.

## Positive term reduction

Write $q=\zeta_2$. In the exact HPL expression, the sole negative nonconstant HPL coefficient is

$$
-\frac{11q^2}{10}H_{11}(z).
$$

All other HPL coefficients are positive. Retain only the four positive terms

$$
\frac q2H_{1001}
+\frac{3q}4H_{1101}
+\frac32H_{100001}
+\frac32H_{110001}
$$

alongside this negative term. Every omitted HPL has nonnegative Taylor coefficients, so dropping it gives a valid coefficientwise lower bound.

Let $H_r^{(p)}=\sum_{k=1}^r k^{-p}$ and $H_r=H_r^{(1)}$. The relevant coefficients are

$$
[z^n]H_{11}=\frac{H_{n-1}}n,\qquad
[z^n]H_{1001}=\frac{H_{n-1}^{(3)}}n,\qquad
[z^n]H_{100001}=\frac{H_{n-1}^{(5)}}n,
$$

and

$$
[z^n]H_{110^{r-1}1}
=\frac1n\sum_{k=1}^{n-2}\frac{H_{n-1}-H_k}{k^r}.
$$

Here $r=2$ produces $H_{1101}$ and $r=4$ produces $H_{110001}$. For $n\ge5$, retaining $k=1,2,3$ gives

$$
\sum_{k=1}^{n-2}\frac{H_{n-1}-H_k}{k^r}
\ge S_r H_{n-1}-C_r,
$$

where

$$
S_r=\sum_{k=1}^3k^{-r},\qquad
C_r=\sum_{k=1}^3H_k k^{-r}.
$$

Also $H_{n-1}^{(3)}\ge1$ and $H_{n-1}^{(5)}\ge1$. Combining these inequalities yields

$$
n[z^n]F\ge A(q)H_{n-1}+B(q),
$$

with

$$
A(q)=-\frac{11q^2}{10}+\frac{49q}{48}+\frac{1393}{864},
\qquad
B(q)=-\frac{197q}{288}-\frac{905}{5184}.
$$

## Infinite tail

For $n\ge64$, the exact harmonic sum gives $H_{n-1}\ge H_{63}>9/2$. Rational enclosures of $q$ prove

$$
A(q)>0,
$$

and

$$
\frac92A(q)+B(q)
=-\frac{99q^2}{20}+\frac{563q}{144}+\frac{18353}{2592}
>0.1181178731540572.
$$

The displayed decimal is a conservative presentation of an exact rational lower bound stored in the certificate. Thus every coefficient with $n\ge64$ is strictly positive. This is a bound for the infinite tail, not a numerical scan.

## Finite certificate

The coefficients $1\le n\le63$ are computed as exact polynomials in $q$ using the HPL coefficient recurrence. For $H_{0w}$, divide coefficient $n$ of $H_w$ by $n$; for $H_{1w}$, divide the sum of coefficients $0$ through $n-1$ of $H_w$ by $n$. The base word is $H_\emptyset=1$.

Every finite coefficient is certified strictly positive using the same rigorous rational zeta enclosure as the [five-loop HPL certificate](../hpl-certificate.md). No floating-point coefficient is used for a sign claim. The [certificate](certificate.json) stores all 63 exact coefficient polynomials, their rational intervals, the tail polynomials, and the HPL source hash. The verifier also checks that the four retained positive terms have precisely the required source coefficients and that all dropped terms have nonnegative coefficients.

Run:

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/three-loop-line/certificate.py
```

This proves the whole positive-degree series because the finite range and analytic tail cover every integer $n\ge1$. Standard convergence of HPL series for $|z|<1$ then permits arbitrary termwise differentiation.

## Attempt retained

The existing four HPL transport rules did not yield a feasible decomposition for the nonconstant $-\mathcal E^{(3)}$ line or for its signed logarithm. An additional candidate harmonic domination rule also did not close that linear program. These failures are recorded in [certificate-search.json](certificate-search.json) and do not imply failure of the functions' derivative signs. The successful proof above uses a finite exact coefficient certificate together with an analytic harmonic bound instead.

No pure-line proof for the three-loop logarithm is claimed here. In particular, even such a line proof would not repair the separate interior mixed-derivative obstruction found in the full three-loop logarithm.

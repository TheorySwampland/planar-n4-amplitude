# Jacobi ratio reduction

The proposed normalized radial polynomials have positive reciprocal Taylor series. The stronger product-ratio conjecture reduces to a precise power-sum inequality for shifted Jacobi zeros. Its first logarithmic coefficient has a uniform positive margin, but the required all-order inequality is not established here. No amplitude scan or broad parameter scan was performed.

## Normalized polynomial

For nonnegative integers $m,n$, define

$$
h_{mn}(z)=\sum_{r\ge0}\binom mr\binom nr z^r,
\qquad
p_{mn}(t)=\frac{h_{mn}(1-t)}{\binom{m+n}{m}}.
$$

Vandermonde's identity gives $p_{mn}(0)=1$, and expansion at $t=0$ gives the equivalent formula

$$
\boxed{
p_{mn}(t)=\sum_{k=0}^{\min(m,n)}
(-t)^k\frac{\binom mk\binom nk}{\binom{m+n}{k}}.
}
\tag{1}
$$

This identity follows by expanding $(1-t)^r$ and using

$$
\sum_{r\ge k}\binom mr\binom nr\binom rk
=\binom mk\binom{m+n-k}{n-k}.
$$

If $m\le n$, a finite hypergeometric transformation gives

$$
p_{mn}(t)=
\frac{t^m}{\binom{m+n}{m}}
P_m^{(0,n-m)}(2/t-1).
\tag{2}
$$

The shifted polynomial $P_m^{(0,n-m)}(2\lambda-1)$ is orthogonal on $(0,1)$ with respect to the positive weight $\lambda^{n-m}$. This follows directly from its Rodrigues expression

$$
P_m^{(0,n-m)}(2\lambda-1)
=\frac{\lambda^{m-n}}{m!}
\frac{d^m}{d\lambda^m}
\bigl[\lambda^n(\lambda-1)^m\bigr].
$$

Integration by parts against every polynomial of degree below $m$ has no endpoint term and vanishes. The usual sign-change argument for a polynomial orthogonal under a positive interval weight then places its $m$ simple zeros in $(0,1)$. Let these shifted zeros be $\lambda_1,\ldots,\lambda_m$. Equation (2) and $p(0)=1$ imply

$$
p_{mn}(t)=\prod_{r=1}^{\min(m,n)}(1-\lambda_rt),
\qquad 0<\lambda_r<1.
\tag{3}
$$

The degree-zero cases have $p_{m0}=p_{0n}=1$. It follows at once that $1/p_{mn}(t)$ has nonnegative Taylor coefficients. This statement is exact for every $m,n$.

## Product-ratio condition

For the proposed indices

$$
A=a+c+2,\qquad B=b+d+2,
$$

consider

$$
Q(t)=\frac{p_{ab}(t)p_{cd}(t)}{p_{AB}(t)}.
$$

Define the Jacobi-zero power sums

$$
S_k(m,n)=\sum_{r=1}^{\min(m,n)}\lambda_r(m,n)^k,
\qquad k\ge1.
$$

Then

$$
\boxed{
\log Q(t)=
\sum_{k\ge1}\frac{
S_k(A,B)-S_k(a,b)-S_k(c,d)}{k}\,t^k.
}
\tag{4}
$$

Thus nonnegative logarithmic coefficients are exactly the all-integer-power inequalities

$$
S_k(a+c+2,b+d+2)\ge S_k(a,b)+S_k(c,d)
\qquad(k\ge1).
\tag{5}
$$

If (5) holds, exponentiating (4) proves nonnegative Taylor coefficients of $Q$. A weak-majorization theorem comparing the denominator's zero vector with the union of the two numerator zero vectors would suffice. Ordinary interlacing of a single Jacobi family is not that theorem: the two numerator factors can have different degrees and Jacobi parameters, and both contributions must be dominated simultaneously. Conversely, coefficient positivity of $Q$ could hold even if the stronger logarithmic condition fails.

## First coefficient

Equation (1) gives

$$
S_1(m,n)=\frac{mn}{m+n},
$$

with value zero for the degree-zero cases. Put $x=a+c$, $y=b+d$, $N=x+y$. For $a+b>0$, $c+d>0$, one has the exact identity

$$
\begin{aligned}
S_1(A,B)-S_1(a,b)-S_1(c,d)
={}&1+\frac{(x-y)^2}{N(N+4)}\\
&+\frac{(ad-bc)^2}{(a+b)(c+d)N}\ge1.
\end{aligned}
\tag{6}
$$

The degree-zero edge cases follow directly from $mn/(m+n)$ and have the same lower bound. This is a uniform strictly positive first logarithmic coefficient. It does not settle any of the higher-power inequalities in (5).

For possible exact analysis, the finite hypergeometric equation associated with (1) is

$$
t(1-t)p''+[-N+(N-1)t]p'-mn\,p=0,
\qquad N=m+n.
$$

Writing $-p'/p=\sum_{r\ge0}S_{r+1}t^r$ yields

$$
\begin{aligned}
(N-r)(S_{r+1}-S_r)
={}&\sum_{a+b=r\atop a,b\ge1}S_aS_b
-\sum_{a+b=r+1\atop a,b\ge1}S_aS_b
\qquad(r\ge1).
\end{aligned}
\tag{7}
$$

For example $S_2=S_1-S_1^2/(N-1)$ when $N>1$. Equation (7) is a concrete finite-parameter reduction, but its subtraction terms do not immediately preserve inequality (5), and the factor $N-r$ vanishes at a finite index. It is not presented as a positive induction.

## Limitation for the amplitude

Even an affirmative proof of (5) would only supply one possible kernel-preservation lemma. If a transverse state $F_{ij}$ is divided by $p_{i-1,j-1}$, its reciprocal has positive Taylor coefficients, but reconstructing $F_{ij}$ multiplies by the alternating polynomial $p_{i-1,j-1}$. Positivity of the rescaled state therefore does not imply positivity of the original amplitude coefficients.

The ratio could be useful inside a variation-of-constants formula that controls this final multiplication or identifies a stronger invariant cone. No such representation is established here. The bounded result is the exact Jacobi factorization, the equivalence (4)–(5), and the first-coefficient margin (6); the all-order ratio question and its application to the bulk amplitude remain open.

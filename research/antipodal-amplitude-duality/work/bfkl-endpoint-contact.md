# BFKL endpoint polynomial

The lower endpoint of the universal sewing primitive is not zero. Its complete maximal-length normal polynomial and its common-cutoff finite part have closed forms at every order. The finite part vanishes for even energy moments and is an explicit even power of \(\log A\) for odd moments. This fixes the target-side boundary term that a physical contour prescription must reproduce or cancel.

The derivation uses the proved BFKL word series through its [Riccati characterization](bfkl-riccati-evolution.md). It does not assign an independent finite part to the physical scalar, fermion, or gluon contributions.

## Moment normalization

Put \(S=U+B\), \(X=B-U\), and write

\[
Q'(t)=\tfrac12(Q(t)^2-X^2),\qquad Q(0)=S,
\qquad q_k=\left.\partial_t^kQ\right|_{t=0}.
\]

Thus \(q_k\), rather than the ordinary Taylor coefficient \(q_k/k!\), has the normalization of the BFKL energy moment \(\mathcal I[E^k]\) before bilocal completion.

For \(k\ge1\), the pure words \(U^{k+1},B^{k+1}\) have zero coefficient. This follows directly from the Riccati equation restricted to either one-letter quotient: with \(B=0\), \(Q(0)=U\), \(X=-U\), and \(Q(t)=U\) is the unique solution; similarly for \(U=0\).

Let \(c_{ab}\) be the coefficient of \(U^aB^b\) in \(q_{a+b-1}\), with \(a,b\ge1\). Then

\[
\boxed{c_{ab}=2^{2-a-b}\binom{a+b-2}{a-1}.}
\tag{1}
\]

To prove it, differentiate the Riccati equation \(k-1\) times. A word with only the single transition \(U\to B\) cannot be obtained by concatenating two nonconstant mixed words: that would introduce another transition. Consequently, for \(a+b>2\), only a single \(U\) on the left or a single \(B\) on the right contributes,

\[
c_{ab}=\frac12(c_{a-1,b}+c_{a,b-1}),\qquad c_{11}=1,
\]

with a zero boundary when one exponent is zero at higher weight. This is the rescaled Pascal recurrence, proving (1) at every order. It is not an extrapolation from computed moments.

## Common endpoint map

For the universal primitive, the two arguments are

\[
p=\frac{x}{A+x},\qquad q=\frac1{1+Ax},\qquad A>0.
\]

At the lower endpoint define \(\lambda=\log x\), \(\ell=\log A\). Their logarithmic normal map is

\[
U(p)\mapsto\lambda-\ell,\quad B(p)\mapsto0,
\qquad U(q)\mapsto0,\quad B(q)\mapsto\lambda+\ell.
\tag{2}
\]

In \(\mathbb B(q_k)=\sum_{w=p'q'}p'\otimes\operatorname{rev}q'\), only the two-block words \(U^aB^b\) survive this map. Repeated-letter hyperlogarithms contribute \(\log^a/a!\). The complete endpoint polynomial is therefore

\[
T_k(\lambda,\ell)
=2^{1-k}\sum_{a=1}^k
\binom{k-1}{a-1}
\frac{(\lambda-\ell)^a(\lambda+\ell)^{k+1-a}}
{a!(k+1-a)!},\qquad k\ge1.
\tag{3}
\]

The zeroth polynomial is \(T_0=2\lambda\). These statements concern maximal iterated length. Positive-weight constants from endpoint regularization multiply shorter functions and are not determined by (2).

## Closed finite part

The common-\(x\) finite part is the coefficient of \(\lambda^0\). Equation (3) gives

\[
T_k(0,\ell)=
\frac{2^{1-k}\ell^{k+1}}{(k+1)!}
\operatorname{Coeff}_{z^k}\bigl((1-z)^{k+1}(1+z)^{k-1}\bigr).
\tag{4}
\]

Use \((1-z)^{k+1}(1+z)^{k-1}=(1-z)^2(1-z^2)^{k-1}\). For even \(k\), the two even-power contributions cancel. For \(k=2m-1\), only the \(-2z\) term contributes, giving

\[
\boxed{T_{2m}(0,\ell)=0,}
\]

\[
\boxed{T_{2m-1}(0,\ell)=
\frac{(-1)^m2^{2-2m}}{m!(m-1)!(2m-1)}\,\ell^{2m},
\qquad m\ge1.}
\tag{5}
\]

For example, the first nonzero finite parts are

\[
-\ell^2,\qquad \frac{\ell^4}{24},\qquad
-\frac{\ell^6}{960},\qquad \frac{\ell^8}{64512}.
\]

The factorial convention is important: the coefficient of \(t^k\) in the generating function has these finite parts divided by another \(k!\).

## Jacobi form

The whole divergent polynomial, not just its finite part, also has a compact form:

\[
\boxed{T_k(\lambda,\ell)=
\frac{(\lambda^2-\ell^2)\ell^{k-1}}{k\,k!}
P_{k-1}^{(1,1)}(\lambda/\ell).}
\tag{6}
\]

The apparent division by \(\ell\) cancels, so (6) is a polynomial and remains meaningful at \(\ell=0\). To verify it directly, substitute the binomial definition

\[
P_n^{(1,1)}(z)=2^{-n}\sum_{j=0}^n
\binom{n+1}{j}\binom{n+1}{n-j}
(z-1)^{n-j}(z+1)^j
\]

into (6) and set \(a=n-j+1\). It reproduces (3) term by term. Differentiating the same coefficient formula gives

\[
(\lambda^2-\ell^2)\partial_\lambda^2T_k=k(k+1)T_k,
\qquad T_k(\ell,\ell)=T_k(-\ell,\ell)=0.
\tag{7}
\]

Equations (6)–(7) provide a compact boundary certificate for a contour-contact calculation. Agreement with (5) must follow from the physical prescription, rather than from simply discarding this endpoint.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/bfkl-endpoint-contact.py
```

The script checks the new block coefficient, endpoint polynomial, Jacobi expression, finite part, and differential equation through moment ten using exact arithmetic. These checks validate the implementation; the all-order proof is the Pascal and binomial argument above. [bfkl-endpoint-contact.json](bfkl-endpoint-contact.json) retains the normalization and explicit polynomials.

The physical scalar-plus-localized-pair sewing must still carry its own common contour and contact prescription. This note determines the target boundary term and does not by itself prove that the complete Born moment equals the completed BFKL generator.

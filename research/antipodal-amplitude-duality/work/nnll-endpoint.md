# NNLL endpoint cancellation

The complete maximal-length NNLL word primitive has zero finite part at the lower sewing endpoint at every order. Its full endpoint polynomial is divisible by the common cutoff logarithm. An exact differential factorization proves this directly and also explains the earlier NLL cancellation.

This is a statement about the [independent BFKL NNLL generator](bfkl-nnll-symbol-generator.md). It does not assign a physical contour finite part. A physical sewing result must separately identify its contour contribution with this endpoint.

## Monotone quotient

Write \(U=[u]\), \(B=[1-u]\), \(X=B-U\), and use the Riccati series

\[
Q'=\frac12(Q^2-X^2),\qquad Q(0)=U+B.
\]

At the bilocal endpoint only words \(U^aB^b\) survive. Thus the calculation can be performed exactly in the quotient that annihilates every word containing \(BU\). As in [nll-endpoint.md](nll-endpoint.md), use

\[
U=\begin{pmatrix}z&z\\0&0\end{pmatrix},\qquad
B=\begin{pmatrix}0&0\\0&w\end{pmatrix}.
\]

The off-diagonal entry of a mixed word \(U^aB^b\), \(a,b\ge1\), is \(z^aw^b\). Pure \(U\) powers contribute to both the upper diagonal and the off-diagonal, and pure \(B\) powers to the lower diagonal. The quotient solution is

\[
Q=\begin{pmatrix}z&z+f\\0&w\end{pmatrix},\qquad
f=\frac{2zw}{z+w}\left(e^{t(z+w)/2}-1\right).
\]

Substituting these two matrices into the finite free polynomial \(W(t)\) of the NNLL generator gives zero diagonal and

\[
\boxed{\begin{aligned}
W_{12}=zw e^{t(z+w)/2}\bigg[&
\frac38(z+w)(2z^2+zw+2w^2)\\
&+\frac t{16}(4z^4+5z^3w+6z^2w^2+5zw^3+4w^4)\\
&+\frac{t^2}{64}(z+w)(z^2+w^2)^2
\bigg].
\end{aligned}}
\tag{1}
\]

This is an exact matrix reduction of the three NNLL polynomial coefficients, with no loop-order truncation.

## Endpoint operator

Let \(\lambda=\log x\) be the common endpoint cutoff logarithm and \(\ell=\log A\). Define the normal map on commuting monomials by

\[
\mathfrak E_{\lambda,\ell}(z^aw^b)
=\frac{(\lambda-\ell)^a(\lambda+\ell)^b}{a!\,b!}.
\tag{2}
\]

It is precisely the maximal-length bilocal endpoint map. Introduce

\[
\mathscr R=z^2\partial_z+w^2\partial_w+z+w.
\tag{3}
\]

For every monomial,

\[
\mathfrak E_{\lambda,\ell}\bigl[(z^2\partial_z+z)z^aw^b\bigr]
=(\lambda-\ell)\mathfrak E_{\lambda,\ell}(z^aw^b),
\]

and the analogous \(w\) expression gives \(\lambda+\ell\). Hence, coefficientwise for every formal series,

\[
\boxed{\mathfrak E_{\lambda,\ell}\mathscr R
=2\lambda\,\mathfrak E_{\lambda,\ell}.}
\tag{4}
\]

In particular, every \(\mathscr R\)-image has zero common-cutoff finite part.

## Exact factorization

Equation (1) has the factorization

\[
\boxed{
W_{12}=\mathscr R\left[
zw e^{t(z+w)/2}\left\{
\frac{3(z^2+w^2)+4zw}{16}
+\frac{t(z+w)(z^2+w^2)}{32}
\right\}\right].
}
\tag{5}
\]

To verify it, apply \(z^2\partial_z+w^2\partial_w\) separately to the polynomial and the exponential. The latter gives \(t(z^2+w^2)/2\). Grouping the resulting terms of degree zero, one, and two in the explicit \(t\) factors reproduces (1).

Let \(w_k=\partial_t^kW(0)\). The \(k\)-th moment of the bracketed preimage in (5) is especially simple:

\[
\boxed{
F_k(z,w)=2^{-k-4}zw(z+w)^k
\left[(k+3)(z^2+w^2)+4zw\right],\qquad k\ge0.
}
\tag{6}
\]

Combining (2), (4), and (6) gives the entire NNLL endpoint polynomial,

\[
\boxed{
\mathcal T_k^{\rm NNLL}(\lambda,\ell)
=2\lambda\,\mathfrak E_{\lambda,\ell}(F_k).
}
\tag{7}
\]

For an explicit finite sum, define \(a+b=k+4\) and

\[
f_{ab}=2^{-k-4}\left[
(k+3)\left\{\binom{k}{a-3}+\binom{k}{a-1}\right\}
+4\binom{k}{a-2}
\right],
\]

with out-of-range binomial coefficients set to zero. Then

\[
\mathcal T_k^{\rm NNLL}(\lambda,\ell)
=2\lambda\sum_{a=1}^{k+3}
f_{a,k+4-a}\,
\frac{(\lambda-\ell)^a(\lambda+\ell)^{k+4-a}}
{a!\,(k+4-a)!}.
\tag{8}
\]

The ordinary coefficient of \(t^k\) in the endpoint of \(W(t)\) is (7) divided by \(k!\). Equations (7)–(8) prove

\[
\boxed{\operatorname{FP}_{x=0}\mathbb B(w_k)
=\mathcal T_k^{\rm NNLL}(0,\ell)=0,\qquad k\ge0.}
\tag{9}
\]

There is no exception at the zeroth NNLL moment. Positive-weight endpoint periods multiplying shorter functions are outside this maximal-length statement.

## Reusable criterion

The previous NLL quotient obeys

\[
P_{12}=-\frac12\mathscr R\!\left[zw e^{t(z+w)/2}\right].
\tag{10}
\]

Thus the NLL binomial cancellation has the same origin: its full moment endpoint is

\[
\mathcal T_k^{\rm NLL}(\lambda,\ell)
=-\lambda\,\mathfrak E_{\lambda,\ell}
\left[2^{-k}zw(z+w)^k\right].
\]

More generally, within homogeneous mixed polynomials of degree \(n\), being an \(\mathscr R\)-image is equivalent to having zero endpoint at \(\lambda=0\). The map \(\mathscr R\) sends the \(n-2\) dimensional mixed degree-\((n-1)\) space injectively into degree \(n\): the least nonzero \(z\)-power cannot cancel under its \(w\)-raising term. Its image lies in the kernel of \(\mathfrak E_{0,\ell}\) by (4). That kernel also has dimension \(n-2\), proving equality.

This criterion is available for future logarithmic orders. Equations (5) and (10) prove it for NNLL and NLL; they do not assert that an uncomputed higher-order spectral generator has the same factorization.

## Reproduction

Run the script with uv run research/antipodal-amplitude-duality/work/nnll-endpoint.py from the repository root.

[nnll-endpoint.py](nnll-endpoint.py) verifies the exact matrix factorization and compares (7) with the independent NNLL word generator through \(k=5\). The [JSON record](nnll-endpoint.json) retains the complete endpoint polynomials and normalization. The all-order proof is (1)–(7), rather than an extrapolation from those finite implementation checks.

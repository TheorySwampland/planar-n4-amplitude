# NLL endpoint cancellation

The complete NLL word primitive has a zero common-cutoff finite part at the lower sewing endpoint at every order. This differs from the separate terms in that primitive, whose endpoint constants need not vanish. The result determines the target-side endpoint without assuming a physical contour prescription.

## Primitive and endpoint

Use the [NLL generator](bfkl-nll-symbol-generator.md)

\[
P(t)=-\frac12Q''-\frac38[X,[X,Q]]
+\frac t8(XQXQ+QXQX-2QX^2Q),
\qquad Q'=\frac12(Q^2-X^2),\quad Q(0)=U+B,\quad X=B-U.
\]

Set \(p_k=\partial_t^kP(0)\). Its weight is \(k+3\). The bilocal endpoint, with \(\lambda=\log x\) and \(\ell=\log A\), has the same normal map as in [bfkl-endpoint-contact.md](bfkl-endpoint-contact.md):

\[
U(p)\mapsto\lambda-\ell,\quad B(p)\mapsto0,\qquad
U(q)\mapsto0,\quad B(q)\mapsto\lambda+\ell.
\]

Only words \(U^aB^b\) survive, and their unique surviving cut supplies

\[
\mathfrak e(U^aB^b)=
\frac{(\lambda-\ell)^a(\lambda+\ell)^b}{a!\,b!}.
\]

Pure words in \(p_k\) vanish. The common-cutoff finite part is obtained by setting \(\lambda=0\), retaining \(\ell\).

## Closed block coefficient

The endpoint calculation can be performed exactly in the quotient that sets every word containing \(BU\) to zero. A faithful coefficient device for the surviving words is

\[
U=\begin{pmatrix}z&z\\0&0\end{pmatrix},\qquad
B=\begin{pmatrix}0&0\\0&w\end{pmatrix}.
\]

Then \(BU=0\), while the off-diagonal entry of \(U^aB^b\), for \(a,b\ge1\), is \(z^aw^b\). Pure \(U\) powers contribute equally to the upper diagonal and off-diagonal, so their contribution can be separated. The Riccati solution in this quotient is

\[
Q=\begin{pmatrix}z&z+f\\0&w\end{pmatrix},\qquad
f=\frac{2zw}{z+w}\left(e^{t(z+w)/2}-1\right).
\]

Indeed \(f'=zw+(z+w)f/2\), with \(f(0)=0\). Direct matrix multiplication gives

\[
([X,[X,Q]])_{12}=2zw(z+w)e^{t(z+w)/2},
\]

\[
\left[\frac{XQXQ+QXQX-2QX^2Q}{8}\right]_{12}
=-\frac14zw(z^2+w^2)e^{t(z+w)/2}.
\]

Thus \(P\) has zero diagonal and the exact mixed generating function

\[
\boxed{P_{12}
=-\frac{zw}{4}\left[4(z+w)+t(z^2+w^2)\right]e^{t(z+w)/2}.}
\]

For \(a+b=k+3\), the coefficient \(d_{ab}\) of \(U^aB^b\) in \(p_k\) is therefore

\[
\boxed{
d_{ab}=-2^{-k}\left[
\binom{k+1}{a-1}
+\frac{k}{2}\left\{\binom{k-1}{a-3}+\binom{k-1}{a-1}\right\}
\right].}
\]

The second term is absent for \(k=0\), and binomial coefficients outside their ordinary range mean zero. This formula is an exact quotient calculation, not a fitted continuation of a finite table.

Consequently the complete endpoint polynomial is

\[
\boxed{\mathcal T_k^{\rm NLL}(\lambda,\ell)=
\sum_{a=1}^{k+2}d_{a,k+3-a}
\frac{(\lambda-\ell)^a(\lambda+\ell)^{k+3-a}}
{a!\,(k+3-a)!}.}
\]

The coefficient of \(t^k\) in the endpoint of \(P(t)\) is this polynomial divided by \(k!\).

## Vanishing finite part

The coefficients obey \(d_{ab}=d_{ba}\). If \(k\) is even, the weight \(k+3\) is odd, so pairing \(a,b\) makes \(\mathcal T_k^{\rm NLL}(0,\ell)\) vanish, including \(k=0\).

For odd \(k=2m-1\), put \(n=k+3\). Up to the common factor \(-2^{-k}\ell^n/n!\), the finite part is

\[
S_1+\frac{k}{2}S_2,
\]

\[
S_1=\sum_a(-1)^a\binom na\binom{k+1}{a-1},
\quad
S_2=\sum_a(-1)^a\binom na
\left[\binom{k-1}{a-3}+\binom{k-1}{a-1}\right].
\]

Vandermonde coefficient extraction gives

\[
S_1=[z^{k+2}](1-z)^2(1-z^2)^{k+1},
\]

\[
S_2=[z^{k+2}](1+z^2)(1-z)^4(1-z^2)^{k-1}.
\]

For \(k=2m-1\), only the odd part of the elementary prefactor contributes. It follows that

\[
S_1=-2(-1)^m\binom{2m}{m},\qquad
S_2=\frac{8(-1)^m}{m}\binom{2m-2}{m-1}.
\]

Since \(\binom{2m}{m}=2(2m-1)\binom{2m-2}{m-1}/m\), these terms cancel exactly. Therefore

\[
\boxed{\operatorname{FP}_{x=0}\mathbb B(p_k)
=\mathcal T_k^{\rm NLL}(0,\ell)=0,\qquad k\ge0.}
\]

This is a statement about maximal iterated length. Endpoint periods multiplying shorter functions are outside its scope. A physical NLL sewing proof must still establish that the prescribed contour continuation has the corresponding vanishing maximal-length contact; the endpoint result itself does not assign or alter that contour.

## Reproduction

Run the script with uv run research/antipodal-amplitude-duality/work/nll-endpoint.py from the repository root.

[nll-endpoint.py](nll-endpoint.py) verifies the exact matrix identity and compares its block formula with the independently implemented NLL word generator through \(k=6\). The [JSON record](nll-endpoint.json) retains the complete endpoint polynomials and their finite parts. The all-order proof is the quotient calculation and binomial cancellation above.

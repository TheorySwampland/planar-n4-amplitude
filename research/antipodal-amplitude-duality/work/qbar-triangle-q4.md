# Weight four triangle reduction

The special single-logarithm integral containing \(16\mathcal Q_3\) can be reduced to a boundary value of known weight-four triangle functions plus integrals with only linear longitudinal letters. This avoids introducing algebraic longitudinal pole positions for this part of the source and supplies a compact interpretation of the direct integration route.

## Triangle differential

Use the triangle roots \(a,b\) of [qbar-triangle-q3.md](qbar-triangle-q3.md), and define

\[
R=\frac{a(1-b)}{b(1-a)},\qquad
W_4(a,b)=\mathcal Q_4^+(a,b)+\mathcal Q_4^+(1-a,1-b).
\]

The function \(\mathcal Q_4^+\) is the even weight-four function defined in [Chavez–Duhr, arXiv:1209.2722v1, equation (86)](https://arxiv.org/html/1209.2722v1#A1.E86). Its parity is appropriate here: both \(\mathcal Q_3\) and \(d\log R\) change sign under \(a\leftrightarrow b\), so their product is even. The odd function \(\mathcal Q_4^-\) appearing at the next order of the one-loop triangle's dimensional expansion is therefore not the direct candidate for this integral.

Constructing the maximal symbol from the published definition gives an 88-word tensor in \(a,b,1-a,1-b,a-b\). Its only Gram-dependent weight-three differential tails are

\[
\begin{aligned}
\bigl[\mathcal S_4(\mathcal Q_4^+)\bigr]^a
&=-8\mathcal S_3(\mathcal Q_3)+U_a,\\
\bigl[\mathcal S_4(\mathcal Q_4^+)\bigr]^b
&=+8\mathcal S_3(\mathcal Q_3)+U_b,
\end{aligned}
\]

where \(U_a,U_b\) each contain 56 words and have no \(a-b\) letter. The other three last-entry tails vanish in this normalization. These are exact symbol identities from [qbar-triangle-q4.py](qbar-triangle-q4.py), rather than assumptions about a function basis.

The same calculation gives \(\mathcal S_3(\mathcal Q_3(1-a,1-b))=-\mathcal S_3(\mathcal Q_3(a,b))\). Combining the two reflected weight-four functions therefore yields

\[
\boxed{dW_4\ \widehat{=}\ -8\mathcal Q_3\,d\log R+\Omega.}
\tag{1}
\]

The hat denotes maximal-symbol data. Every weight-three coefficient of the one-form \(\Omega\) has alphabet \(a,b,1-a,1-b\), with no Gram letter in any slot. The complete residual tensor is obtained algebraically by adding \(8\mathcal S_3(\mathcal Q_3)\otimes[R]\) to \(\mathcal S_4(W_4)\). Thus the removal of Gram letters holds in all slots, not only in the final entry.

## Integral reduction

Along the longitudinal curve, equation (1) gives

\[
16\int_{x_-}^{x_+}\mathcal Q_3\,d_x\log R
\ \widehat{=}\
-2\bigl[W_4(x_+)-W_4(x_-)\bigr]+2\int_{x_-}^{x_+}\Omega_x.
\tag{2}
\]

The boundary evaluation in (2) may contain the Gram polynomial as a rational symbol letter evaluated at an endpoint. It introduces no integration over an algebraic pole. All kernels in the residual integral are logarithmic and linear:

\[
\begin{aligned}
d_x\log a&=\frac{dx}{x+1},\\
d_x\log b&=\left(\frac1{x-uw/v}-\frac1x\right)dx,\\
d_x\log(1-a)&=\frac{dx}{x-w/v},\\
d_x\log(1-b)&=\left(\frac1{x+u}-\frac1x\right)dx.
\end{aligned}
\]

The root letters themselves are rational functions of the same linear factors and external simplex letters. Therefore the existing [linear-letter integration engine](qbar-linear-integration.md) applies to every residual term. The source's overall factor \(1/(vw)\) remains outside (2), as does the \(\log\epsilon\) multiplying this weight-three source coefficient.

Use one common finite endpoint prescription, for example \(x_-=uw/v+\delta\), \(x_+=w/v-\delta\), throughout. Equation (2) is a finite-endpoint symbol identity. It does not interchange the transverse residue with the longitudinal endpoint limit, and it does not fix positive-weight constants or branch completions of the original physical source.

## Data and reproduction

[qbar-triangle-q4.json](qbar-triangle-q4.json) records:

* The 88-word symbol of \(\mathcal Q_4^+\) and its \(\mathcal Q_3\) tail coefficients.
* The complete symbol of \(W_4\), including its 3018-word image in the existing 21-letter source factor basis.
* The four Gram-free tails of \(\Omega\) in that same basis, with 471, 459, 471, and 459 words.
* The four rational longitudinal kernels displayed above.

All rational coefficient strings are already normalized. The word indices in `w4_old_symbol` and `omega_old_tail` refer to `old_alphabet`; no additional factor of eight should be inserted.

```sh
uv run research/antipodal-amplitude-duality/work/qbar-triangle-q4.py
```

The script uses the GPL total-differential rule, log shuffles, and ordinary classical-polylogarithm symbols. Identically coincident GPL entries are handled by taking the two logarithmic differences separately, allowing their equal-point terms to cancel. It checks the even parity of \(\mathcal Q_4^+\), the reflected \(\mathcal Q_3\) identity, and exact Gram removal for (1). It does not perform the longitudinal integral itself.

## Middle even coefficient

The exact [cyclic and reflection relation](qbar-cyclic-relation.md) reduces the independent even/first-triangle data further. A small trial representation of the second even conic component using \(\mathcal P_3(a,b)\), \(\mathcal P_3(1-a,1-b)\), and \(T_2\) times the three root-odd logarithms

\[
\log(a/b),\qquad \log[(1-a)/(1-b)],\qquad
\log[x^2v/(uw)]
\]

does not suffice: its conic-projection matrix has rank five, rising to six after the target is appended. The bounded failed fit is retained in [qbar-even2-triangle.py](qbar-even2-triangle.py) and [qbar-even2-triangle.json](qbar-even2-triangle.json). This excludes that particular five-function ansatz, not a more general triangle representation.

A direct alternative remains simple. The only nonlinear longitudinal letter of the original second even coefficient is

\[
Q_1=vx^2+v(1+u)x-uw,
\]

whose discriminant is \(D=v(1-u)[v(1-u)+4u]\). The external parametrization

\[
v=\frac{4ur^2}{(1-u)(1-r^2)},\qquad
w=1-u-v
\]

gives \(\sqrt D=4ur/(1-r^2)\) and rational roots

\[
x_\pm=-\frac{1+u}{2}\pm\frac{1-u}{2r}.
\]

For the positive simplex, \(r^2=v(1-u)/[v(1-u)+4u]\) fixes the positive branch. This converts the even integral to a linear-letter problem over a rational external cover. The integration and exact descent back to the physical letter field have now been carried out in [qbar-single-log-complete.md](qbar-single-log-complete.md), yielding complete bulk single-logarithm cancellation. No all-loop assertion follows from this finite-order calculation.

# Finite source Gram decomposition

The regulator-free weight-four source has a small, exact Gram-dependent differential block. Every Gram-dependent weight-three differential tail is a rational multiple of the same known \(\mathcal Q_3\). Subtracting explicit \(\mathcal Q_4^-\) and \(\mathcal Q_3\log\) terms confines all remaining Gram dependence to the final symbol entry. This isolates known triangle functions and products without splitting a nonintegrable subset of words.

The result does not complete the finite weight-five source integral. It identifies the remaining mixed weight-four content and a nonclassical obstruction to removing it using only products and classical polylogarithms.

## Convention

Use the fixed-edge leading source and transverse-regulator convention of [qbar-source-assembly.md](qbar-source-assembly.md). In this note \(E_i\) and \(T_i\) mean the regulator-free coefficients \(E_{i,0}\) and \(T_{i,0}\), of weight four. Their normalization is the original tensor coefficient divided by eight.

Let

\[
a=\frac{v(x+1)}{1-u},\qquad
b=\frac{vx-uw}{(1-u)x},\qquad
g=vx^2+uw,
\]

and define

\[
R=\frac{a(1-b)}{b(1-a)},\qquad
\rho=\frac{x^2v}{uw}.
\]

The letter \([g]\) is the same multiplicative class as factor 12 of the existing factor basis, up to a constant sign. It differs from \([a-b]\) by the Gram-free letters \([1-u]+[x]\). All equations below are maximal-symbol identities; no function-level constant completion is selected.

## Differential block

In each even source coefficient, \([g]\) occurs only in the third, or penultimate, slot. The complete Gram-dependent parts of the differential are

\[
\begin{aligned}
dE_1\big|_{\mathrm{Gram}}&\widehat{=}-8\mathcal Q_3\,d\log(R\rho),\\
dE_2\big|_{\mathrm{Gram}}&\widehat{=}8\mathcal Q_3\,d\log\frac{\rho b(1-b)}{a(1-a)},\\
dE_4\big|_{\mathrm{Gram}}&\widehat{=}8\mathcal Q_3\,d\log\frac\rho R.
\end{aligned}
\tag{1}
\]

The restriction means that the coefficient symbols containing \([g]\) are retained; it is not a claim that the isolated one-form is an integrable complete differential. The first triangle coefficient has no Gram letter. The exact identity \(E_2+E_3+T_1=0\) then determines the opposite Gram block for \(E_3\).

The second triangle has a Gram letter in both the third and fourth slots. Its final-Gram differential tail has a Gram-dependent component \(64\mathcal Q_3\). All its other Gram-dependent differential tails are again proportional to \(\mathcal Q_3\); their exact coefficients are saved in [qbar-finite-gram.json](qbar-finite-gram.json).

## Integrable normal form

The known triangle function \(\mathcal Q_4^-\) is constructed from [Chavez–Duhr, arXiv:1209.2722v1, equation (87)](https://arxiv.org/html/1209.2722v1#A1.E87). Its symbol has 280 words and odd parity under \(a\leftrightarrow b\). Its final-Gram tail contains \(2\mathcal Q_3\), with a Gram-free remainder. These facts fix the coefficient 32 in

\[
\boxed{
T_2\widehat{=}32\mathcal Q_4^-(a,b)+\mathcal Q_3(a,b)L_T+H_T,
}
\tag{2}
\]

where

\[
L_T=8\log\frac wu-24\log[ab(1-a)(1-b)]
=8\log\frac wu-24\log\frac{vw\tau}{(1+\tau)^2}.
\]

For the even coefficients define

\[
L_1=-8\log(R\rho),\qquad
L_2=8\log\frac{\rho b(1-b)}{a(1-a)},\qquad
L_4=8\log\frac\rho R.
\]

Then the exact integrable decompositions are

\[
E_i\widehat{=}\mathcal Q_3(a,b)L_i+H_i,
\qquad i=1,2,4.
\tag{3}
\]

In every \(H_i\) and \(H_T\), the Gram letter occurs **only in the final slot**. Unlike the projections in (1), each \(H\) is an integrable symbol: it is the difference of the physical source coefficient and symbols of explicit MPL functions and products.

Let the pure one-loop triangle numerator be

\[
\Theta_2=2\operatorname{Li}_2(a)-2\operatorname{Li}_2(b)
+\log(ab)\log\frac{1-a}{1-b}.
\]

Since \(\mathcal Q_3^g=\Theta_2/2\) at symbol level and the original even coefficients have no final Gram entry, their residual last-Gram tails simplify further:

\[
H_i^g\widehat{=}-\frac12\Theta_2 L_i.
\tag{4}
\]

They use only the six external simplex factors and linear longitudinal factors. The remaining tail \(H_T^g\) is a Gram-free weight-three tensor that also uses the two unsquared affine \(\tau\)-letters identified in [qbar-finite-even.md](qbar-finite-even.md).

| Component | Original words | \(\mathcal Q_4^-\) coefficient | Residual \(H\) words | Final-Gram tail words |
| --- | ---: | ---: | ---: | ---: |
| \(E_1\) | 11571 | 0 | 12607 | 420 |
| \(E_2\) | 6253 | 0 | 8467 | 348 |
| \(E_4\) | 11262 | 0 | 12363 | 422 |
| \(T_1\) | 5409 | 0 | 5409 | 0 |
| \(T_2\) | 10970 | 32 | 11408 | 720 |

The larger residual word count is not a loss of the decomposition: the algebraic Gram dependence has been confined to one terminal slot, with known lower-weight coefficients. This is intended for a coproduct or integration-by-parts calculation, rather than term-count minimization.

## Gram-free even sum

With the previously defined \(W_4=\mathcal Q_4^+(a,b)+\mathcal Q_4^+(1-a,1-b)\), equations (1) and the [weight-four triangle differential](qbar-triangle-q4.md) imply the exact full-tensor relation

\[
S_4^{\mathrm{mix}}=\mathcal S_4(E_1+E_4-2W_4)
\]

has no Gram letter in any slot. It contains 11967 words in the old factor basis and 4372 after the invertible extended \(\tau\)-letter transformation. Of the latter, 1592 still contain the independent conic directions \(x+u,vx-w,vx-uw\). Thus this complete integrable sum does not itself descend to the rational \(\tau\) alphabet.

The [cobracket calculation](qbar-finite-cobracket.md) gives a sharper reason not to seek only classical functions and products: its nonzero conic \(\delta_{2,2}\) component cannot be removed by those operations. Additional mixed nonclassical functions or direct integration remain necessary for this per-function representation. A cyclic-common contribution can still drop from the physical summed differential; the present statement does not perform that gauge projection.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/qbar-finite-gram.py
```

The script builds \(\mathcal Q_4^-\) from its defining MPL expression, checks its odd parity, isolates the common \(\mathcal Q_3\) tails, and reconstructs every original finite coefficient exactly from (2)–(3). It writes all normalized rational coefficients and the complete residual tensors to the adjacent JSON. It uses the independently supplied finite coefficient data and does not assume the all-loop amplitude–form-factor identity.

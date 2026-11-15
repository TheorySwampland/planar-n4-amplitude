# Two-loop Taylor-jet exploration

## Result

No negative signed derivative was found in this finite scan. At 15 point/pair configurations, every bivariate Taylor coefficient of the prescribed \(\mathcal E^{(2)}\) through total degree 20 was strictly positive. This covers 3,465 coefficients: 15 function values, 600 pure-derivative coefficients, and 2,850 coefficients with both derivative orders positive. Symmetry-related configurations overlap; these are configuration counts, not counts of mathematically distinct inequalities. No zero coefficient was observed.

A separate six-configuration scan of \(h_2=[a^2]\log\mathcal E\) through total degree 12 also found all 546 coefficients strictly positive: six values, 144 pure-derivative coefficients, and 396 mixed coefficients. This leaves the stronger sufficient route based on signed logarithm coefficients viable at the sampled order; it does not establish that route.

The calculations use arbitrary-precision arithmetic, not interval enclosures. They are exploratory evidence for finitely many derivatives at finitely many points, and prove neither complete monotonicity at two loops nor the all-loop proposition.

## Formula

The implementation uses [Goncharov–Spradlin–Vergu–Volovich, arXiv:1006.5703v2, equations (2)–(6)](https://arxiv.org/html/1006.5703v2#S2), with the remainder convention fixed in the problem statement. Write

\[
S_2=\sum_{x\in\{u,v,w\}}\operatorname{Li}_2(1-1/x)=-Y.
\]

The problem's normalization gives

\[
\mathcal E^{(2)}=R_6^{(2)}-\frac{\zeta_2}{2}S_2+\frac18S_2^2,
\qquad
h_2=\mathcal E^{(2)}-\frac18S_2^2.
\]

The \(S_2^2\) term cancels the explicit quadratic term in the GSVV remainder formula when computing \(\mathcal E^{(2)}\).

On the target domain \(P\), both \(x^+\) and \(x^-\), and all \(x_i^\pm\), are negative real. The implementation uses real principal polylogarithms at negative arguments and real logarithms of positive products. The simplification

\[
J=\tfrac12\log(x^-/x^+)
\]

is valid on this domain, as specified immediately after equation (6) in the source. The numerically stable computation \(x^+=1/(uvw x^-)\) avoids subtraction of nearly equal quantities. The code rejects points outside \(P\).

## Method

[two_loop_scan.py](two_loop_scan.py) implements bivariate Taylor jets with total-degree truncation. It substitutes

\[
u=u_0(1-s),\qquad v=v_0(1-t),\qquad w=w_0.
\]

Thus the coefficient at \((i,j)\) equals

\[
[s^it^j]\mathcal E^{(2)}(u_0(1-s),v_0(1-t),w_0)
=\frac{(-1)^{i+j}u_0^iv_0^j}{i!j!}
\partial_u^i\partial_v^j\mathcal E^{(2)}(u_0,v_0,w_0).
\]

The positive factor preserves the requested sign. Permuting the point changes which unordered pair is differentiated in a physically equivalent configuration.

Multiplication, reciprocal, and square root use formal series recurrences. For the Euler operator \(D=s\partial_s+t\partial_t\), logarithms and polylogarithms use

\[
D\log f=(Df)/f,
\qquad
D\operatorname{Li}_n(f)=\operatorname{Li}_{n-1}(f)(Df)/f.
\]

The inverse Euler operator divides each positive-total-degree coefficient by its degree. Constant terms come from `mpmath`; no finite-difference differentiation is used. Large internal cancellations near \(\Delta=0\) remain a precision limitation even though the true remainder is smooth there.

## Coverage

The main scan uses 160 decimal digits and total degree 20, with pair `(0, 1)` for every stored point:

| Point \((u,v,w)\) | Minimum coefficient degree | Minimum coefficient, approximately |
| --- | --- | --- |
| \((0.1,0.1,0.1)\) | \((10,10)\) | 0.0694628 |
| \((0.249,0.249,0.249)\) | \((10,10)\) | 0.0477015 |
| \((0.001,0.001,0.001)\) | \((10,10)\) | 0.241111 |
| \((0.001,0.1,0.7)\) | \((11,9)\) | 0.125872 |
| \((0.001,0.7,0.1)\) | \((11,9)\) | 0.0820358 |
| \((0.1,0.7,0.001)\) | \((10,10)\) | 0.0472025 |
| \((0.8,0.01,0.01)\) | \((9,11)\) | 0.0625852 |
| \((0.01,0.01,0.8)\) | \((10,10)\) | 0.138740 |
| \((0.95,0.0001,0.0001)\) | \((9,11)\) | 0.0945338 |
| \((0.0001,0.0001,0.95)\) | \((10,10)\) | 0.362490 |
| \((0.4,0.2,0.01)\) | \((10,10)\) | 0.0467926 |
| \((0.2,0.01,0.4)\) | \((9,11)\) | 0.0847146 |
| \((0.4,0.01,0.2)\) | \((9,11)\) | 0.0729470 |
| \((0.0001,0.4,0.4)\) | \((11,9)\) | 0.114838 |
| \((0.4,0.4,0.0001)\) | \((10,10)\) | 0.0416682 |

The full coefficient output is [two-loop-scan-order20.json](two-loop-scan-order20.json). The values include

\[
\mathcal E^{(2)}(0.1,0.1,0.1)
=33.13070024644996010188146877388579147911.
\]

The logarithm scan uses 120 decimal digits, total degree 12, and the same differentiated pair at points \((0.1,0.1,0.1)\), \((0.249,0.249,0.249)\), \((0.001,0.1,0.7)\), \((0.1,0.7,0.001)\), \((0.95,0.0001,0.0001)\), and \((0.0001,0.0001,0.95)\). Its full output is [two-loop-scan-log.json](two-loop-scan-log.json), including both \(h_2\) and \(\mathcal E^{(2)}\) coefficients.

Two collinear-approach evaluations support the expected remainder normalization and branch choice: \(R_6^{(2)}(0.3,0.699999,10^{-14})\simeq3.20312\times10^{-5}\) and \(R_6^{(2)}(0.3,0.69999999,10^{-18})\simeq4.07185\times10^{-7}\). These checks do not certify the implementation. Their output is [two-loop-scan-collinear.json](two-loop-scan-collinear.json). An initial degree-eight pilot is retained in [two-loop-scan-initial.json](two-loop-scan-initial.json); its overlapping coefficients are excluded from the main counts.

## Reproduction

From the repository root, reproduce the main scan with:

```sh
uv run research/six-point-complete-monotonicity/work/two_loop_scan.py \
    --order 20 --digits 160 \
    --point 0.1 0.1 0.1 --point 0.249 0.249 0.249 \
    --point 0.001 0.001 0.001 \
    --point 0.001 0.1 0.7 --point 0.001 0.7 0.1 --point 0.1 0.7 0.001 \
    --point 0.8 0.01 0.01 --point 0.01 0.01 0.8 \
    --point 0.95 0.0001 0.0001 --point 0.0001 0.0001 0.95 \
    --point 0.4 0.2 0.01 --point 0.2 0.01 0.4 --point 0.4 0.01 0.2 \
    --point 0.0001 0.4 0.4 --point 0.4 0.4 0.0001 \
    --output /tmp/two-loop-scan-order20.json
```

Reproduce the logarithm scan with:

```sh
uv run research/six-point-complete-monotonicity/work/two_loop_scan.py \
    --order 12 --digits 120 \
    --point 0.1 0.1 0.1 --point 0.249 0.249 0.249 \
    --point 0.001 0.1 0.7 --point 0.1 0.7 0.001 \
    --point 0.95 0.0001 0.0001 --point 0.0001 0.0001 0.95 \
    --output /tmp/two-loop-scan-log.json
```

The main scan predates adding \(h_2\) fields to the output schema. A rerun adds those fields while preserving the \(\mathcal E^{(2)}\) computation; elapsed-time fields naturally differ. The script declares its `mpmath` dependency for `uv run`.

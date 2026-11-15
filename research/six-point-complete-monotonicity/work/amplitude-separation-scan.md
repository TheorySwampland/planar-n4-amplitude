# Three-loop separation diagnostic

## Result

For the exact separation

\[
F=\mathcal E^{(3)}_{uvw}=\mathcal I_\eta-C_{\rm eff},
\]

all signed Taylor coefficients through total derivative order three of both \(\mathcal I_\eta\) and \(-C_{\rm eff}\) are positive at the three requested existing points. Each function has 20 tested coefficients per point, including its value: 60 coefficients for each function and 120 in total. No zero or negative coefficient was observed. The complete component data are in [scan.json](amplitude-separation-scan/scan.json).

| Point | \(-C_{\rm eff}\), approximately | \(\mathcal I_\eta\), approximately | \(F\), approximately |
| --- | --- | --- | --- |
| \((0.1,0.1,0.1)\) | 3972.7873 | 1945.1176 | 5917.9049 |
| \((0.24,0.24,0.24)\) | 155.85942 | 170.16546 | 326.02488 |
| \((0.8,0.1,0.005)\) | 12610.183 | 18051.741 | 30661.924 |

The smallest sampled coefficients of \(-C_{\rm eff}\) at the three points are their respective values. For \(\mathcal I_\eta\), the minima are approximately 748.771 at degree \((1,1,1)\) for the first point, 72.6028 at \((1,1,1)\) for the second, and 5144.86 at \((2,1,0)\) for the asymmetric point.

This bounded test finds no falsifying sign for the proposed separate-CM strategy. The positive finite sample does not prove that strategy. These functions are auxiliary pieces of the exact amplitude derivative; failure of a separate-piece assertion would not itself refute the requested amplitude conjecture.

## Exact input

The formulas are those of [amplitude-kernel.md](amplitude-kernel.md), including every boundary and rational counterterm:

\[
C_{\rm eff}=C+C_{\rm b}+C_{\rm R},
\qquad
C_{\rm R}=\frac1{16uvw}\sum_{\rm cyc}
\left[u(1-u)G_u+v(1-v)G_v-(u+v)G\right],
\]

\[
G=I_W+\frac{3N}{1-u-v},
\qquad
N=A_4(u)+A_4(v)-\frac{\log^4(u/v)}{24}
-\frac{\zeta_2\log^2(u/v)}2-\frac74\zeta_4.
\]

The author-basis jets give \(K_u=G_{3,1}-G_{3,3}+4G_{3,4}\) and its cyclic copies, together with \(\Phi_6=G_{3,13}/\sqrt\Delta\), to form \(C\). The amplitude contribution \(F\) is reused from the [existing exact index-shift extraction](counterterm-scan.md). No new full-amplitude transport or point scan was performed for the separation test.

[scan.py](amplitude-separation-scan/scan.py) constructs the analytic pieces with 70-digit arithmetic. It uses jets through degree four internally because \(C_{\rm R}\) contains one derivative of \(G\), and records only the valid resulting degrees through three. The relation \(\mathcal I_\eta=F+C_{\rm eff}\) supplies the remaining integral's jet without a separate two-parameter integration of its differentiated signed density.

## Positive bivariate moment

The only new quadrature evaluates

\[
I_W(u,v)=\int_0^\infty\!\int_0^\infty
\frac{W(A,B)\,dA\,dB}
{(A+B+AB)(1+uA)(1+vB)},
\]

\[
\begin{aligned}
W(A,B)={}&\log(1+A)\log(1+B)+\zeta_2
-\operatorname{Li}_2\!\left(\frac1{1+A}\right)
-\operatorname{Li}_2\!\left(\frac1{1+B}\right)\\
&+\operatorname{Li}_2\!\left(\frac1{(1+A)(1+B)}\right).
\end{aligned}
\]

The signed, factorial-normalized Taylor coefficient is directly the positive moment

\[
\frac{(-1)^{i+j}u^iv^j}{i!j!}\partial_u^i\partial_v^jI_W
=\int\frac{W\,dA\,dB}{(A+B+AB)(1+uA)(1+vB)}
\left(\frac{uA}{1+uA}\right)^i
\left(\frac{vB}{1+vB}\right)^j.
\]

Derivatives are taken at fixed \(A,B\) before the evaluation substitution \(A=e^r/u\), \(B=e^s/v\). This order is essential: the factors displayed above already include the factorial convention, so no extra factorial is inserted.

[iw_moment.py](amplitude-separation-scan/iw_moment.py) uses 240 Gauss–Legendre nodes per axis on \((r,s)\in[-35,35]^2\), with IEEE binary64 arithmetic. The implementation cancels the explicit \(\zeta_2\) terms analytically to reduce loss of precision when \(A,B\) are small. It does not clip negative density samples; diagnostic counts and weighted contributions are retained in the output. Moments are computed only through degree four, sufficient for the requested low-order separation test.

## Univariate boundary term

The \(\Phi_6(1,1,x)\) term in \(C_{\rm b}\) is evaluated through classical polylogarithms. Define

\[
B(x)=\zeta_3+\frac12\log^2x\log(1-x)
+\log x\operatorname{Li}_2(x)-\operatorname{Li}_3(x).
\]

Its derivative and endpoint value give \(B(x)=H_{011}(1-x)\). Using \(H_{101}=H_1\operatorname{Li}_2-2H_{011}\) yields

\[
\Phi_6(1,1,x)
=\frac{-2\zeta_2\log x+\log x\operatorname{Li}_2(1-x)+2B(x)}{1-x}.
\]

Thus this part and the functions \(A_4(x)=-\operatorname{Li}_4(1-1/x)\) use analytic Taylor recurrences rather than nested numerical differentiation or new amplitude continuation.

## Accuracy and limitation

The analytic terms use arbitrary precision, while \(I_W\) uses finite-domain, finite-node floating-point quadrature. Neither omitted tails nor quadrature and roundoff errors are rigorously enclosed. Long decimal strings in the output reflect arithmetic rendering, not certified numerical accuracy. The \((0.1,0.1,0.1)\) value agrees with the earlier bounded quadrature in the kernel note, but this agreement is not an error certificate.

No negative coefficient was found, so no targeted precision repeat was triggered. The result is exploratory support for separate complete monotonicity at the sampled orders and points. It does not settle the infinite-derivative assertions or the all-loop amplitude problem.

## Separate cube diagnostic

A secondary question asked whether \(\mathcal E^{(3)}_{uvw}\) can already fail near \((1,1,1)\), which would obstruct a proposed cube-wide nonzero-derivative argument. One short imaginary-parameter continuation and a degree-three jet give

\[
\mathcal E^{(3)}_{uvw}(0.9,0.9,0.9)
=4.5605203270939456139365597096257694191935\ldots>0.
\]

This point is outside both \(P\) and the simplex \(S\). Only the requested triple derivative was tested; no CM assertion for the full amplitude on the cube follows. In fact \(\mathcal E^{(3)}\) itself is positive there, so the loop-signed value is negative.

[cube_triple.py](amplitude-separation-scan/cube_triple.py) and [cube-triple.json](amplitude-separation-scan/cube-triple.json) record the separate diagnostic. It used one local Taylor segment, 90 decimal digits, and transport order 80, taking approximately 1.55 seconds. The imaginary residual of the triple derivative is approximately \(1.89\times10^{-88}\). This is also numerical evidence without a certified enclosure; it is not included in the separation-scan counts above.

## Reproduction

From the repository root:

```sh
uv run research/six-point-complete-monotonicity/work/amplitude-separation-scan/scan.py
```

The three prescribed existing points, derivative order three, and quadrature parameters above are the defaults. The separate cube diagnostic is reproduced by:

```sh
uv run research/six-point-complete-monotonicity/work/amplitude-separation-scan/cube_triple.py
```

The scripts declare their `mpmath`, NumPy, and SciPy dependencies for `uv run`. All previous source, transport, and scan artifacts remain unchanged.

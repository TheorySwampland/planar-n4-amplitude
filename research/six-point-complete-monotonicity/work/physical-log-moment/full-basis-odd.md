# Odd lower-basis adapter

Research date: 2026-11-15. [full-basis-odd.py](full-basis-odd.py) imports the remaining appendix odd weight-five primitives: the fully symmetric function \(G_{\rm app}\) and the three orientations of \(K_1\). It exposes their exact first coproducts and period-complete signatures using the fixed normalization adapter's `Function` class. The new imports pass exact top-coproduct integrability, permutation, weight, parity, and boundary checks. No weight-six signatures or weighted-moment fit are constructed here.

## Source and convention

The primary definition is appendix B of [arXiv:1308.2276v2](https://arxiv.org/abs/1308.2276), retained as [R63.tex](source/1308.2276v2/README.md). The established [normalization bridge](full-basis-normalization.md) is reused without modification.

Both imported families have weight five and odd parity. Their values at \((1,1,1)\) are zero. The appendix \(G_{\rm app}\) is fully symmetric; \(K_1(u,v,w)=K_1(w,v,u)\), so its three cyclic orientations suffice. The symbol \(G_{\rm app}\) is distinct from the supplied basis notation \(G[w,n]\).

The lower functions use

\[
\Phi=\widetilde\Phi_6=G[3,13],\qquad
H_{n_1,\ldots,n_k}^u=H_{n_1,\ldots,n_k}(1-u).
\]

In particular \(H_1^u=-\log u\). All \(F_1\) cofunctions and every period term are inherited from the fixed `full-basis-normalization` module, including its explicit \(2\zeta_3\) terms. There is no arbitrary addition of \(\zeta_2\Phi\) to either imported weight-five function.

For \(G_{\rm app}\), all six rational final entries vanish. Its independent odd-letter cofunction is transcribed exactly as

\[
\begin{aligned}
G_{\rm app}^{y_u}={}&-2\left(H_{3,1}^u+H_{3,1}^v+H_{3,1}^w
-\log w\,H_{2,1}^v-\log v\,H_{2,1}^w\right)\\
&+\frac12\left(H_2^u+H_2^v+H_2^w+\log v\log w\right)^2
-\frac12\log^2v\log^2w-4\zeta_4,
\end{aligned}
\]

with the other two obtained cyclically. The \(K_1\) rational cofunctions are

\[
K_1^u=-F_1(w,u,v)+\log w\,\Phi,\qquad
K_1^{1-u}=-K_1^u,
\]

\[
K_1^w=-F_1(u,v,w)+\log u\,\Phi,\qquad
K_1^{1-w}=-K_1^w,
\qquad K_1^v=K_1^{1-v}=0.
\]

Its three even cofunctions \(K_1^{y_i}\) are the complete appendix formulas, transcribed in `K1_entries`. The code and JSON retain their HPL products, \(\zeta_2\), \(\zeta_3\log\), and \(\zeta_4\) terms. As normalization checks,

\[
G_{\rm app}^{y_i}(1,1,1)=-4\zeta_4,
\qquad K_1^{y_i}(1,1,1)=6\zeta_4
\quad(i=u,v,w).
\]

## Shared Python interface

The adapter first reuses `sys.modules["full_basis_normalization"]` if present. Otherwise it loads the fixed bridge under precisely that key. It exports this module as `norm`; consequently all cofunctions have the same `norm.Function` class as the other full-basis adapters.

| Callable | Result |
| --- | --- |
| `G_app()` | Full weight-five `Function` for the symmetric appendix function |
| `G_app_entries()` | Dictionary of all nine first cofunctions |
| `K1(a,b,c)` | Full weight-five `Function`, with arguments a permutation of `0,1,2` |
| `K1_entries(a,b,c)` | Dictionary of all nine first cofunctions in that orientation |
| `cofunctions(function)` | The same first-entry extraction from any compatible signature |
| `permute(function, permutation)` | Exact argument permutation by relabelling coproduct letters |

The indices `0,1,2` mean \(u,v,w\). Thus `K1(0,1,2)`, `K1(1,2,0)`, and `K1(2,0,1)` are the three independent orientations. The aliases `G_app_coproduct` and `K1_coproduct` are also available. `F1`, `H1`, `J1`, `H`, `phi`, `log`, and the period functions are re-exported from `norm` for convenience.

A `Function` stores its exact signature in `.signature`. Keys are `(word, period_powers)` and values are `Fraction`. The first letter of `word` is the first extracted final coproduct entry; the remaining word follows by recursive extraction. Period powers are ordered as \((\zeta_2,\zeta_3,\zeta_5)\), with \(\zeta_4=2\zeta_2^2/5\) reduced exactly. The empty word records a boundary period. The new odd functions have no empty-word contribution.

The cofunction dictionaries include explicit zero `Function` entries in the order

\[
(u,v,w,1-u,1-v,1-w,y_u,y_v,y_w).
\]

This avoids special handling of missing keys in a product-rule operator. Cached function and cofunction objects should be treated as immutable; callers assembling a residual can copy `.signature` before modifying it.

## Machine-readable record

[full-basis-odd.json](full-basis-odd.json) contains four records: \(G_{\rm app}\) and the three cyclic \(K_1\) orientations. Each record supplies its weight, parity, arguments, zero boundary value, full signature, and all nine cofunction signatures. Rational coefficients are strings. The signatures have respectively 126, 719, 719, and 719 nonzero terms; their maximal weight is five.

The file also records the exact source hashes, the shared normalization-module key, letter and period order, and the results of the new-adapter checks. It is sufficient to reconstruct every imported first coproduct without parsing the source TeX or loading a higher-weight basis.

## Validation scope

The checks are limited to the newly transcribed functions:

* Every signature term has total weight five and odd parity, and the boundary term is zero.
* The \(y_i\)-cofunction constants equal the source values \(-4\zeta_4\) and \(6\zeta_4\).
* All six argument permutations preserve \(G_{\rm app}\), and transform \(K_1\) covariantly. The first–third exchange symmetry holds exactly.
* The top adjacent coproduct satisfies integrability as an exact rational identity in \(u,v,w\). Lower cofunctions reuse the established HPL and normalization definitions.

For the last test, the code forms the antisymmetric adjacent-letter tensor and contracts it with the exact \(d\log a\wedge d\log b\) forms. Multiplication by a common nonzero rational denominator clears poles. If the remaining weight-three cofunction is odd, the relevant factor is \(r^2=\Delta\); if it is even, the single factor \(r\) cancels. Every resulting polynomial coefficient vanishes. This includes period-decorated words and is not a numerical-point test.

These checks confirm that the new transcription defines the stated integrable, normalized lower functions. They do not rerun the old normalization bridge or solve any weighted first-moment equation.

## Reproduction

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/physical-log-moment/full-basis-odd.py
```

Only the three new adapter files are written. The mature normalization bridge, previous 80-slot product construction, and primary source data remain fixed.

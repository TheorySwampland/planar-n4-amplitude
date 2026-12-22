# Complete named even weight-five import

Research date: 2026-11-15. [full-basis-even.py](full-basis-even.py) implements the complete named even weight-five sector used by the primary $A$ and $B$ coproducts: all six orientations each of $M_1$ and $Q_{\mathrm{ep}}$, together with the symmetric functions $N$ and $O$. The implementation retains exact period-valued coproduct words and the source boundary values. All fourteen functions pass the 26 primary integrability relations exactly, and the source alternating relation between $M_1$ and $Q_{\mathrm{ep}}$ also has zero residual with its lower-product terms retained.

This module and its JSON intentionally retain the **literal primary transcription**. The later [period correction certificate](full-basis-period.md) shows that the higher-weight ancillary import requires adding $9\zeta_4/16$ to $Q_{\mathrm{ep}}^v$ and subtracting it from $Q_{\mathrm{ep}}^{1-v}$, with the corresponding argument permutations. That correction is implemented in the new full adapter, not in these literal exports. Internal weight-five integrability alone does not distinguish the two conventions; consumers importing the $A/B$ basis should use the corrected adapter described in that certificate.

The import is transcribed from the four corresponding subsections of Appendix B in [R63.tex](source/1308.2276v2/README.md), arXiv:1308.2276v2. It uses the existing [lower normalization API](full-basis-normalization.py) and does not change that file, the primary source, the earlier 80-function system, or any fit result. No weight-six words or differential fit are constructed.

## API and convention

The public function calls are

```python
M1(a, b, c)
Qep(a, b, c)
N()
O()
```

Here `a,b,c` is a permutation of `0,1,2`, corresponding to `u,v,w`. The returned object is the existing normalization module's `Function`, and its exact sparse dictionary is available as `.signature`. A signature key is `(word, period_powers)`, where the word's first letter is the last coproduct entry and the period powers refer to $(\zeta_2,\zeta_3,\zeta_5)$. Rational coefficients are Python `Fraction` objects.

The calls `M1_entries(a,b,c)`, `Qep_entries(a,b,c)`, `N_entries()`, and `O_entries()` return dictionaries of their weight-four coproduct functions. Omitted letters mean zero. The module exposes `norm`, its shared lower normalization module, loaded under the stable Python module name `full_basis_normalization`. A consumer can reuse `norm.Function`, `norm.H`, `norm.omega`, and `norm.F1` directly to keep arithmetic within the same class instance.

The source prescribes boundary value zero at $(1,1,1)$, which this literal signature record assigns formally; for \(Q_{\rm ep}\), the correction just described is required before that prescription is compatible with regularity. The constituent $\Omega^{(2)}$ functions retain their nonzero boundary $-6\zeta_4$, with $\zeta_4=2\zeta_2^2/5$. HPLs have argument $1-u_i$ and compressed positive indices, as in the lower API. The source functions are pure numerators; no factor of $1/\sqrt\Delta$ is inserted in this import.

The serialized [full-basis-even.json](full-basis-even.json) contains all fourteen exact signatures, their term counts, boundary terms, integrability residuals, and source/normalization hashes. Names such as `M1012` mean `M1(0,1,2)`, and `Qep201` means `Qep(2,0,1)`.

## Coproduct structure

For the reference orientation, $M_1$ has only four potentially nonzero entries,

\[
M_1^{1-u},\quad M_1^w,\quad
M_1^{1-v}=-M_1^w,\quad M_1^{y_w}=-F_1(u,v,w).
\]

The two even entries are the source expressions in HPLs, logarithms, periods, and $\Omega^{(2)}$. They are implemented by separating the explicitly antisymmetrized $v\leftrightarrow w$ piece of $M_1^{1-u}$ from its remainder.

The symmetric functions satisfy

\[
N^{1-u_i}=-N^{u_i},\qquad N^{y_i}=0,
\]

and

\[
O^{u_i}=O^{y_i}=0.
\]

Their three cyclic rational entries are obtained from the single primary formulas for $N^u$ and $O^{1-u}$, respectively. The functions themselves require no orientation argument.

For $Q_{\mathrm{ep}}$ the nonzero entries obey

\[
Q_{\mathrm{ep}}^{1-v}=-Q_{\mathrm{ep}}^v,
\qquad Q_{\mathrm{ep}}^{1-w}=-Q_{\mathrm{ep}}^w,
\]

\[
Q_{\mathrm{ep}}^{y_v}=Q_{\mathrm{ep}}^{y_w}
=\frac{F_1(u,v,w)+F_1(v,w,u)-2F_1(w,u,v)
+(\log u-3\log v)\widetilde\Phi_6}{64}.
\]

Its other entries vanish. The long even formulas are transcribed with their numerators multiplied by 256 and 128 before the final exact division. This keeps every transcribed coefficient integral while preserving the primary rational normalization.

## Exact check and lower relation

The signature sizes are small enough to retain the full weight-five data:

| Function | Number of orientations | Signature terms per orientation |
| --- | ---: | ---: |
| $M_1$ | 6 | 277 |
| $Q_{\mathrm{ep}}$ | 6 | 1424 |
| $N$ | 1 | 936 |
| $O$ | 1 | 366 |

For each function, all 26 relations in the primary [IntegrabilityRelations.m](source/1509.08127v1/IntegrabilityRelations.m) vanish as complete period-decorated signatures. In the conventional double-entry notation, $F^{a,b}$ is extracted using signature prefix `(b,a)`. The boundary check finds no empty-word term for any of the fourteen functions. These are checks of this new transcription, not reruns of the older normalization comparisons.

The additional function-level source check is

\[
\sum_{\rm cyclic}
\left[ M_1(u,v,w)-\frac{64}{3}Q_{\mathrm{ep}}(u,v,w)
+2\log u\,\Omega^{(2)}(u,v,w)+E_{\mathrm{rat}}(u,v)
-(u\leftrightarrow v)\right]=0,
\]

where $E_{\mathrm{rat}}$ is transcribed from equation `eq:M1_combo` and its following definition in the same appendix. The full residual is zero, including every period term. This is the required relation when reducing the twelve $M_1/Q_{\mathrm{ep}}$ permutation slots modulo lower products; together with $N,O$, the source counts thirteen even non-HPL irreducibles. It is not a relation obtained by discarding the product correction.

The import and checks run in under one second locally:

```sh
uv run --with sympy python research/six-point-complete-monotonicity/work/physical-log-moment/full-basis-even.py
```

## Alias boundary

This module deliberately exports the primary names `N` and `O`. It does not install `Nt` or `Ot` aliases. Their identification with the heads in the later $A/B/C$ ancillary files remains a hypothesis until the higher-weight integrability or an exact normalization map supports it. The successful checks above establish the imported 2013 functions and their relation; they do not by themselves establish those later naming conventions.

The [dependency inventory](full-basis-inventory.md) now also includes the downloaded even weight-six primary file. That file adds no new named lower function or HPL word beyond the odd weight-six dependency. The present module therefore supplies all named even weight-five calls needed for either $A$ or $B$, with the alias correspondence kept explicit for the next import stage.

# Complete odd weight-six coproduct import

The parser [full-basis-a.wl](full-basis-a.wl) imports the primary [OddHexagonBasisWeight6.m](source/1509.08127v1/OddHexagonBasisWeight6.m) into [full-basis-a.json](full-basis-a.json). It expands the coefficient of each author parameter `a[n]` and applies the orbit choices in [full-basis-inventory.json](full-basis-inventory.json). It does not modify the primary source or resolve the lower-function labels `Nt` and `Ot`.

The result contains 33 functions, 108 distinct atoms, and 12,828 rational polynomial terms across 297 coproduct entries. Ninety-three entries vanish. The source SHA256 is `93ab421806cd7a73a44691e9e7d83a64b5539175967b166cdfd7b2bbcfc5dd80`.

## Orbit and convention

The chosen function list comprises all six permutations of each of (A_1,A_2), the three cyclic permutations of each of (A_3,ldots,A_7,A_{10}), and one copy of each of (A_8,A_9,A_{11}). These are the 33 directions selected by the primary paper's orbit table; this parser does not independently establish their functional independence.

For a function with orientation `(v,w,u)`, the parser simultaneously replaces `u->v,v->w,w->u` in each cofunction and in its final coproduct letter. The same rule applies to `yu,yv,yw`. Thus an original `1-u` entry becomes a `1-v` entry, rather than retaining an unpermuted column label. Every function retains the source boundary condition (A_i(1,1,1)=0).

## Interchange format

The top-level `atom` list uses zero-based IDs. An atom has one of the following forms:

* A named function: `{"kind":"function","head":"F1","arguments":["u","v","w"],...}`.
* An HPL: `{"kind":"HPL","word":[0,0,1],"indices":[3],"variable":"u","argument":"1-u",...}`. Both the binary word and the compressed positive index list are retained.
* A zeta value: `{"kind":"zeta","index":2,...}`.

All atoms also carry `id`, `source`, `weight`, and `parity`. The parser additionally supports a logarithm atom, although the present primary file expresses its logarithms as weight-one HPLs.

Each item in `function` has `name`, `orientation`, `id`, `weight`, `parity`, `boundary_111`, and `coproduct`. The latter maps each of the nine fixed letter strings to a list of polynomial terms. For example, `{"coefficient":"-3/4","factor":[[7,2],[19,1]]}` means (-3a_7^2a_{19}/4), where the (a_i) in this example are the interned atoms, not the author's coefficient parameters. An empty term list means zero.

The literal named-function heads are `Phi6`, `F1`, `Omega2`, `G`, `H1`, `J1`, `K1`, `M1`, `Nt`, `Ot`, and `Qep`. In particular, the import does not replace `Nt` by `N` or `Ot` by `O`. Those identifications require the lower coaction adapter and an exact consistency check.

## Integrability relation

The same JSON contains all 26 equations from the unchanged primary [IntegrabilityRelations.m](source/1509.08127v1/IntegrabilityRelations.m). Each equation is stored under `integrability.equation` as a list `term`, with entries `[rational_coefficient, first_letter, second_letter]`. The zero right-hand side is implicit. For example, its first relation is

\[
F^{1-w,y_u}-F^{1-w,y_v}-F^{y_u,1-w}+F^{y_v,1-w}=0.
\]

The source specifies `F[a,b]=F^{a,b}` without spelling out chronological coproduct composition. The export preserves the source order. Every relation is exactly antisymmetric in its two slots, so reversing all pairs multiplies each equation by (-1) and leaves its vanishing condition unchanged. This gives a direct adapter to either chronological word convention. The coefficient matrix has exact rank 26.

## Validation and scope

The parser checks that every source entry is homogeneous and linear in `a[1]`, …, `a[11]`. It reconstructs each expanded, permuted cofunction from the exported rational polynomial and verifies exact equality. Every nonzero term has total weight five. The six ordinary-letter cofunctions are odd, while the three (y)-letter cofunctions are even, as required for an odd weight-six function.

These are checks of the new source import. No lower-function integrability test, function-space rank calculation, weighted-moment fit, or boundary-constant matching is performed here. In particular, the 26 relations are exported for the next exact lower-coaction check; their validity on the imported (A_i) has not yet been tested by this parser.

Reproduce the import with:

```sh
WolframKernel -script research/six-point-complete-monotonicity/work/physical-log-moment/full-basis-a.wl
```

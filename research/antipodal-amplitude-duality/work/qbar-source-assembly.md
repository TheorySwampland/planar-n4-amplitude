# Source assembly

The independent two-loop NMHV coefficient data, all five relevant collinear prefactors, and their cyclic alphabet conversion have been assembled at leading power in the transverse regulator and fixed longitudinal parameter. The resulting regulator logarithms survive pointwise. Their subsequent integrated cancellation is established at maximal-symbol level in [qbar-leading-integral.md](qbar-leading-integral.md) and [qbar-single-log-complete.md](qbar-single-log-complete.md). The all-loop proposition remains unresolved.

## Scope

This calculation starts from the source and conventions in [qbar-source.md](qbar-source.md). It includes the five terms

\[
K_1^+f_{+,1}^{(2)}+K_2^+f_{+,2}^{(2)}+K_4^+f_{+,4}^{(2)}
+K_{S_1}f_{s,1}^{(2)}+K_{S_2}f_{s,2}^{(2)}.
\]

The three independent odd coefficient tensors vanish in the leading fixed-parameter pullback. All five displayed terms are retained as maximal-symbol coefficient data.

The nonlinear BDS conversion \(k_T(R_4^{(2)}-R_3^{(2)})\) is **not included** in the assembled tensor. Although \(R_4-R_3\) vanishes in the ordinary collinear limit at fixed longitudinal parameter, uniform endpoint control has not been established. The assembly also does not include contributions from shrinking longitudinal endpoint regions. Neither omission has been assumed harmless for the final regulated integral.

## Triangle calculation

The two-cut Grassmann projection in [qbar-triangle.md](qbar-triangle.md) gives

\[
K_{S_1}=-\frac1{\tau w(1-u)},\qquad
K_{S_2}=\frac{\tau(1-v)-u-v}{\tau vw r},
\]

where \(r=(1+\tau)\sqrt{\lambda(zv,(1-z)w,1)}\) and \(z=\tau/(1+\tau)\). These multiply the WXF triangle coefficients directly. The factor \(-2\) multiplying a conventional one-loop triangle integral is part of its one-loop coefficient function and must not be inserted again here. The normalization bridge is documented in the triangle note.

The complete two-root prefactor sum has at most an \(\epsilon^{-2}\) transverse pole, as do the rational prefactors. Thus a stronger pointwise transverse pole does not rescue the nonlinear BDS term in the fixed-\(\tau\) leading residue. Exact finite-regulator traces are retained in [qbar-triangle-result.wl](qbar-triangle-result.wl) for the separate endpoint study.

## Cyclic conversion

[qbar-cyclic-alphabet.wl](qbar-cyclic-alphabet.wl) derives the cyclic letter map before restriction to the chosen collinear edge. Its action is \(u_i\mapsto u_{i+1}\), \(v_i\mapsto v_{i+1}\); each pair of algebraic roots exchanges, while \(\mathrm{tr}_5\mapsto-\mathrm{tr}_5\). Every multiplicative image was checked algebraically modulo the five root equations. Most letters are signed permutations. The active exceptions, written additively for logarithmic letters, are

\[
C[a_{78}]=\frac{[a_{77}]+[a_{88}]+[a_{93}]}2,
\quad
C[a_{88}]=[a_{77}]-[a_{78}]-[a_{86}]+[a_{88}],
\]

\[
C[a_{93}]=[a_{77}]-[a_{86}]+[a_{88}]-2[a_{89}].
\]

The half-integral image was verified after squaring the multiplicative identity, which suffices for logarithmic letters modulo constants. [qbar-cyclic-alphabet.json](qbar-cyclic-alphabet.json) stores the complete map with exact rational exponent strings. It is applied before the fixed-edge normal-cone matrix.

The resulting coefficient pullbacks are in [qbar-symbol-pullback.json](qbar-symbol-pullback.json): `component.even` and `component.triangle` are the first representatives, while `cyclic_component` contains `even2`, `even4`, and `triangle2`. Their finite-parameter letter field is rationalized by the variable \(x\) defined in [collinear-root.md](collinear-root.md).

## Regulator result

Run

```text
uv run research/antipodal-amplitude-duality/work/qbar-source-assembly.py
```

The output [qbar-source-assembly.json](qbar-source-assembly.json) has 20,831 nonzero tensor words: 16,035 contain no regulator letter, 4,424 contain one, and 372 contain two. Coefficients are exact integer vectors in the ordered kernel basis \((K_1^+,K_2^+,K_4^+,K_{S_1},K_{S_2})\), with common denominator eight.

To determine whether these vectors vanish as rational functions, the script multiplies the five \(x\)-kernels by a common polynomial denominator and computes their polynomial-coefficient rank over \(\mathbb Q\). It obtains rank five and records a \(5\times5\) minor of determinant eight. Therefore an integer vector of these five kernels is identically zero only when all five coefficients are zero. This statement is over constant rational coefficients, not over \(\mathbb Q(u,v)\), where proportional kernels can of course be related.

An explicit surviving word is

\[
[\epsilon]\otimes[\epsilon]\otimes[u]\otimes
[v x^2+v(1+u)x-uw],
\]

with coefficient \(-8K_1^+(\tau(x))\,d\tau/dx\). The regulator dependence therefore cannot be removed before the longitudinal integral. This is not a counterexample to the periodic equation: its definition requires cancellation after the regulated integration.

## Logarithmic coefficient

Each input symbol has been decomposed exactly as

\[
F_i(\epsilon)=\sum_{k=0}^2\frac{\log^k\epsilon}{k!}F_{i,k}
\]

at maximal-symbol level. The script extracts \(F_{i,k}\) from trailing-regulator coproducts with all remaining regulator letters removed, then reconstructs every original tensor by shuffle products. Thus this decomposition is verified as an exact tensor identity, rather than inferred from numerical limits.

| Coefficient | \(F_{i,0}\), weight four | \(F_{i,1}\), weight three | \(F_{i,2}\), weight two |
| --- | ---: | ---: | ---: |
| Even 1 | 11,571 | 767 | 49 |
| Even 2 | 6,253 | 446 | 35 |
| Even 4 | 11,262 | 728 | 49 |
| Triangle 1 | 5,409 | 376 | 16 |
| Triangle 2 | 10,970 | 434 | 0 |

The `component_log_coefficient` field of the assembly JSON contains these ready-to-integrate symbols. Their word indices refer to the same basis carried inside that file. Under adequate control of endpoint contributions, the weighted longitudinal integrals of the \(F_{i,2}\) and \(F_{i,1}\) must vanish for a finite transverse residue. They provide smaller first tests than the complete weight-five finite integral.

## Kernel

[qbar-longitudinal-kernel.wl](qbar-longitudinal-kernel.wl) writes exact partial fractions after conic rationalization. All kernels have logarithmic primitives in \(x\); the triangle radical cancels against the Jacobian. Setting \(s=1-u\), the first four are directly

\[
K_1^+d\tau=\frac{-d\log_x\tau+2d\log_x(\tau+u)}{sv},
\quad K_2^+d\tau=-\frac{d\log_x\tau}{vw},
\]

\[
K_4^+d\tau=\frac{-d\log_x\tau+2d\log_x(1+u\tau)}{sw},
\quad K_{S_1}d\tau=-\frac{d\log_x\tau}{sw}.
\]

The second triangle kernel is

\[
K_{S_2}d\tau=\frac1{vw}d\log_x
\frac{(x+1)(x+u)}{(vx-uw)(vx-w)}.
\]

Both regulator-logarithm coefficients have now been integrated with common endpoint prescriptions, and their maximal endpoint symbols vanish. The [full finite weight-five integration](qbar-full-integration.md) also descends exactly to the physical alphabet and matches the independent three-loop differential after cyclic projection. The prefactor sign-convention bridge remains explicit. The separate [BDS endpoint argument](qbar-endpoint-global.md) and [full NMHV endpoint estimate](qbar-nmhv-uniform.md) control the omitted regions under their stated common-cutoff assumptions; they are not consequences of fixed-parameter assembly alone.

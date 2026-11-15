# NMHV endpoint symbol

Date: 2026-11-15. The actual two-loop NMHV source has zero leading regional maximal symbol in all five computed endpoint charts: the negative-regulator left region, the approaching physical pole, the left spurious pole, and the negative-regulator right regions with longitudinal scales \(h^{-1}\) and \(h^{-2}\). The cancellation uses the full downloaded coefficient tensors and the exact regional prefactor measures. It is independent of the already controlled nonlinear BDS conversion.

This removes an unsuppressed local NMHV endpoint symbol as a candidate correction to the finite bulk computation. No finite Ward counterterm is forced at maximal-symbol level by these regions. The calculation does not determine zeta-valued function-level contributions and does not by itself prove a uniform bound covering every endpoint overlap or contour prescription. The convention bridge for the WXF prefactors remains the one stated in [qbar-source.md](qbar-source.md).

The subsequent [uniform analysis](qbar-nmhv-uniform.md) resolves the full alphabet, identifies two deeper spurious-pole scales, and proves their leading source cancellation as well. It supplies a provisional global endpoint estimate under explicit finite-order MPL and common-cutoff assumptions. The five-chart calculation below is one input to that argument.

## Input and convention

The source is [qbar-source-symbol.json](qbar-source-symbol.json), extracted from the independent two-loop NMHV WXF data, together with the checked ambient cyclic map [qbar-cyclic-alphabet.json](qbar-cyclic-alphabet.json). Write \(E_i\), \(G_i\), and \(S_i\) for the regional weight-four symbols of the even coefficients, the three independent supplied odd combinations, and the triangle coefficients. The cyclic map is applied before the regional pullback: \(E_i=C^{i-1}E_1\), \(S_2=CS_1\). All four even tensors and all three odd tensors are computed, even though the exact projected third even and odd prefactors vanish identically at finite regulator.

The common Grassmann projection and \(R_i=O_i\), \(\bar R_i=-B_i\) convention are unchanged. The independent odd combinations are \(G_1=\mathcal S(f_{-,1}+f_{-,4})\), \(G_2=\mathcal S(f_{-,2}-f_{-,4})\), and \(G_3=\mathcal S(f_{-,3}+f_{-,4})\). Triangle WXF coefficients multiply the projected triangle kernels directly, without a further one-loop normalization factor.

Each of the 88 alphabet letters is pulled back with its full leading form \(h^m L(u,v,T)\); the regulator letter is retained in every slot. Thus the identities below include every surviving power of \(\log h\), as well as the regulator-independent leading symbol. No ordinary soft theorem is used.

## Negative left region

Set \(s=1-u\), \(w=1-u-v\), \(A=u+v+vT\), and \(D=1+sT\). For \(\epsilon=-h\), \(\tau=hT\), the exact measures including \(\epsilon^2d\tau/dT\) are

\[
K_1=-\frac{1+T}{DA},\qquad K_2=-\frac1{wA},\qquad K_4=-\frac1{wD},\qquad K_1+K_4=K_2.
\]

They multiply respectively \(E_1+G_1\), \(E_2+G_2+S_2\), and \(E_4+S_1\). The coefficient calculation gives the exact tensor identities

\[
G_1=G_2=G_3=0,\qquad E_1-E_4-S_1=0,\qquad E_2+S_2+E_4+S_1=0.
\]

Therefore the complete leading regional source is zero. Each even and triangle symbol separately is nonzero; the cancellation occurs after their correct prefactor combination.

The root branches are continued analytically from the existing fixed-longitudinal convention. In the order \((r_1,r_2,\Sigma_1,\Sigma_2,\mathrm{tr}_5)\), their leading values are

\[
\left(u+v,s,hw(T+1+u),v,-huw\right).
\]

The left alphabet is first computed at \(\tau=\epsilon t\), then continued by \(\epsilon=-h\), \(t=-T\). The constant signs introduced by this continuation disappear in maximal logarithmic letters; no algebraic-root sign is independently reset.

## Pole region

For the physical chart \(\epsilon=h\), \(\tau=h(u+v)/v+h^2T\), the complete unsuppressed source is

\[
-\frac1{Tvw}\left(E_1+E_2+G_1+G_2+S_2\right).
\]

The same two left tensor identities and vanishing odd tensors hold after this distinct regional pullback, so the coefficient of this physical pole is zero at leading maximal-symbol order. The \(E_4\) and \(S_1\) measures are suppressed by \(h\).

For the spurious chart \(\epsilon=h\), \(\tau=h/s+h^2T\), the unsuppressed source is

\[
\frac{s}{w(s^2T-w)}\left(E_1+G_1-E_4-S_1\right),
\]

and its coefficient also vanishes exactly. The independently pulled component symbols in this chart have no \(T\) letter. The shifted simple pole therefore does not hide an order-one leading NMHV symbol.

## Negative right region

For \(\epsilon=-h\), \(\tau=T/h\), the leading source is

\[
\frac{E_1-G_1}{Tsv}-\frac{E_2+G_2-S_2}{Tvw}+\frac{E_4-S_1}{Tsw}.
\]

The regional pullback yields

\[
G_1=G_2=G_3=0,\qquad E_1-E_2+S_2=0,\qquad E_1-E_4+S_1=0.
\]

All three coefficient combinations are consequently equal, and their common tensor multiplies

\[
\frac1{Tsv}-\frac1{Tvw}+\frac1{Tsw}=\frac{w-s+v}{Tsvw}=0.
\]

The adjacent-channel balancing chart \(\tau=T/h^2\) was computed separately and gives the same two tensor identities. Its individual coefficients differ from those of the \(h^{-1}\) chart.

The analytically continued \(\Sigma_2\) root is \(hv(1/T-u-v)\) in the first chart and \(-hv(u+v)\) in the second. Its first-chart leading collision lies at \(T=1/(u+v)\). This point does not coincide with an enhanced rational measure. Both right spurious prefactor neighborhoods, refined to longitudinal width of order one, have measures of order \(h\); their further simple-pole refinements retain that power when the longitudinal Jacobian is included. These exact prefactor results and the root orientation are documented in [qbar-nmhv-regional-prefactor.md](qbar-nmhv-regional-prefactor.md).

## Check

The nonzero component word counts are:

| Region | \(E_1\) | \(E_2\) | \(E_4\) | \(S_1\) | \(S_2\) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Negative left | 828 | 593 | 793 | 443 | 469 |
| Physical pole | 790 | 623 | 788 | 409 | 450 |
| Left spurious pole | 610 | 557 | 796 | 407 | 536 |
| Negative right, \(h^{-1}\) | 727 | 631 | 651 | 370 | 410 |
| Negative right, \(h^{-2}\) | 727 | 603 | 623 | 366 | 414 |

All three odd tensors have zero words in all five regions. Every required cancellation above is an exact sparse tensor equality over \(\mathbb Q\), with no numerical kinematic sampling. [qbar-nmhv-regional-symbol.json](qbar-nmhv-regional-symbol.json) stores the full component tensors, the zero witnesses, and the per-region `leading_source_zero` result.

Every alphabet file has 88 valid rows. The 124 individual logarithmic arguments have maximal regulator valuations \(3,4,3,3,4\) in the five listed charts; hence roots expanded through fourth order suffice. Their seeds square to the exact leading root polynomials. The 40-letter overlap with the independently computed MHV regional alphabets agrees exactly in both shared left charts, up to constant logarithmic factors. A separate bounded audit checked the source normalization, cyclic composition, odd elimination, and kernel sufficiency without finding a sign error.

## Scope of the finite residue

On compact scaled intervals away from the listed divisors, the zero leading maximal symbols eliminate an order-one regional contribution, including its regulator logarithms. Under the ordinary regular-singular MPL asymptotics, the next power is suppressed by a positive regulator power times logarithms. The right local poles have an additional explicit power suppression from the measure.

To promote this local result to an unconditional global finite-endpoint statement still requires uniform control of the overlaps, refinements near colliding divisors, and the common contour prescription. In the common algebraic-cutoff framework used in [qbar-endpoint-global.md](qbar-endpoint-global.md), these computations provide the missing actual-NMHV leading cancellation needed to omit the displayed regions at maximal-symbol level. They supply no nonzero correction to the bulk symbol and no evidence for a finite Ward counterterm. Zeta-valued terms invisible to the supplied symbols remain outside this conclusion.

## Reproduction

Run the alphabet charts in separate Wolfram processes where indicated, then pull back all coefficients:

```text
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-nmhv-regional-alphabet.wl
QBAR_NMHV_REGION=spurious WolframKernel -script research/antipodal-amplitude-duality/work/qbar-nmhv-regional-alphabet.wl
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-nmhv-right-alphabet.wl
QBAR_NMHV_RIGHT_REGION=power2 WolframKernel -script research/antipodal-amplitude-duality/work/qbar-nmhv-right-alphabet.wl
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-nmhv-regional-prefactor.wl
uv run research/antipodal-amplitude-duality/work/qbar-nmhv-regional-symbol.py
```

The local Wolfram launcher ignores trailing script arguments, so the chart selectors are environment variables. No completed bulk regulator-sector integral is rerun by this workflow.

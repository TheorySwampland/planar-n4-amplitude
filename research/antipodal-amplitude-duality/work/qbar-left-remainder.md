# Left regional remainder

The leading maximal symbol of the nonlinear BDS remainder difference vanishes in both left regions identified by the exact tree kernel. This is obtained from the independently published four-point remainder coproduct, without assuming uniform soft factorization or antipodal duality. The result resolves the regional symbol limits; the full contour-matched endpoint integral requires the additional control specified below.

That additional control is developed in the subsequent [global BDS argument](qbar-endpoint-global.md), using normal-crossing divisor charts and a common-cutoff prescription. Its conclusion is conditional on that realization of the combined source and does not establish the separate NMHV endpoint or Ward–kink contribution.

## Independent coefficient

The input is `R42funcCoTable.m` from [Dixon and Xin, arXiv:2411.01571v3](https://arxiv.org/abs/2411.01571v3), retained in [source](source/README.md). Its nine weight-three functions and lower coproducts reconstruct the maximal symbol of the two-loop four-point remainder. [qbar-left-remainder-export.wl](qbar-left-remainder-export.wl) performs the recursive expansion, omitting only positive-weight constants invisible to the maximal symbol. The result has 5168 nonzero words in 40 active letters of the original 93-letter alphabet, and is stored in [qbar-left-remainder-symbol.json](qbar-left-remainder-symbol.json).

The lower-point comparison is the independent [three-point remainder symbol](three-point-source.md), reconstructed from its published one- and two-loop BDS-like ratios. It has 84 words in the primitive alphabet \(u,v,w,1-u,1-v,1-w\). The same coupling and remainder convention is used on both sides.

## Regional path and branch

Put \(e=\epsilon\), \(w=1-u-v\), and \(T=\texttt{tt}\) in the code. Substitute the exact regulated kinematics before expanding any letter. The two regions are

\[
L:\quad \tau=eT,
\qquad
LC:\quad \tau=e\frac{u+v}{v}+e^2T.
\]

The root branches are fixed first in a nonsingular real germ: \(u,v,w>0\), \(T>(u+v)/v\) in the first region, and \(T>0\) in the second. The five roots of the supplied alphabet then have leading terms

| Root | Region \(L\) | Region \(LC\) |
| --- | --- | --- |
| \(r_1\) | \(u+v\) | \(u+v\) |
| \(r_2\) | \(1-u\) | \(1-u\) |
| \(\Sigma_1\) | \(e w(T-1-u)\) | \(euw(1-v)/v\) |
| \(\Sigma_2\) | \(v\) | \(v\) |
| \(\mathrm{tr}_5\) | \(euw\) | \(euw\) |

All leading roots are rational in the external and regional variables. The parity root uses the orientation of the existing insertion calculation. Analytic continuation to another germ can change lower-length terms proportional to \(i\pi\); no function-level branch identity is asserted by the maximal-symbol comparison.

## Exact regional symbol

[qbar-left-remainder-alphabet.wl](qbar-left-remainder-alphabet.wl) expands the five roots and the 66 distinct logarithmic arguments used by the active 40 letters through the order needed to resolve their first nonzero coefficients. For every active letter it records

\[
[a_i]\longmapsto m_i[e]+[c_i(u,v,T)].
\]

The rational factors \(c_i\) are then factored into irreducible polynomials over \(\mathbb Q[u,v,T]\), with only constant signs discarded. [qbar-left-remainder.py](qbar-left-remainder.py) applies this integer letter transformation to every slot of the independent weight-four tensor and compares it with the three-point tensor in that same reduced multiplicative basis.

| Region | Words before pullback | Words after successive slot substitutions | Final difference from \(R_3^{(2)}\) |
| --- | ---: | --- | ---: |
| \(L\) | 5168 | 3202, 1913, 162, 84 | 0 |
| \(LC\) | 5168 | 3125, 1848, 162, 84 | 0 |

Neither final tensor contains \([e]\) or a letter depending on \(T\). In particular,

\[
\boxed{\quad
\mathcal S_4\!\left(\operatorname{Lead}_{e\to0}
[R_4^{(2)}(e,eT)-R_3^{(2)}(u,v,w)]\right)=0,
\quad}
\]

\[
\boxed{\quad
\mathcal S_4\!\left(\operatorname{Lead}_{e\to0}
[R_4^{(2)}(e,e(u+v)/v+e^2T)-R_3^{(2)}(u,v,w)]\right)=0.
\quad}
\]

Here `Lead` retains the entire order-\(e^0\) polynomial in \(\log e\), at maximal symbol length. It does not discard logarithms by setting \(e=1\). The complete pulled tensors and zero differences are in [qbar-left-remainder.json](qbar-left-remainder.json).

## Bounded regional integral

The leading tree measures in these two patches are

\[
\frac{dT}{w(u+v-vT)},\qquad -\frac{dT}{vwT},
\]

respectively. On a compact regional contour separated from the zeros of the leading letter factors and from the displayed kernel poles, the known finite-weight MPL system has a uniform logarithmic asymptotic expansion. Integration of that leading expansion can add at most one symbol entry. Consequently the zero length-four remainder difference above cannot produce a length-five contribution on such a compact regional contour.

Positive-weight constants multiplying shorter functions do not change this conclusion about maximal length, although they may affect full function values. Positive powers of \(e\) in the remaining expansion also vanish on such a compact contour because the normalized tree measure has no additional inverse power of \(e\).

This is stronger than the former pointwise fixed-\(\tau\) observation, but it is not a global endpoint theorem: the moving physical-channel contour, overlaps with \(T\to0,\infty\), and possible further shrinking strata have to be treated consistently before taking a transverse residue of the complete integral.

## Divisor and contour condition

[qbar-left-remainder-divisor.wl](qbar-left-remainder-divisor.wl) computes rational conjugate norms of the active logarithmic arguments and separately retains the five root-discriminant divisors. This avoids mistaking a chosen square-root branch for a new asymptotic scale. [qbar-left-remainder-divisor.py](qbar-left-remainder-divisor.py) records their Newton balances, both in \(\tau\) and after translating by the moving channel \(\eta=\tau-e(u+v)/v\), together with the exact tree denominator and pole residue.

For the logarithmic-argument norms alone there are 21 irreducible rational factors. Including the root-discriminant factors does not add any Newton transition exponent: the combined list still has only \(-1,0,1\), both before and after the physical-channel translation. Thus there is no further power-law divisor balance at \(\eta=e^bT\) with \(b>1\); the shifted \(e^2\) patch is inside one stable monomial chamber. This enumerates balances at the moving physical channel, not every translated root collision at other regional values of \(T\).

There is a useful strengthening within that chamber. Every recorded nested leading factor has the form \(c_i(u,v)T^{q_i}\); none has a nonmonomial \(T\)-factor. Replacing \(\eta=e^2T\) by \(\eta=e^bT\), \(b>1\), therefore changes its logarithmic image only by

\[
[a_i]\longmapsto [a_i]+(b-2)q_i[e].
\]

Equivalently this is the invertible tensor-letter substitution \([T]\mapsto[T]+(b-2)[e]\). Since the complete nested remainder symbol has neither \([T]\) nor \([e]\), the same zero difference from \(R_3^{(2)}\) follows throughout every fixed power-law scaling \(\eta=e^bT\) in this chamber. The Newton statement is what licenses using the same leading monomials; equality at just one chosen scaling would not suffice by itself. This does not establish a uniform bound as \(b\) varies with \(e\), or prescribe the channel indentation.

For example, \(\Sigma_1\) has a left leading zero at \(T=1+u\), distinct from the tree pole because

\[
\frac{u+v}{v}-(1+u)=\frac{u(1-v)}v>0.
\]

Shrinking neighborhoods of such non-tree-pole collisions can be power suppressed if the known pure MPL coefficient has only logarithmic growth there, but that estimate must be applied with the actual analytically continued contour. The divisor list records this geometry; it is not a substitute for a contour prescription.

The exact tree denominator has only one pole approaching the left endpoint,

\[
v\tau-e(u+v)=0,
\]

and that pole is simple. Its residue is

\[
\operatorname{Res}_{\tau=e(u+v)/v}H_T
=-\frac{v}{(e^2+v)(u+v-1)(ev-e-v)}
\longrightarrow-\frac1{vw}.
\]

The additional prefactor pole near \(e/(1-u)\) cancels from the tree combination. A global maximal-symbol vanishing statement would follow if the regularized contour and a logarithmic resolution of the remaining boundary strata supplied uniform logarithmic bounds after extracting the positive transverse power of the remainder difference. The present calculation supplies the actual leading symbols and the rational divisor data needed for that step; it does not replace the contour matching by an unspecified principal value.

Ordinary generic-direction soft factorization is insufficient here because these paths are already chiral-collinear. The [exact OPE-coordinate analysis](left-soft-factorization.md) makes the difference precise and states the additional uniformity assumptions that an OPE argument would require.

## Reproduction

```sh
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-left-remainder-export.wl
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-left-remainder-alphabet.wl
uv run research/antipodal-amplitude-duality/work/qbar-left-remainder.py
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-left-remainder-divisor.wl
uv run research/antipodal-amplitude-duality/work/qbar-left-remainder-divisor.py
```

These are exact symbol and rational-geometry calculations. They do not establish the full three-loop source equation or the all-loop antipodal proposition.

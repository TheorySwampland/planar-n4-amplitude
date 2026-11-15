# Norm-projected finite source

The complete slotwise Galois-norm projection of the finite bulk three-loop source agrees exactly with both dotted components of the independent three-loop remainder differential. The coefficient is one in the published coupling convention. Each of the two integrated prefactor sectors has 1123 weight-five words using only the six physical letters; all auxiliary cutoff letters and additional rational factors cancel before the cyclic sum.

The projection alone is a necessary test. The subsequent [full algebraic calculation](qbar-full-integration.md) proves five additional logarithmic relations, cancels every omitted component, and recovers these same tensors exactly. Thus the finite bulk equality is now established without projection. This note retains the projected algorithm and its proper logical scope. The physical transverse endpoint limit and the validity of the proposed periodic equation are separate questions. The source data and target are independently supplied; antipodal duality is not used to construct either side of this comparison.

## Projection

Let \(K=\overline{\mathbb Q}(u,v)\), let \(L/K\) split the active longitudinal polynomials, and write \(V_L=L^*/\overline{\mathbb Q}^{*}\otimes\mathbb Q\). The normalized logarithmic Galois norm is

\[
P[\ell]=\frac1{|\operatorname{Gal}(L/K)|}
\sum_\sigma[\sigma\ell].
\]

It fixes \(V_K\). In a tensor of weight \(n\), use \(P^{\otimes n}\), with an independent norm in each slot. This is stronger than averaging simultaneous conjugation of the entire word: the latter fixes every base-field integral and therefore would not remove its mixed algebraic symbol letters. Slotwise projection may discard nonzero tensors and need not preserve symbol integrability.

The [pole algebra](qbar-pole-difference.md) proves that the generic splitting extension has degree 64. Its fibers 17 and 18 share one quadratic field; no independence assumption between these two fibers is made here.

## Polynomial recursion

Write each old longitudinal letter as \(\ell_j(x)=\kappa_jp_j(x)\), with \(p_j\) monic and irreducible of degree \(d_j\). For a constant letter take \(d_j=0\), \(p_j=1\), and \(\kappa_j=\ell_j\). The input symbols are over \(K(x)\).

For a symbol \(S\) of a function \(F\), let \(I_c[S]\) denote the symbol of \(\int_a^b F(x)\,dx/(x-c)\). Define

\[
J_i[S]=\sum_{p_i(c)=0}P^{\otimes(n+1)}I_c[S].
\]

Every root of \(p_i\) is Galois conjugate, and the input and endpoints are defined over \(K\). Consequently each projected \(I_c[S]\) equals \(J_i[S]/d_i\). Suppose \(S=\sum_jS_j\otimes[\ell_j]\). The exact linear-letter integration recursion then becomes

\[
\begin{aligned}
J_i[S]={}&S(b)\otimes[p_i(b)]-S(a)\otimes[p_i(a)]\\
&+\sum_jJ_i[S_j]\otimes[\kappa_j]\\
&+\sum_{\substack{j:d_j>0\\j\ne i}}
\left(\frac{J_i[S_j]}{d_i}-\frac{J_j[S_j]}{d_j}\right)
\otimes[\operatorname{Res}_x(p_i,p_j)].
\end{aligned}
\tag{1}
\]

Indeed, after slotwise projection the lower-weight integral coefficient is independent of the individual root labels. Summing the final difference letters \([c-\alpha]\) over both root sets gives the resultant. When \(i=j\), distinct-root coefficients cancel because their projected integrals agree; coincident-root terms are already absent in the original recursion. Thus no zero resultant is introduced. Shared splitting fields do not affect this reasoning.

The leading endpoint map is applied during the recursion, as justified in [qbar-endpoint-integration.md](qbar-endpoint-integration.md). The common endpoints are

\[
a=uw/v+\delta,\qquad b=w/v-\delta.
\]

No cutoff logarithm is discarded. At weight zero (1) reduces to \([p_i(b)/p_i(a)]\).

## Finite source

Use the regulator-free weight-four coefficients \(E_{1,0},E_{2,0},E_{3,0},E_{4,0},T_{2,0}\) from the exact source assembly and cyclic relation. Their coefficients are normalized before integration; the assembly integers have common denominator eight, whereas the cyclic \(E_3\) record already contains normalized rational values.

The five kernels are

\[
\begin{aligned}
\mathcal J_1&=\int E_{1,0}[-d\log\tau+2d\log(\tau+u)],\\
\mathcal J_4&=\int E_{4,0}[-d\log\tau+2d\log(1+u\tau)],\\
\mathcal I_2&=\int E_{2,0}\,d\log\tau,\qquad
\mathcal I_3=\int E_{3,0}\,d\log\tau,\\
\mathcal J_T&=\int T_{2,0}\,d\log
\frac{(x+1)(x+u)}{(vx-uw)(vx-w)}.
\end{aligned}
\]

The projected sectors and seed are

\[
A=P^{\otimes5}(\mathcal J_1-\mathcal I_2+\mathcal J_T),\qquad
B=P^{\otimes5}(\mathcal J_4+\mathcal I_3+\mathcal J_T),
\qquad K_0=\frac A{(1-u)v}+\frac B{(1-u)w}.
\]

The individual projected integrals have respectively 7669, 7609, 6386, 6046, and 6296 words in the order \(\mathcal J_1,\mathcal J_4,\mathcal I_2,\mathcal I_3,\mathcal J_T\). Eighteen rational factors occur during integration. Each combined sector has 1123 words and uses precisely \(u,v,w,1-u,1-v,1-w\). No \(\delta\) dependence survives.

## Cyclic comparison

Let \(K_1=K_0(v,w,u)\) and \(K_2=K_0(w,u,v)\). The [projection formula](three-loop-projection.md) gives

\[
D_{\dot1}=v(K_0+K_2)-(u+w)K_1,
\qquad D_{\dot2}=w(K_0+K_1)-(u+v)K_2.
\]

The target tails \(G_d,G_e,G_f\) are the 795-word tensors in the [independent pre-duality remainder](three-loop-target.md). The exact result is

\[
D_{\dot1}=-\frac{G_d}{u(1-u)}+\frac{G_f}{w(1-w)},
\qquad
D_{\dot2}=\frac{G_d}{u(1-u)}-\frac{G_e}{v(1-v)}.
\tag{2}
\]

The comparison multiplies each rational coefficient by the common denominator \(uvw(1-u)(1-v)(1-w)\) and checks every coefficient of every monomial in \(u,v\), for every tensor word. Both residual dictionaries are empty. No numerical specialization or adjustable normalization is used. A raw single-edge comparison would be invalid because of the common-edge gauge freedom; (2) includes all three edges.

## Implementation

[qbar_norm_integration.py](qbar_norm_integration.py) stores proportional symbol tails once in a directed acyclic module. The five weight-four source tensors generate 1, 1673, 395, 50, and 5 states at weights zero through four. This avoids expanding the input into individual root-letter words.

The new resultant recursion was first tested on the complete even-1 single-logarithm coefficient. Its 1599-word endpoint tensor exactly equals the previously obtained full result. That is an algorithm benchmark, not another independent test of the physical relation. The complete projected finite integration then finished in about fifteen seconds in the recorded local run; this timing is not a complexity bound.

```sh
uv run research/antipodal-amplitude-duality/work/qbar_norm_integration.py
uv run research/antipodal-amplitude-duality/work/qbar_norm_integration.py --finite-source
uv run research/antipodal-amplitude-duality/work/qbar-norm-comparison.py
```

The saved results are [qbar-norm-benchmark.json](qbar-norm-benchmark.json), [qbar-norm-finite.json](qbar-norm-finite.json), and [qbar-norm-comparison.json](qbar-norm-comparison.json). These records explicitly retain their projection-only scope. The full-symbol certificate is supplied separately by the unprojected algebraic calculation, and the physical endpoint statement by the regional and uniform analysis.

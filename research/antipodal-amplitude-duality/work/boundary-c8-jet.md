# Weight-eight first-power injectivity

The maximal-length first-power collinear map is injective on the \(S_3\)-invariant, final-\(d,e,f\) part of the primary weight-eight \(C\) symbol space, **conditional on the rational symbol-rank bound declared by that source**. A compressed exact finite-field calculation attains the full declared rank \(1251\) after adjoining the boundary map to the symmetry and final-entry constraints. This rank saturation supplies the rational injectivity implication below without expanding weight-eight symbols.

This is a conditional finite-space result. It does not prove that both independently defined physical observables belong to this \(C\) space, establish its all-loop completeness, or turn an individual logarithmic remainder into a member of the BDS-like function space. The numerical dimensions of constrained spaces reported below are finite-field dimensions unless independently checked over \(\mathbb Q\).

## Primary input and qualification

The input is the ancillary \(C\)-space data associated with [arXiv:2204.11901v2](https://arxiv.org/abs/2204.11901v2). The two exact downloaded files are retained as [Cfns.txt.gz](source/arxiv-2204.11901v2/anc/Cfns.txt.gz) and [Ccop8.txt.gz](source/arxiv-2204.11901v2/anc/Ccop8.txt.gz), with separate provenance records. The former explicitly declares

\[
C_{\rm symbol\_number}=(3,9,21,48,108,246,555,1251)
\]

at weights one through eight. The weight-eight function basis has 1495 indexed entries. The header's count of 1491 omits four pure constants; all 1495 columns are retained here. Period-weighted lower-weight functions create additional zero-symbol directions, so counting the final four constants is not sufficient to form the symbol quotient.

The [sparse parser](boundary-c-table.py) reads each primary table as

\[
M_{\ell,n}:\mathbb Q^{N_n}\longrightarrow\mathbb Q^{N_{n-1}},
\]

with rows labeled by \(C(n-1,j)\), columns labeled by the coefficient \(s[i]\), and entries exact rational numbers. Cycle and flip tables give square matrices \(G_{\rm cyc,n},G_{\rm flip,n}\). No amplitude or form-factor coefficient is supplied to the calculation.

The source hashes are

* Cfns: 8219ee128960225b420c9819362439d95f72cbcc7cbde519126754ee644693cc.
* Ccop8: dfc56063f3cc39d8dc4b3e6344e5b91d58a0f7afddf8ba7aadab8efa4d2e164b.

The characteristic-zero conclusion below takes the declared rank \(1251\) as an upper bound on the rational span of the weight-eight maximal symbols. The new calculation independently supplies a matching modular lower bound. It does not replace that upper-bound hypothesis by a large unreported rational row reduction.

## Literal symbol row

Let \(B_0=(1)\). Given selected symbol coefficient rows \(B_{n-1}\), form

\[
P_n=\begin{pmatrix}
B_{n-1}M_{a,n}\\
B_{n-1}M_{b,n}\\
\vdots\\
B_{n-1}M_{f,n}
\end{pmatrix}.
\tag{1}
\]

Every row in (1) is the coefficient functional of an actual alphabet word: its prefix is the word labeling the corresponding \(B_{n-1}\) row, and its last letter labels the block. Pivot columns of \(P_n^T\) select original rows of \(P_n\) for \(B_n\).

The selected rows are not modular linear combinations. Each remains a specified rational coefficient functional before reduction modulo the prime. The [certificate](boundary-c8-jet.json) records all selected word labels, row indices, and matrix hashes. This matters when using the modular result to bound a rational rank.

The prime is \(p=65521\). Every rational denominator encountered in the primary tables is checked to be nonzero modulo \(p\). The selected symbol-row ranks at weights one through eight are

\[
3,\ 9,\ 21,\ 48,\ 108,\ 246,\ 555,\ 1251,
\]

matching the source's declared sequence. All source columns, including every period direction, remain present throughout.

## Compressed boundary row

At \(v\to0\), with \(U=[u]\), \(B=[1-u]\), and \(L=[v]\), the leading letter map is

\[
\begin{aligned}
a&\mapsto U-B-L,& b&\mapsto -U-B+L,& c&\mapsto -U+B-L,\\
d&\mapsto -U+B,& e&\mapsto -L,& f&\mapsto U-B.
\end{aligned}
\tag{2}
\]

Integrable boundary tensors are HPL words in \(U,B\) shuffled with powers of \(L\). It suffices to retain coefficients of the canonical words \(w(U,B)L^k\). At total length \(m\), there are \(2^{m+1}-1\) such rows. The coefficient of \(wL^k\) uses the factorial-divided convention \(H_w(u)\log^kv/k!\), so differentiation in \(\log v\) deletes one trailing \(L\) without an extra factor.

Let \(N_n\) be this leading map. Dropping the last letter of a canonical word leaves another canonical word, so \(N_n\) is constructed directly from \(N_{n-1}\) and the six matrices \(M_{\ell,n}\), using (2). Weight eight therefore requires only \(511\) leading rows.

For the full period-free first power, use

\[
q=(-1,1,-1,0,-1,0),\qquad
u(1-u)r=(u,u,-u,0,u^2-u,1),
\tag{3}
\]

the singular and regular coefficients of the six transverse logarithmic derivatives. If \(J_n\) denotes the first-power coefficient multiplied by \(u(1-u)\), then

\[
J_n=(1+\partial_L)^{-1}
\left[J_{n-1}\sum_\ell q_\ell M_{\ell,n}
+\sum_\ell (u(1-u)r_\ell)N_{n-1}M_{\ell,n}\right].
\tag{4}
\]

The inverse in (4) is finite on logarithmic polynomials. The maximal-length part is just the regular source term in its second summand. Separating the polynomial coefficients \(1,u,u^2\) gives \(765\) maximal-length rows at weight eight. Retaining every length from zero through seven gives \(1506\) rows for the complete period-free first power.

The direct explicit-word jet formula used in [boundary-full-jet.md](boundary-full-jet.md) agrees with every compressed leading and full-first-jet entry at weights two and four, for all source columns. Independently, the constrained-space ranks at weights four and six reproduce the previously computed exact rational results.

## Constraint and rank

The selected symmetry and final-entry constraint matrix is

\[
\mathcal A_n=
\begin{pmatrix}
B_n(G_{\rm cyc,n}-1)\\
B_n(G_{\rm flip,n}-1)\\
B_{n-1}M_{a,n}\\
B_{n-1}M_{b,n}\\
B_{n-1}M_{c,n}
\end{pmatrix}.
\tag{5}
\]

These are literal coefficient equations required of every \(S_3\)-invariant symbol with final entries in \(d,e,f\). The modular row selection can only omit other exact equations; it never introduces a constraint absent from the rational problem.

The results over \(\mathbb F_{65521}\) are:

| Weight | Source columns | Symbol rank | Constraint rank | Constrained symbol dimension | Leading rank | Maximal first-jet rank | Full first-jet rank |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 52 | 48 | 43 | 5 | 5 | 5 | 5 |
| 6 | 284 | 246 | 227 | 19 | 17 | 19 | 19 |
| 8 | 1495 | 1251 | 1165 | 86 | 62 | 86 | 86 |

At weight eight, \(\mathcal A_8\) has shape \(4167\times1495\). Both stacked ranks saturate:

\[
\boxed{
\operatorname{rank}_{\mathbb F_p}
\begin{pmatrix}\mathcal A_8\\J_8^{\rm max}\end{pmatrix}
=
\operatorname{rank}_{\mathbb F_p}
\begin{pmatrix}\mathcal A_8\\J_8\end{pmatrix}
=1251.}
\tag{6}
\]

The 244-dimensional modular zero-symbol kernel has been retained rather than removed by an unsupported choice of source columns.

## Rational implication

Let \(\mathcal S\) be the full rational maximal-symbol coefficient map on all 1495 source functions. Every row in (5) and every boundary row factors through \(\mathcal S\), so their rational row span lies inside \(\operatorname{row}_{\mathbb Q}\mathcal S\). Modular rank cannot exceed rational rank at a prime where all denominators are invertible. Therefore (6), together with the declared upper bound, implies

\[
1251\le
\operatorname{rank}_{\mathbb Q}
\begin{pmatrix}\mathcal A_8\\J_8^{\rm max}\end{pmatrix}
\le\operatorname{rank}_{\mathbb Q}\mathcal S
\le1251.
\]

All ranks are equal, and consequently

\[
\ker_{\mathbb Q}\mathcal A_8\cap\ker_{\mathbb Q}J_8^{\rm max}
=\ker_{\mathbb Q}\mathcal S.
\tag{7}
\]

Any actual invariant final-\(d,e,f\) symbol satisfies at least the selected equations \(\mathcal A_8\). Equation (7) proves the stated injectivity on that symbol space, conditional on the source rank upper bound. The same conclusion follows for the full first jet.

This positive saturation argument does not require promoting the finite-field constrained dimension 86 to an exact rational dimension. The rational constraint rank can be larger than 1165, giving a smaller actual constrained subspace. The assertion that every admissible QFT observable lies in the primary \(C\) space is also separate.

## Logarithmic tower diagnostic

For comparing two candidates with common leading boundary data, add \(N_8=0\) to the homogeneous difference constraints. This gives a 24-dimensional symbol quotient over \(\mathbb F_p\). The ranks of the separate maximal-length coefficients of \(\log^kv\), \(k=0,\ldots,7\), are

\[
24,\ 21,\ 12,\ 6,\ 2,\ 0,\ 0,\ 0.
\]

At four loops, imposing the expected absence of first-power logarithms above degree three removes two more finite-field directions. The resulting quotient has dimension 22 over \(\mathbb F_p\). The cumulative logarithmic data has the following ranks:

| Retained powers of \(\log v\) | Projection rank over \(\mathbb F_p\) | Joint rank with constraints |
| --- | ---: | ---: |
| \(3\) | 5 | 1234 |
| \(3,2\) | 11 | 1240 |
| \(3,2,1\) | 19 | 1248 |
| \(3,2,1,0\) | 22 | 1251 |

Only the final row saturates this modular certificate. The shortfalls in the preceding rows do **not** prove rational kernels: their ranks could increase over \(\mathbb Q\). In particular, the residual counts 17, 11, and 3 are finite-field diagnostics, not established physical ambiguities or proofs that a particular tower is necessary over \(\mathbb Q\).

The leading-zero condition here describes a difference of candidate symbols with a common prescribed leading boundary. It does not assert that an individual logarithmic remainder belongs to the primary BDS-like \(C\) space. Applying the LL/NLL moment results to such a difference requires the known lower-loop and normalization contributions to be matched separately.

## Homogeneous thermal CDD deformation

Consider a new relative \(g^6\) scalar CDD correction whose maximal-length part is a symmetric homogeneous degree-six polynomial in \(x=\pi\tanh(\pi r)\), \(y=\pi\tanh(\pi s)\), vanishing in the square limit \(x=y\). This class has the basis

\[
h_1=(x-y)^2(x^4+y^4),\qquad
h_2=(x-y)^2(x^3y+xy^3),\qquad
h_3=(x-y)^2x^2y^2.
\tag{8}
\]

The correction first contributes to the four-loop first-power constant-logarithm term. In the normalized sewing convention its scaled boundary symbol is

\[
T_h=-\frac12\mathcal C\left[
\sum_{a+b=6}h_{ab}X^aSX^b\right],
\qquad X=B-U,\quad S=U+B,
\tag{9}
\]

where \(\mathcal C(w)=\sum_{w=rs}r\shuffle\operatorname{rev}(s)\). Equation (9) has length seven, polynomial \(u\)-degree zero after multiplying the physical first jet by \(u(1-u)\), and no \(L=\log v\) letter. It is the degree-six extension of the lower-order deformation test in [boundary-cdd-image.md](boundary-cdd-image.md). The overall minus sign follows the stated Fourier convention; a common nonzero rescaling would not change any image test.

The three targets are constructed by exact concatenation, deconcatenation, and shuffle arithmetic before reduction modulo \(p\). Each has 120 nonzero \(U,B\) words. Their span has rank three. Let \(I=J_8^{\rm max}(\ker\mathcal A_8)\), whose finite-field rank is 86. The exact modular augmentation gives

| Target appended to \(I\) | Augmented image rank over \(\mathbb F_p\) | Augmented rank with the source constraints |
| --- | ---: | ---: |
| \(T_{h_1}\) | 87 | 1252 |
| \(T_{h_2}\) | 87 | 1252 |
| \(T_{h_3}\) | 87 | 1252 |
| \(T_{h_1},T_{h_2},T_{h_3}\) | 89 | 1254 |

The last column is the rank of the augmented block matrix with target columns \((0,T_h)^T\): the upper zero block enforces the same homogeneous symmetry and final-entry constraints. Computing its rank through the modular nullspace of \(\mathcal A_8\) is an exact finite-field rank identity; it does not assert that those modular nullspace vectors lift to rational solutions.

This is another positive rank certificate. The unaugmented rational block has rank 1251 by (6)–(7), conditional on the declared symbol-rank upper bound. Adding three columns can raise its rational rank by at most three. The modular augmented rank 1254 therefore forces the rational rank to be exactly 1254. Consequently

\[
\boxed{\operatorname{span}_{\mathbb Q}\{T_{h_1},T_{h_2},T_{h_3}\}
\cap J_8^{\rm max}(\ker_{\mathbb Q}\mathcal A_8)=\{0\}.}
\tag{10}
\]

Every nonzero weight-zero constant combination in this homogeneous thermal CDD class is excluded from the specified \(C\)-space boundary image. In particular, these targets cannot identify the three residual constant-log directions of the finite-field tower diagnostic: the target span is already disjoint from the entire admissible image.

The class qualification matters. This does not exclude nonpolynomial terminal deformations, shorter-length period-weighted corrections, extra physical states, or a deformation outside the primary \(C\)-space assumptions. The \(C\) space includes the source's recursive and coaction restrictions; this calculation is not a proof of terminal uniqueness directly from QFT. The complete target tensors and their augmentation ranks are retained in the JSON certificate.

## Computation and reproduction

The arithmetic rank calculations use python-flint over the prime field. Matrix products use float64 only as an exact-integer arithmetic engine: each input lies between zero and \(p-1\), and the largest inner dimension is 1495. Thus every product and partial sum is bounded by \(1495(p-1)^2<2^{43}<2^{53}\), so the integer dot products are exactly representable before modular reduction. No approximate numerical rank is used.

The complete run, including lower-weight validation and the logarithmic diagnostics, took about 16 seconds with a peak resident size of 1.72 GB on the stated machine. No full weight-seven or weight-eight tensor was constructed. The durable record contains the prime, source hashes, matrix dimensions and hashes, and all literal pivot-word labels; dense matrices and the parsed temporary cache are not versioned.

Run:

    uv run research/antipodal-amplitude-duality/work/boundary-c8-jet.py

The source defaults are the two pinned compressed ancillary files. The optional /tmp/boundary-C8-table.pkl cache accelerates parsing; if it is absent, the parser reads the pinned weight-eight file directly. The [JSON certificate](boundary-c8-jet.json) retains all reported ranks and reproduction data.

# Recursive corner regularity at weight six

Necessary recursive symbol-level branch-cut conditions remove every maximal first-power ambiguity in the saved 51-dimensional weight-six space. The last ambiguity disappears already when prefixes through length three are constrained. Including every prefix length through six leaves dimension 32, and the maximal first-power map has rank 32.

No empirical \(\mathcal C_4\) coaction pruning, longer final-entry conjecture, or antipodal constraint is used in this calculation. It is a bounded finite-weight injectivity result, not an all-weight theorem or a proof of all-loop membership in the starting symbol space.

## Input and condition

The starting space is the existing exact weight-six basis in [cluster-dimension.json](cluster-dimension.json). Its 51 symbols already obey the six-letter alphabet, integrability, \(S_3\), first \(a,b,c\), final \(d,e,f\), and the stated pair exclusions. The calculation does not rebuild that space.

The additional condition comes from [arXiv:2012.12286v2, §3.1, equation (36)](https://arxiv.org/html/2012.12286v2#S3.SS1) and [arXiv:2204.11901v2, §3.1, equation (31)](https://arxiv.org/html/2204.11901v2#S3.SS1). A coproduct coefficient ending in \(1-v\), equivalently \(e\), must vanish at the corresponding corner from any angle. The same condition applies recursively to every first coproduct factor.

Parameterize that corner by

\[
v=1-\epsilon,\qquad u=\epsilon r,\qquad
w=\epsilon(1-r),\qquad 0<r<1,
\]

and write \(R=[r]\), \(B=[1-r]\), \(E=[\epsilon]\). The leading logarithmic-letter map is

\[
\boxed{
a\mapsto R-B,\quad b\mapsto-2E-R-B,\quad c\mapsto B-R,
\quad d\mapsto-E-R,\quad e\mapsto E,\quad f\mapsto-E-B.
}
\tag{1}
\]

For every prefix length \(m=2,\ldots,6\), every fixed suffix, and every symbol term whose prefix ends in \(e\), strip that final \(e\) and apply (1) to the remaining \(m-1\) prefix letters. Require the resulting tensor to vanish. Apply the two cyclic versions for terminal \(d\) and \(f\) as well.

These are necessary maximal-symbol consequences of the physical corner condition. They retain the full tensor in \(R,B,E\), rather than selecting a special approach ratio or only the largest power of \(E\). Positive-weight constants cannot cancel a nonzero maximal tensor of the same prefix weight. The test does not claim that these necessary symbol conditions exhaust full function-level regularity.

## Exact result

The constraints are accumulated as the maximum prefix length increases. The first-jet map is the existing maximal-length map from [boundary-injectivity.py](boundary-injectivity.py), with its rational prefactors retained.

| Maximum prefix length | Corner constraint rank | Remaining dimension | Leading-boundary rank | Maximal first-jet rank | First-jet kernel |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 10 | 41 | 31 | 40 | 1 |
| 3 | 17 | 34 | 30 | 34 | 0 |
| 4 | 18 | 33 | 30 | 33 | 0 |
| 5 | 19 | 32 | 29 | 32 | 0 |
| 6 | 19 | 32 | 29 | 32 | 0 |

All ranks are over \(\mathbb Q\). If \(C_m\) is the accumulated corner matrix and \(J\) the maximal first-jet matrix, the rank on the surviving subspace is computed without fitting or sampling:

\[
\operatorname{rank}(J|_{\ker C_m})
=\operatorname{rank}\begin{pmatrix}C_m\\J\end{pmatrix}
-\operatorname{rank}C_m.
\tag{2}
\]

The same formula gives the leading-boundary ranks in the table. Full first-power information contains the maximal first jet, so it is also injective on each space from prefix depth three onward. No additional shorter-length calculation is needed for that implication.

## The last ambiguity

The single maximal-jet ambiguity surviving the weight-two prefix test is proportional to the cyclic binary difference

\[
\sum_{a,b,c}\left[AAATAT-AATAAT\right],
\qquad T_a=e+f,\quad T_b=d+f,\quad T_c=d+e.
\tag{3}
\]

Its first two slots are \(AA\), so the weight-two separator alone cannot detect it. At prefix length three, the negative term contains \(AAe\) in the \(a\)-channel. Its corner image is \(-(R-B)^{\otimes2}\), attached to the fixed suffix \(aa(e+f)\). The positive term has a pure \(AAA\) prefix and no terminal \(e\) at that cut. The other cyclic channels cannot cancel this fixed suffix. Thus (3) fails the necessary length-three corner condition, explaining the first zero in the final column.

This explicit mechanism distinguishes the recursive corner test from imposing only the weight-two physical prefix space. It also avoids identifying every physical-space exclusion with empirical cosmic normalization.

## Scope for global reconstruction

The primary \(\mathcal M\) and \(\mathcal C\) spaces should not be conflated. The original \(\mathcal M\) construction includes physical branch-cut regularity and the earlier ES-like restrictions, and its symbol dimension was observed to be \(3^n\) through the constructed weights. The refined \(\mathcal C\) space also imposes the newer pair and triple relations and empirical coaction restrictions. In particular, at weight four the space before the empirical coaction removal has 51 symbols, while the smaller \(\mathcal C_4\) has 48 symbols. Function-level counts additionally include period combinations and should not be used as symbol ranks.

The pair/triple and multiple-final-entry observations in the eight-loop paper were obtained before antipodal duality was discovered. They are independent empirical evidence, not all-loop QFT theorems. The paper does not give a precise all-weight stabilization criterion for \(\mathcal C\). Consequently finite ranks computed in published \(\mathcal C\) bases are diagnostics under a membership hypothesis.

The present calculation removes the need for that empirical \(\mathcal C_4\) pruning in this particular weight-six injectivity statement. It identifies a cleaner possible induction target: prove injectivity in the integrable, pair-constrained space after all necessary recursive physical corner conditions. A proof at arbitrary weight, together with independently justified alphabet and adjacency membership, is still required before boundary data can determine the generic all-loop symbol.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/boundary-recursive-corner.py
```

[boundary-recursive-corner.py](boundary-recursive-corner.py) reads only the saved weak basis, constructs the exact corner matrices, and reuses the saved maximal first-jet algebra. [boundary-recursive-corner.json](boundary-recursive-corner.json) records the source hash, letter map, all five stages, and the empty final kernel. The final corner matrix has 2232 explicit rows and rank 19. No further weight or new function space was computed in this bounded batch.

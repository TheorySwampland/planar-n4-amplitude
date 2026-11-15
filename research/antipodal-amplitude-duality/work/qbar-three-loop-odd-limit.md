# Three-loop odd normal-cone limit

All three independent odd combinations of the published three-loop four-point NMHV ratio have zero complete leading normal-cone symbol on the standard regulated insertion path. The calculation retains every transverse-regulator logarithm:

\[
\mathcal S_6\!\left(\operatorname{Lead}_{\epsilon\to0}O_i^{(3)}\right)=0,
\qquad i=1,2,3,
\]

where

\[
O_1=f_{-,1}+f_{-,4},\qquad
O_2=f_{-,2}-f_{-,4},\qquad
O_3=f_{-,3}+f_{-,4}.
\]

This extends the known two-loop odd cancellation by one input loop. It does not establish an all-loop theorem, function-level vanishing, independence of the transverse normal direction, or the full four-loop periodic source. The odd-function distinction in the [upper-endpoint analysis](cut-relative-lift.md) remains invisible in this particular leading maximal-symbol limit at three loops as well.

## Source and scope

The input is the ratio coproduct data of [He–Liu–Yang, arXiv:2605.28955v2](https://arxiv.org/abs/2605.28955v2). The three-loop result is a bootstrap using the 88-letter alphabet and additional physical constraints; it is not an independent all-loop derivation of that alphabet or of the periodic equation. Its supplied ratio files are used directly, without substituting the hard function.

The versioned source archive and four required WXF files are retained under `source/arxiv-2605.28955v2/`. Exact paths, byte counts, retrieval date, and SHA-256 values are in [three-loop-odd-provenance.json](source/arxiv-2605.28955v2/three-loop-odd-provenance.json). The existing [ancillary README](source/arxiv-2605.28955v2/anc/README.md) specifies the component basis and contraction convention.

The limit uses the same \(\rho=1\) insertion, root continuation, and fixed positive longitudinal coordinate as [qbar-source.md](qbar-source.md). In particular, it uses the full 88-letter map in [qbar-longitudinal-alphabet.json](qbar-longitudinal-alphabet.json), including all 21 output factors, rather than restricting to the smaller alphabet active at two loops. The first output factor is \(\epsilon\); it is retained in every tensor slot. No endpoint limit in the longitudinal variable is taken.

## Compressed contraction

The authors provide a common first-four-slot tensor \(A\) and three final-two-slot tensors \(B_i\), with shapes

\[
A:\quad 88\times88\times88\times88\times3197,
\qquad B_i:\quad3197\times88\times88.
\]

The full symbol is the contraction over the 3197-dimensional index. The prefix has 609921 integer entries. The odd suffix tensors have respectively 223113, 196441, and 221921 entries, with dyadic coefficient denominators dividing 256. These facts are extracted by [qbar-three-loop-odd-inspect.wl](qbar-three-loop-odd-inspect.wl) and recorded in [qbar-three-loop-odd-inspect.json](qbar-three-loop-odd-inspect.json).

Let \(M\) be the exact \(88\times21\) logarithmic letter map. Apply it before contracting the coproduct index:

\[
\widetilde A_{r_1r_2r_3r_4,a}
=\sum_{j_1,\ldots,j_4}
A_{j_1j_2j_3j_4,a}\prod_{k=1}^4M_{j_kr_k},
\]

\[
\widetilde B_{i,a,s_1s_2}
=\sum_{j_5,j_6}256B_{i,a,j_5j_6}M_{j_5s_1}M_{j_6s_2}.
\]

Then the scaled leading symbol is exactly \(\widetilde A\widetilde B_i\). This is finite tensor multilinearity, so no approximation or independence assumption on the projected letters is needed for the zero certificate.

The first four slots are contracted successively, in the order 4, 3, 2, 1. Their genuine nonzero counts are

\[
1252919,\quad1940714,\quad3001197,\quad5964769.
\]

The final prefix matrix has shape \(194481\times3197\). The suffixes have shape \(3197\times441\), with the following exact results:

| Component | Projected suffix entries | Final symbol words | Sum of absolute scaled coefficients |
| --- | ---: | ---: | ---: |
| \(O_1^{(3)}\) | 121831 | 0 | 0 |
| \(O_2^{(3)}\) | 103929 | 0 | 0 |
| \(O_3^{(3)}\) | 115583 | 0 | 0 |

The zero is not explained merely by disjoint latent support: the prefix and suffix supports overlap in 1658, 1340, and 1573 indices, respectively. The cancellation occurs in the actual integer contractions. The final certificate is [qbar-three-loop-odd-limit.json](qbar-three-loop-odd-limit.json), including the hash of the normal-cone map and the exact zero checks.

## Implementation detail

[qbar-three-loop-prefix.wl](qbar-three-loop-prefix.wl) moves each contracted slot to the first axis, compresses the observed column support, performs the small sparse matrix multiplication, and restores the original indices. This avoids workspace indexed by billions of logically possible but absent columns. A separate non-square tensor calculation fixes the axis-permutation convention. The script enforces a 2 GiB additional-memory cap and an eight-million-entry bound, preserving a checkpoint if either is reached.

Sparse multiplication can retain explicit zero entries. The implementation removes them from intermediate tensors, and the final test counts actual nonzero integer values and computes their absolute sum. It does not mistake a sparse storage position for a nonzero symbol word.

The corrected prefix calculation completed in about twenty seconds locally, with a final in-memory tensor of 238.6 MB and a 23.5 MiB generated WXF cache. Each final odd contraction completed in under one second. These observations are implementation measurements, not general complexity bounds. The generated prefix and suffix binary caches are reproducible intermediates and are not retained in the committed result; the primary data, executable procedures, stage records, and zero certificates are retained.

## Interpretation

Every coefficient of every \(\log\epsilon\) power in the leading length-six odd symbol vanishes, since the \(\epsilon\) letter was never removed. This is stronger than evaluating only its regulator-free part. Positive-weight periods multiplying shorter functions remain outside the conclusion.

The result concerns the standard fixed-longitudinal normal direction only. A reflected insertion can transport the transverse direction, and an endpoint region can require a separate scaling. Neither issue is settled by the zero tensor here. No four-loop even or triangle source has been integrated, and no coefficient beyond the supplied three-loop input has been inferred.

## Reproduction

```sh
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-three-loop-odd-inspect.wl
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-three-loop-prefix.wl
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-three-loop-odd-tail.wl
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-three-loop-odd-limit.wl
```

The second and third commands regenerate the binary caches consumed by the last command. The original \(88^6\) tensor is never constructed. Stage metadata are in [qbar-three-loop-prefix.json](qbar-three-loop-prefix.json) and [qbar-three-loop-odd-tail.json](qbar-three-loop-odd-tail.json).

# Published C-space boundary rank

The maximal-length first-power boundary map is injective on the \(S_3\)-invariant, final-\(d,e,f\) subspaces of the published \(C\) spaces at weights two, four, and six. Their dimensions are \(1,5,19\), respectively. At weight six the leading-power map alone has rank 17, leaving two ambiguities, but the maximal first-power map has rank 19 and removes both.

This is a finite calculation in the **published bootstrap space**, not a proof that its membership conditions characterize the independently defined QFT observable at every loop. The \(C\)-space construction contains physically motivated and empirical restrictions beyond the smaller set used in the earlier [weak-space jet study](boundary-full-jet.md). In particular, the earlier finite-depth cubes and explicit weight-eight full-jet witness fail a recursive physical branch-cut condition, as shown in [boundary-physical-constraint.md](boundary-physical-constraint.md). The weight-six maximal-jet witness \(K_1\) does pass the weight-two prefix condition but is excluded by the stronger \(C_6\) space; these distinctions are retained in [boundary-cdd-image.md](boundary-cdd-image.md). The weak-space kernels therefore do not obstruct the present \(C\)-space injectivity result.

## Primary input

The calculation uses the exact ancillary [Cfns.txt](https://erda.ku.dk/archives/874be2d2291aa46036b36a4e75054567/Cfns.txt) associated with [arXiv:2204.11901v2](https://arxiv.org/abs/2204.11901v2). The original bytes are pinned as [Cfns.txt.gz](source/arxiv-2204.11901v2/anc/Cfns.txt.gz), with [provenance](source/arxiv-2204.11901v2/anc/Cfns.provenance.json).

The ancillary file supplies \(MCj_w\) tables expressing each final-entry coproduct in the weight-\((w-1)\) \(C\) basis. Its declared independent symbol dimensions are \(9,48,246\) at weights \(2,4,6\). Pure periods and period-weighted lower-weight functions drop out of the maximal symbol.

The source's function basis need not remain independent after taking symbols. At weight six, 248 source functions have nonzero symbols, but their span has exact rank 246. The calculation removes these two dependencies by rational row reduction before imposing further conditions. Counting nonzero symbol columns alone would overestimate the dimension.

The lower-weight symbols are reconstructed directly from the published coproducts. No generic integrability system is rebuilt, and no physical form-factor answer or antipodal identity is used to select a basis.

## Subspace and map

Starting from the independent symbol columns, impose only two additional conditions:

* Invariance under the cycle \(a\to b\to c\to a\), \(d\to e\to f\to d\), and the transposition \(a\leftrightarrow b\), \(d\leftrightarrow e\).
* Final entries restricted to \(d,e,f\).

Both conditions are homogeneous exact linear equations on the symbol coefficients. No further unlisted multiple-final-entry constraint is assumed. Any stronger final-entry condition would select a subspace of the one tested here, and injectivity would persist on that subspace.

The [full first-power map](boundary-full-jet.md) is then applied to each resulting symbol. It retains every iterated length of the coefficient modulo positive-weight boundary periods. Its highest-length block is the earlier regular-last-entry map

\[
J=-N(\mathcal F^e)+\frac{N(\mathcal F^f)}{u(1-u)}.
\]

All tensor words and rational-prefactor coefficients are kept. Multiplication by \(u(1-u)\) leaves an exact polynomial basis \(1,u,u^2\), so ranks are computed over \(\mathbb Q\), without kinematic sampling.

## Result

| Weight | Published symbol dimension | \(S_3\), final-\(d,e,f\) dimension | Leading rank | Maximal first-jet rank | Full first-jet rank |
| --- | ---: | ---: | ---: | ---: | ---: |
| \(2\) | \(9\) | \(1\) | \(1\) | \(1\) | \(1\) |
| \(4\) | \(48\) | \(5\) | \(5\) | \(5\) | \(5\) |
| \(6\) | \(246\) | \(19\) | \(17\) | \(19\) | \(19\) |

The full first-jet kernel is zero in each tested subspace. In fact the maximal block already has full rank, so adding shorter iterated lengths changes none of these three ranks.

The leading-zero subspace has dimensions \(0,0,2\). This is the appropriate homogeneous space for comparing two candidates whose leading collinear data agree; it does not assert that the individually normalized BDS-like observable has zero leading boundary symbol. At weight six its two remaining degrees of freedom are distinguished by maximal-length first-power data.

The [exact record](boundary-physical-jet.json) includes the independent primary symbol indices, every constrained basis vector in the original \(C\)-function coordinates, the leading ranks, and the full length filtration. This permits a later candidate first-jet tensor to be tested against the same image without rebuilding the constrained space.

## Scope and continuation

The result is evidence for a reconstruction mechanism in the stronger published space, unlike the weak structural space where explicit kernels were found. It is not an all-weight injectivity theorem. It also does not supply the missing physical proof of \(C\)-space membership, the required boundary periods, or an independent all-loop equality of the first-power data.

The source places weight-eight coproduct and dihedral tables in a separate 92 MB file. Extending the present test should use those coproduct tables and compressed symbol-state maps, rather than expanding the full weight-eight word tensors. The weight-six result is complete independently of that extension.

## Reproduction

Run the following from the repository root:

    uv run research/antipodal-amplitude-duality/work/boundary-physical-jet.py

The default reads the pinned compressed ancillary file and tests weights two, four, and six. The option \(\texttt{--max-weight 4}\) restricts the calculation to the first two weights. The original lower-weight parser and branch-cut separator are recorded separately in [boundary-physical-constraint.py](boundary-physical-constraint.py).

# Intrinsic recursive space and boundary injectivity

The necessary symbol space can be constructed intrinsically from the three physical first letters, without importing or pruning a published \(\mathcal C\) basis. The completed modular calculation through weight seven finds no maximal first-power kernel after \(S_3\) symmetry and final \(d,e,f\) are imposed. The independently known weight-six rational result is recovered: the invariant final-entry space has dimension 32 and first-jet rank 32.

The modular dimensions below are diagnostics, rather than assertions of rational dimensions at every weight. The zero-kernel result has a stronger consequence: completeness of the modular construction gives rational injectivity at each completed weight, by primitive integral reduction. This consequence does not require a published-space rank bound.

## Intrinsic construction

Start with exactly \(\langle a,b,c\rangle\) at weight one. At weight \(n\), the ansatz is the complete weight-\(n-1\) basis tensored with the six possible final letters. Impose the following conditions, all with integer coefficients.

* The forbidden pairs are \(ad,da,be,eb,cf,fc\) and the six ordered pairs of distinct \(d,e,f\).
* After those exclusions, integrability is equivalent to the three last-pair relations in [arXiv:2204.11901v2, equations (27)–(29)](https://arxiv.org/html/2204.11901v2#S3.SS1), tensored with every weight-\(n-2\) prefix.
* The new final-slot coproduct obeys the necessary any-angle corner condition at each of the three corners, using the exact normal maps of [boundary-recursive-corner.md](boundary-recursive-corner.md). All shorter-prefix corner conditions are inherited from the weight-\(n-1\) basis.

No internal triple condition, empirical coaction pruning, higher final-entry observation, or antipodal relation is imposed. In particular, the total weight-three dimension is 24, rather than the smaller published \(\mathcal C_3\) symbol dimension 21.

For each prime-field constraint matrix, the program computes its full RREF and takes one kernel vector for every free column. Each kernel vector has the identity coordinate in that free column and zero in the other free columns. Thus the construction records a complete basis and an injective coordinate chart at every step; it does not select a subset of candidate functions.

The two generators of \(S_3\) act recursively through the previous coproduct basis. Their coordinates are read in the same free-column chart. Symmetry and final \(d,e,f\) are imposed only when taking the subspace on which the boundary map is tested; they do not prematurely truncate the prefix space.

## Compressed normal map

At a corner, the leading letters lie in \(R=[r]\), \(B=[1-r]\), and \(E=[\epsilon]\). Integrability makes an adjacent \(E\) commute with either of the other two letters at the coefficient level. Consequently an integrable leading symbol is uniquely specified by the coefficients of

\[
w(R,B)\otimes E^{\otimes k}.
\]

These coefficients are the symbol counterpart of a one-variable HPL multiplied by \(\log^k\epsilon/k!\). The program propagates just this canonical form. Appending an \(E\) increments \(k\); appending \(R\) or \(B\) contributes to the canonical coefficient only when the preceding \(k\) is zero. Integrability of the completed basis restores every other interleaving. The same compression applies to the ordinary collinear map in \([u],[1-u],[v]\).

This is an exact compression, not a commutative replacement of HPL words. The order among \(R,B\) is fully retained. It avoids expanding the full six-letter word space.

## Completed result

The prime is \(p=1000003\). The authoritative per-weight completion record is [boundary-recursive-space.json](boundary-recursive-space.json); incomplete weights are not listed there.

| Weight | Full recursive dimension over \(\mathbb F_p\) | \(S_3\), final \(d,e,f\) dimension | Maximal first-jet rank | Kernel |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 3 | — | — | — |
| 2 | 9 | 1 | 1 | 0 |
| 3 | 24 | 2 | 2 | 0 |
| 4 | 63 | 6 | 6 | 0 |
| 5 | 162 | 13 | 13 | 0 |
| 6 | 414 | 32 | 32 | 0 |
| 7 | 1053 | 75 | 75 | 0 |

The first-jet map retains the two independent normal tails ending in \(e\) and \(f\). This is the same rational-prefactor-sensitive maximal map used in the earlier exact calculation. Its kernel is the simultaneous kernel of those two tails. Full first-power information therefore cannot have a larger kernel.

## Rational consequence

Completeness over \(\mathbb F_p\) follows inductively. The first-letter basis is complete. At each subsequent weight, every admissible symbol has every fixed final-letter coefficient in the previous complete prefix space. The tensor-product ansatz therefore spans all possibilities, and the full nullspace imposes exactly the new local and corner conditions. The free-column coordinates preserve linear independence.

Suppose a nonzero rational symbol in the corresponding invariant final-entry space had zero first jet. Clear denominators and divide out the gcd of its full-word coefficients. The resulting primitive integral symbol has nonzero reduction modulo \(p\). Every defining constraint and the jet map has integer coefficients, so this reduction belongs to the complete modular space and has zero modular jet. That contradicts the computed zero kernel.

Thus modular injectivity proves injectivity over \(\mathbb Q\) at each completed weight. The numerical modular dimensions alone need not equal rational dimensions, and no such equality is used in this argument.

## Scope and bound

The result is finite-weight. It does not prove an all-weight dimension formula, all-weight injectivity, or QFT membership in the assumed six-letter, pair-constrained MPL space. The branch-cut condition is independent physical regularity; the pair restrictions and all-loop MPL membership have their separately stated status.

The run is bounded by a few minutes, approximately 3 GiB, and the session quota threshold. Completed weights are persisted immediately. The unfinished weight-eight calculation was terminated during the quota wind-down; the saved record contains completed weights only, through seven. No result is inferred from an incomplete weight or from agreement with a published \(\mathcal C\)-space dimension.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/boundary-recursive-space.py --weight <n> [--prime <p>] [--seconds <s>]
```

[boundary-recursive-space.py](boundary-recursive-space.py) contains the complete recursive construction. The JSON stores the prime, ansatz sizes, constraint ranks, complete free-coordinate lists, invariant dimensions, jet ranks, and resource measurements. No ancillary symbol basis is read.

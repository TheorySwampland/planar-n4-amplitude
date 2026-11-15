# Physical two-loop subcut search

A bounded scan of the actual four-loop form-factor denominator data leaves fifteen candidate seven-propagator fibers after two simple degeneracy tests. These are genuine partial cuts of the supplied physical graphs: the two other loop momenta remain generic parameters. They are not elliptic curves manufactured by imposing a slice on a higher-dimensional cut.

The scan is a selection step, not a genus or physical-period certificate. It does not evaluate a numerator or show that a non-MPL class survives the observable. The leading candidate is operator-interior graph 94, whose selected seven-denominator support is unique at leading color in the supplied routing.

## Search class

The input is the [physical four-loop inventory](four-loop-ff-cut-inventory.md), with its original source and color normalization. Take each of the 49 leading-color graphs with no fixed-channel internal bridge, and each of the six pairs of its supplied loop coordinates. Write a propagator momentum as

\[
P_i=v_{ia}\ell_a+v_{ib}\ell_b+v_{ic}\ell_c+v_{id}\ell_d+Q_i(p_1,p_2,p_3).
\]

For an active pair \((\ell_A,\ell_B)\), seek three denominators depending only on \(\ell_A\), three depending only on \(\ell_B\), and one depending on both. The unchosen loop four-vectors are not cut or specialized. Other denominators may still depend on the active pair; these remain as uncut poles of the resulting fiber differential.

Normalize each left or right momentum to unit coefficient of its active loop coordinate. Each triple then has the form \((\ell_A-K_i)^2=0\) or \((\ell_B-L_i)^2=0\). Reject a triple if a pair difference of its normalized momenta is identically null. Such a difference depends only on passive loops and external momenta. If any passive-loop coefficient survives, its square is generically nonzero. Otherwise a linear combination of the three generic external null momenta is identically null only when at most one coefficient is nonzero.

This is only a necessary nondegeneracy screen. A surviving triple still requires a check for affine dependence, emptiness, and any special degeneration of its conic. The algorithm does not label all surviving triples as smooth conics.

## Central factorization test

There is a stronger elementary rejection. Suppose the selected mixed momentum obeys an exact affine identity

\[
P_{\rm mid}=c_A P_i+c_B P_j,
\]

where \(P_i\) is one selected left momentum, \(P_j\) is one selected right momentum, and \(c_Ac_B\ne0\). On the six outer cuts,

\[
P_{\rm mid}^2=2c_Ac_B P_i\cdot P_j
\propto\langle P_iP_j\rangle[P_iP_j].
\]

The central equation therefore separates into the two spinor branches. For a smooth triple-cut conic, either projective spinor is a rational degree-one coordinate: fixing one spinor makes the two remaining cut equations linear in the other, and their solution gives a Möbius ratio. Equality of a left and a right spinor direction is consequently a rational \((1,1)\) relation between their conic parameters. Degenerate cases can have further factorization or excess dimension, but this exact central identity does not produce a smooth elliptic coupling of the two conics.

The script records a signed coefficient witness for every rejection. No numerical genus estimate is used in this test.

## Result

| Selection | Count |
| --- | ---: |
| Physical leading-color graphs scanned | 49 |
| Routing pairs with at least three left, three right, and one mixed denominator | 176 |
| Seven-cut choices passing the null-corner screen | 411 |
| Choices with an exact central factorization witness | 396 |
| Remaining candidates | 15 |

The first four candidates have only nine active denominators in the full graph:

| Graph | Active loops | Left cut index | Right cut index | Mixed index |
| --- | --- | --- | --- | --- |
| 94 | \(a,c\) | 1, 12, 13 | 6, 7, 8 | 3 |
| 95 | \(b,c\) | 2, 7, 12 | 3, 4, 9 | 5 |
| 98 | \(b,c\) | 2, 12, 13 | 4, 6, 7 | 5 |
| 99 | \(b,c\) | 2, 10, 12 | 3, 4, 6 | 5 |

All four are operator-interior topologies. The complete fifteen choices, normalized momenta, corner differences, uncut active poles, and actual master-numerator expressions are retained in [physical-subcut-search.json](physical-subcut-search.json).

## Graph 94 handoff

With \(q=p_1+p_2+p_3\), the selected seven cut equations are

\[
\begin{gathered}
a^2=(a+b)^2=(q-a-b)^2=0,\\
(c-d-p_1)^2=(c-q)^2=(c-p_1)^2=0,\\
(a-c)^2=0.
\end{gathered}
\]

The passive four-vectors \(b,d\) are generic. The two extra active denominators are \(c^2\) and \((q-b-c)^2\). They must be retained in the physical fiber differential after the seven residues; dropping them would change the source integral.

The six outer equations give two conics, and the mixed equation is the potential genus-one coupling that must now be tested. Its affine offset relative to the pair \(a,c-p_1\) is \(-p_1\), which is nonzero. Hence the exact zero-offset spinor rejection does not apply. This observation is not itself a proof that the resulting curve is smooth or elliptic.

An exact denominator-support search over all 229 supplied graphs finds only graphs 94 and 164 with these seven affine propagator forms in this routing. Graph 164 has identically zero color factor; graph 94 has leading-color coefficient \(-2\). Thus graph 94 is isolated at leading color for this exact routed support. Loop-coordinate changes, external permutations, and branch-specific composite support can add further identifications, so this is not a proof that the graph alone equals the complete physical cut.

The support search is deliberately not restricted to the 49 nonempty maximal-cut graphs. For example, graph 95's selected partial cut is also supported by leading-color graph 97, whose all-propagator cut was excluded by an internal bridge. An empty maximal cut does not remove a graph from every partial-cut sum.

## Scope

Only the six coordinate pairs in each supplied routing were scanned. No exclusion is claimed for other constant loop-coordinate bases, other distributions of seven cut propagators, or more general partial cuts. A bounded extension to other bases is possible, but unnecessary for obtaining the displayed candidates.

The next calculation must derive the coupled curve and its differential with the actual numerator and uncut poles, then establish whether a nontrivial elliptic cohomology component survives. A genus-one fiber over passive loop momenta would still not, by itself, be a counterexample to the MPL property of the fully integrated observable: its numerator projection, graph sum, and remaining pushforward are separate requirements.

```sh
uv run research/antipodal-amplitude-duality/work/physical-subcut-search.py
```

The script writes the complete finite candidate list and every exact central-factorization witness. It does not rerun the color inventory or any completed graph-14 calculation.

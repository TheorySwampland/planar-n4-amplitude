# Four-loop form-factor cut inventory

The actual four-loop stress-tensor form-factor integrand gives a finite, physically color-filtered starting point for the non-MPL search. Exact double-line color reduction leaves 76 leading-color cubic topologies. Of these, 27 have no all-propagator cut at generic simplex kinematics, because one cut equation would set a nonzero external channel invariant to zero. The remaining 49 include 29 diagrams with the operator insertion in an interior face. Restricting the search to ordinary planar four-point integral pictures would omit these physical candidates.

This calculation does not identify a surviving non-MPL period. A nonzero leading-color factor is necessary but does not show that the numerator couples to a non-MPL cut class, or that such classes survive the sum over diagrams and external permutations. The new result is an exact reduction of a concrete physical cut search and a reusable propagator/numerator inventory.

## Primary input

[Lin, Yang and Zhang, arXiv:2112.09123v2](https://arxiv.org/html/2112.09123v2), equations (2) and (6), supply the full-color four-loop three-point form factor as 229 cubic graphs, with four master numerators and all remaining numerators expressed through them. The independent ancillary file includes the color contractions, propagator momenta, symmetry factors, and numerator combinations. A separate file fixes the free generalized-gauge parameters to a particular rational solution. The authors distinguish ordinary planar diagrams from diagrams that become planar when the color-singlet operator leg is moved to an interior face; both can contribute at leading color.

The versioned source archive and hashes are retained in [source/arxiv-2112.09123v2/provenance.json](source/arxiv-2112.09123v2/provenance.json). The present calculation parses the ancillary factors as data. It does not run the supplied Mathematica code or bootstrap an amplitude from an assumed MPL space.

## Exact color reduction

Each cubic color factor has nine structure constants and one two-index operator trace. Expand every structure constant as the difference of two cyclic three-generator traces. For each of the $2^9$ orientations, the double-line contractions give unmarked closed faces and marked boundary traces. A closed unmarked face contributes $N_c$. The marked face records the cyclic order of the external generators.

Only a single boundary containing all three external generators contributes: any other partition contains a one-generator trace, which vanishes in $SU(N_c)$. Internal $U(1)$ terms in a completeness relation vanish at a commutator vertex, so the ribbon computation gives the $SU(N_c)$ contraction. The two possible external orientations have opposite coefficients, leaving the source's antisymmetric three-index color tensor. This supplies the exact polynomial

$$
C_i=c_{i,4}N_c^4+c_{i,2}N_c^2
$$

for every graph, in the ancillary convention. For example, graph 1 has $(c_{1,4},c_{1,2})=(1,16)$, while graph 35 has $(1,0)$. Overall generator normalization is held common; the leading-color support does not depend on it.

The computed counts are:

| Class | Count |
| --- | ---: |
| All supplied topologies | 229 |
| Identically zero color polynomial | 43 |
| Nonzero leading-color coefficient | 76 |
| Leading-color, all four external insertions cofacial | 29 |
| Leading-color, operator-interior only | 47 |

The first two nontrivial color counts reproduce the source's stated support and provide a check on the data extraction. The cofacial split is obtained directly from planarity tests: add one auxiliary vertex connected to all desired boundary insertions and test planarity of the augmented graph. Omitting the operator from those boundary insertions implements the operator-interior test. All 76 leading-color graphs pass that second test.

## Empty maximal-cut class

Consider any internal bridge of a connected momentum graph. Removing the bridge separates the external insertions into two sets. Momentum conservation fixes the bridge momentum to the sum of the momenta on either side; it has no independent loop-momentum dependence. Thus, if its squared momentum is nonzero at the chosen external kinematics, the simultaneous on-shell cut of every propagator is empty.

In 27 of the 76 leading-color topologies, the ancillary graph contains an internal bridge. In every one of these cases, the side without the operator contains exactly two of the three on-shell particles. Therefore the bridge square is one of

$$
s_{12}=q^2u,\qquad s_{23}=q^2v,\qquad s_{13}=q^2w.
$$

These are nonzero on the open simplex with $q^2\ne0$. The excluded topology indices are

$$
\begin{gathered}
5,7,10,11,13,17,18,21,25,26,29,48,51,56,58,69,71,\\
97,101,129,137,146,165,167,180,191,199.
\end{gathered}
$$

The exact bridge edge and the external pair on its operator-free side are saved for every graph. This argument excludes an all-propagator maximal-cut period at generic kinematics. It does not show that the corresponding uncut integral is zero or MPL; partial cuts that omit the fixed bridge remain available and can contain lower subtopology periods. No boundary specialization $u=0$, $v=0$, or $w=0$ is used.

## Remaining candidate set

After this exclusion, 49 leading-color graphs remain: 20 with all external insertions cofacial and 29 requiring the operator-interior representation. The latter indices are

$$
\begin{gathered}
14,15,16,19,20,22,23,24,47,65,68,75,93,94,95,98,99,100,\\
115,124,132,139,141,142,145,163,166,170,189.
\end{gathered}
$$

For example, graph 14 has the following thirteen massless propagator momenta:

$$
\begin{gathered}
\ell_a,\ \ell_b,\ \ell_a-\ell_c,\ \ell_c,\
\ell_a-\ell_d-p_1,\ -\ell_c+\ell_d+p_1,\\
-\ell_b-\ell_d+p_2+p_3,\ -\ell_c+p_1,\ \ell_d,\
\ell_b-p_3,\ -\ell_d+p_2,\\
\ell_a+\ell_b,\ -\ell_a-\ell_b+p_1+p_2+p_3.
\end{gathered}
$$

Its leading-color coefficient is nonzero. The machine record supplies its precise master-numerator combination, avoiding an arbitrary scalar numerator. It is a physical topology to examine, not an established elliptic example.

The subsequent [graph-14 calculation](four-loop-graph14-cut.md) evaluates that actual numerator on regular cut branches and obtains logarithmic forms. It also resolves a nonzero composite residue near an excess-dimensional component; zero numerator restriction alone would have missed it. The analyzed components do not carry an elliptic absolute period, while excluded strata, relative boundaries, and the full graph sum remain open.

In four dimensions, thirteen independent propagator constraints on four loop momenta would leave a three-dimensional cut variety. Therefore a generic four-loop maximal-cut search here is not automatically a one-dimensional elliptic-curve problem. Further genuine residues, a fibration of the cut differential, or a Picard–Fuchs analysis are needed to expose its relevant period. Producing an elliptic curve by an arbitrary slice of a higher-dimensional variety would not establish that the physical differential has a non-MPL component.

The next calculation must retain the full numerator on the cut, aggregate all source terms that support that cut, and show a nonzero pairing with a non-unipotent period class after the relevant external restriction. Generalized-gauge freedom is another reason why a numerator coefficient of one ancillary graph is insufficient. If such a class first survives at four loops while lower-loop observables are MPLs, the fixed BDS-like conversion, built from lower-loop products and constants, cannot cancel its non-MPL kinematic monodromy. No such surviving class is established by this inventory.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/four-loop-ff-cut-inventory.py
```

The script writes [four-loop-ff-cut-inventory.json](four-loop-ff-cut-inventory.json), retaining every exact color polynomial, graph edge, bridge channel, propagator list, momentum seed, and master-numerator expression. The calculation uses only small ribbon permutations and graph tests; it does not evaluate any four-loop integral or repeat the completed three-loop source calculation.

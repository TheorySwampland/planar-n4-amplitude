# Cluster geometry and the coefficient gap

The cluster construction supplies a precise correspondence of kinematics and symbol spaces. It does not select the physical coefficients. In particular, there are two explicit independent families of integrable symbols at every even weight at least four that obey the alphabet, dihedral symmetry, first-entry condition, final-entry condition, and the pair-adjacency conditions considered below. This is an obstruction to proving the physical conjecture from those conditions alone, not a counterexample to the conjecture.

The algebraic statements below have complete derivations. The small-weight dimension calculation is exact but has not received an independent review. Neither result establishes all-loop MPL representability or the finite restriction of the QFT observable.

## Source boundary

The supplied [original duality paper](../input/arxiv-2112.06243v2/source/letter.tex), in the equation labels `eq:amplitude_letters`, `abcuvw`, `eq: letter identification`, `eq:amp_two_loop`, `eq:ff_two_loop` and the section `Implications`, specifies the letter map, the two-loop symbols and the adjacency rules used here.

The supplied [cluster paper](../input/arxiv-2609.04839v1/source/manuscript.tex), sections 2, 4.1, 4.2 and 5, establishes the cluster realization of the map. Its four-point parity-folded map is two commuting mutations followed by node relabelling. It exchanges the double-collinear three-point form-factor boundary and the parity-folded triple-collinear six-point amplitude boundary. The paper's conclusion distinguishes candidate alphabets from the observable- and loop-dependent letters that actually occur. A symmetry of this cluster geometry is not an asserted Ward identity for the integrated observable.

## Positive chamber

Write the form-factor variables as \(u,v,w>0\), \(u+v+w=1\), and the amplitude variables as \(x,y,z\). Let

\[
D=(1-u)(1-v)(1-w),\qquad
(x,y,z)=\left(\frac{vw}{(1-v)(1-w)},\frac{uw}{(1-u)(1-w)},\frac{uv}{(1-u)(1-v)}\right).
\]

A direct identity gives

\[
K:=1-x-y-z=\frac{2uvw}{D}>0,
\qquad xyz=\frac{u^2v^2w^2}{D^2},
\qquad K^2=4xyz.
\]

The map therefore takes the simplex to the chamber

\[
V=\{x,y,z>0:\ (1-x-y-z)^2=4xyz,\ 1-x-y-z>0\}.
\]

It has the rational inverse

\[
u=\frac{K}{K+2x},\qquad
v=\frac{K}{K+2y},\qquad
w=\frac{K}{K+2z}.
\]

For the converse, set \(d=2x/K\), \(e=2y/K\), \(f=2z/K\). Then \(def=2/K=d+e+f+2\), which is equivalent to

\[
\frac1{1+d}+\frac1{1+e}+\frac1{1+f}=1.
\]

Thus the inverse lies in the simplex, and \(vw/[(1-v)(1-w)]=1/(ef)=K^2/(4yz)=x\), with cyclic analogues. All denominators are strictly positive. The maps are rational inverses on these open real chambers, so neither map has a coordinate singularity there.

This proves a regular parametrization of the relevant discriminant chamber. It does not prove that an arbitrary-loop integrated amplitude is finite on that chamber: the absence of a coordinate singularity is weaker than the absence of a singularity of the observable.

## Letter transformation

Use the original paper's letters

\[
(a,b,c)=\left(\frac{u}{vw},\frac{v}{wu},\frac{w}{uv}\right),\qquad
(d,e,f)=\left(\frac{1-u}{u},\frac{1-v}{v},\frac{1-w}{w}\right).
\]

For the identically defined hatted letters in \(x,y,z\), substitution gives

\[
(\hat a,\hat b,\hat c,\hat d,\hat e,\hat f)
\longmapsto(d^2,e^2,f^2,a,b,c).
\]

For example,

\[
\frac{x}{yz}=\frac{(1-u)^2}{u^2}=d^2,
\qquad
\frac{1-x}{x}=\frac{u}{vw}=a.
\]

The resulting map of rational logarithmic-letter spaces is invertible, with determinant \(-8\) in the displayed orders. The inverse sends \(a\mapsto\hat d\) and \(d\mapsto\tfrac12\hat a\) in logarithmic notation, cyclically. A word with \(r\) letters among \(\hat a,\hat b,\hat c\) acquires the factor \(2^r\) on pullback.

There is no hidden multiplicative relation among \(a,b,c,d,e,f\) on the simplex. Indeed, \(u,v,w,1-u,1-v,1-w\), after \(w=1-u-v\), are six distinct irreducible linear polynomials in \(\mathbb Q[u,v]\), up to nonzero constants. Their multiplicative classes are independent. The exponent matrix from them to \(a,b,c,d,e,f\) has determinant \(-4\), so the latter classes are also independent over \(\mathbb Q\). This supplies a reduced letter basis in which different tensor words are independent before integrability is imposed.

## Integrability and reversal

For a symbol \(T=\sum c_{i_1\ldots i_n}\ell_{i_1}\otimes\cdots\otimes\ell_{i_n}\), integrability at adjacent positions \(j,j+1\) requires the sum with those positions replaced by \(d\log\ell_{i_j}\wedge d\log\ell_{i_{j+1}}\) to vanish. Pullback preserves this condition because it commutes with the exterior derivative and wedge product. Reversal also preserves it: reversal reverses the remaining tensor factors and changes the sign of the wedge. The inverse kinematic map gives the converse.

Consequently, pullback followed by reversal is an isomorphism of the corresponding integrable symbol spaces whenever the assumed letterwise pullback applies. It exchanges the allowed first and final letter subspaces. The original paper's amplitude pair exclusions become the form-factor exclusions

\[
de,ed,df,fd,ef,fe,ad,da,be,eb,cf,fc.
\]

Here a juxtaposed pair denotes adjacent tensor slots. These exclusions are closed under reversal. The dihedral action commutes with the map. This explains why all these structural constraints are compatible with antipodal duality. An isomorphism of allowed spaces does not identify a selected element in one space with a selected element in the other.

## Explicit ambiguity at every loop above one

Let \(\operatorname{Orb}\) denote the sum over the six distinct \(D_3\simeq S_3\) images, where the group permutes \(a,b,c\) and simultaneously \(d,e,f\). For \(n\ge2\), define

\[
T_n=\operatorname{Orb}(a^{\otimes(n-1)}\otimes e),\qquad
U_n=\operatorname{Orb}(a\otimes e^{\otimes(n-1)}).
\]

Both are dihedrally invariant, have first entry in \(a,b,c\), final entry in \(d,e,f\), and obey every pair exclusion above. Their integrability follows from the elementary identities

\[
ef=1+a,\qquad ac=(1+e)^2
\]

and their cyclic images. More explicitly, the standard classical-polylogarithm symbol yields

\[
T_n=-\operatorname{rev}\mathcal S\!\left[\sum_{a,b,c}\operatorname{Li}_n(-a)\right],
\qquad
U_n=-2\mathcal S\!\left[\sum_{d,e,f}\operatorname{Li}_n(-d)\right].
\]

The sums range over the indicated three letters. Thus these examples are MPL symbols, not merely formal solutions of sampled integrability equations. If desired, the first family has the explicit positive-real integral representation

\[
T_n=\mathcal S\!\left[\sum_{a,b,c}H_n(a)\right],\qquad
H_n(a)=\frac1{(n-1)!}\int_0^a\frac{\log^{n-1}t}{1+t}\,dt.
\]

The integral is convergent for \(a>0\) and is a combination of logarithms and classical polylogarithms.

At \(n=2\), \(T_2=U_2\). For every \(n\ge3\), their word supports are disjoint: a word in \(T_n\) has \(n-1\) letters from \(a,b,c\), whereas one in \(U_n\) has only one. The reduced letter basis above therefore proves their linear independence. At every loop \(L\ge2\), the listed homogeneous conditions leave at least two independent weight-\(2L\) symbols and cannot determine their relative coefficient.

The physical two-loop symbol supplied in the original paper is

\[
\mathcal S(F_3^{(2)})=2T_4+4U_4.
\]

Its relative coefficient is additional physical information. Choosing a different linear combination would retain the structural constraints listed here, but would not be the independently defined physical form factor. No alternate physical observable is being proposed.

## Exact dimension calculation

[cluster-dimension.py](cluster-dimension.py) imposes precisely the alphabet, first entry, final entry, \(D_3\) invariance, pair exclusions, and integrability used above. It multiplies each rational \(d\log\) wedge by \(u v w(1-u)(1-v)(1-w)\), which is nonzero on the simplex, and equates every coefficient of the resulting polynomial in \(u,v\). The nullspace is computed over \(\mathbb Q\). No point sampling is used.

| Weight | Allowed word count | Dihedral orbit count | Integrable dimension |
| --- | ---: | ---: | ---: |
| 2 | 6 | 1 | 1 |
| 4 | 102 | 17 | 8 |
| 6 | 1830 | 305 | 51 |

The complete bases, in orbit-sum notation, are in [cluster-dimension.json](cluster-dimension.json). The environment used SymPy 1.14.0 and python-flint 0.9.0. The reproduction command from the repository root is:

```sh
uv run --with sympy==1.14.0 --with python-flint==0.9.0 python research/antipodal-amplitude-duality/work/cluster-dimension.py 2 4 6
```

These dimensions do not include all physical bootstrap conditions: multi-entry constraints, collinear/OPE data, and other dynamical input can reduce them. The explicit all-weight two-family ambiguity already suffices for the narrow conclusion about the listed structural constraints.

## Consequence for the research direction

The geometry is strong enough to transfer a symbol once it is known and to transfer compatible structural constraints. A proof needs a mechanism selecting corresponding coefficients of the independently defined observables. Possible mechanisms include an intertwining of discontinuity and differential equations, a relation between their flux-tube expansions, or an integrated four-point form-factor symmetry whose two boundary limits give the target relation. The cluster automorphism alone supplies none of these dynamical statements, and imposing antipodal symmetry as an extra bootstrap axiom would assume the desired coefficient relation.

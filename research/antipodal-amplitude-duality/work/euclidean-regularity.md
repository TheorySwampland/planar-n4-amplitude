# Finite Euclidean restriction

The finite-restriction requirement can be separated from the unresolved MPL and antipodal-identity requirements. Every point of the specified simplex admits a four-dimensional complex massless momentum realization with **all nonzero planar channel invariants strictly negative**. A locally uniform sector-decomposition argument then gives holomorphic Laurent coefficients there. With the standard generic infrared finiteness of the prescribed BDS-like quotient, its finite coefficient extends to the discriminant surface at every fixed loop order.

This is a perturbative regularity result under the usual dimensionally regulated Feynman-graph definition and generic BDS-like infrared cancellation. It makes no MPL, symbol-alphabet, or antipodal-duality assumption. The application and the explicit lift below are derivations in this exploration and await independent review.

## Perturbative input

The required standard framework is the following:

* At a fixed loop order the normalized observable is a finite sum of dimensionally regulated Feynman graphs, with local polynomial numerator insertions and massless propagators. Scaleless graphs are assigned zero in dimensional regularization.
* The leading-color six-point amplitude has a planar disk representation with its external legs on the boundary in their color order. Work with the original tensor graphs, or their parametric Gaussian integration, so no inverse external Gram determinant is introduced by a chosen tensor-reduction basis.
* The specified BDS-like quotient is infrared finite at generic physical kinematics. Its subtraction coefficients have regular Euclidean Laurent coefficients when the nonzero channel invariants are negative. This is the ordinary generic finiteness implicit in the problem's finite-ratio definition, not an assumed finite restriction at the discriminant.

An explicit all-loop formula for the anomalous dimensions is unnecessary. No claim that the full finite amplitude is an MPL is included in these inputs.

For the analytic step, [Bogner and Weinzierl, *Periods and Feynman integrals*, arXiv:0711.4863v2, sections 4–5](https://arxiv.org/html/0711.4863v2) permits negative or zero invariants and boundary zeros in the parametric polynomials. Its constructive proof extracts Laurent coefficients as absolutely convergent integrals after sector decomposition and endpoint Taylor subtraction. The theorem's rational-value condition concerns the additional conclusion that the numbers are periods; the local analyticity argument below uses the integral construction and positivity, without requiring rational external invariants. The [terminating sector-decomposition construction, arXiv:0709.4092v2, sections 2–4](https://arxiv.org/html/0709.4092v2), supplies the spanning-forest form of the Symanzik polynomial and a finite monomialization procedure.

## All-negative six-point lift

Let \((x,y,z)=\phi(u,v,w)\), with \(u,v,w>0\), \(u+v+w=1\), and put

\[
a=\sqrt{x},\qquad b=\sqrt{y},\qquad c=\sqrt{z}.
\]

Use the positive square roots. The lower discriminant chamber established in [cluster-route.md](cluster-route.md) gives

\[
0<a,b,c<1,\qquad a^2+b^2+c^2+2abc=1.
\tag{1}
\]

Fix a positive mass scale and set it to one in the following formulas. Specify the six adjacent and three independent triple invariants by

\[
s_i=(p_i+p_{i+1})^2=-(a,b,c,a,b,c)_i,
\qquad
t_i=(p_i+p_{i+1}+p_{i+2})^2=-1,
\tag{2}
\]

where \(t_{i+3}=t_i\). Their cross ratios are

\[
\frac{s_1s_4}{t_1t_3}=a^2=x,\qquad
\frac{s_2s_5}{t_2t_1}=b^2=y,\qquad
\frac{s_3s_6}{t_3t_2}=c^2=z.
\]

It remains to prove that these invariants actually come from massless four-dimensional momenta. Introduce cyclic dual distances \(D_{ij}\): distance zero or one has value zero, distance two has value \(s_i\), distance three has value \(t_i\), and distance four is the reversed distance-two value. Define

\[
G_{ij}=D_{i,j+1}+D_{i+1,j}-D_{ij}-D_{i+1,j+1}.
\tag{3}
\]

This is the candidate matrix \(G_{ij}=2p_i\!\cdot p_j\). It is symmetric, has zero diagonal, and satisfies \(G\mathbf1=0\). Direct polynomial calculation gives the determinant of its first five rows and columns:

\[
\det G_{[1,5]}=-2\bigl(a^2+b^2+c^2+2abc-1\bigr)P,
\]

\[
P=a^2+b^2+c^2-2ab-2bc-2ca+2a+2b+2c-3.
\tag{4}
\]

On (1),

\[
P=-2\bigl[(1-a)(1-b)(1-c)+2abc\bigr]<0.
\tag{5}
\]

The five-by-five block has rank exactly four. Its determinant vanishes by (1), while its derivative with respect to \(a\), evaluated on (1), is \(-4(a+bc)P\ne0\); hence some four-by-four cofactor is nonzero. The whole matrix has rank at most four: if a symmetric six-by-six matrix with null vector \(\mathbf1\) had rank five, its adjugate would be a nonzero multiple of \(\mathbf1\mathbf1^T\), contradicting the vanishing principal cofactor in (4). Consequently \(\operatorname{rank}G=4\) everywhere on the open simplex.

Every complex symmetric rank-four matrix factors as \(G=2P_0^T\eta P_0\), with \(P_0\) of row rank four and \(\eta\) a nondegenerate complexified Minkowski metric. Its columns supply the desired \(p_i\). The diagonal condition gives \(p_i^2=0\); \(G\mathbf1=0\) and full row rank give \(\sum_i p_i=0\). Formula (3) recovers the specified pair and triple invariants. Thus (2) is a genuine complex four-dimensional momentum configuration, not an unconstrained choice of nine Mandelstam variables.

At \(u=v=w=1/3\), one has \(a=b=c=1/2\) and the nonzero eigenvalues of \(G\) have signature \((2,2)\). The rank is constant over the connected simplex, so a real split-signature realization is also possible throughout. Complexification converts it to the standard Minkowski bilinear form. Real Euclidean null momenta are neither needed nor asserted: the Euclidean branch is defined by the signs of the invariant coefficients in the Feynman-parameter integral.

All adjacent invariants in (2) are nonzero. Therefore all adjacent angle and square brackets are nonzero in any spinor factorization. For example, choosing the negative-helicity pair \((1,2)\) makes the Parke–Taylor MHV tree component nonzero and regular. Generic reference spinors give a regular local polarization projection. The normalized scalar ratio therefore has no tree-normalization singularity at this lift.

## Planar two-forest coefficient

For a massless connected graph, the second Symanzik polynomial is

\[
\mathcal F(\alpha)=\sum_{T_1\sqcup T_2}
\left[-\left(\sum_{i\in T_1}p_i\right)^2\right]
\prod_{e\notin T_1\cup T_2}\alpha_e.
\tag{6}
\]

In a disk-planar graph with external vertices on the boundary, the two connected trees cannot contain interlacing external sets. If boundary vertices \(i,k\) belong to the first tree and \(j,l\) to the second in cyclic order \(i,j,k,l\), the first tree contains a path from \(i\) to \(k\), while the second contains a disjoint path from \(j\) to \(l\). The Jordan separation property of the disk forbids these disjoint interlacing connections. A bipartition of a cyclically ordered set is noninterlacing exactly when each nonempty part is a consecutive arc, up to exchanging the parts.

Hence every nonzero coefficient of (6) is minus a consecutive-channel invariant. For six massless legs these are precisely the adjacent pair and triple invariants in (2), with longer arcs replaced by their complements. Singleton or empty/full subsets give identically zero coefficients. The nonzero coefficients are therefore strictly positive at the lift and remain in the right half-plane in a sufficiently small complex neighborhood. Their monomial support does not change on the discriminant surface.

This argument uses the planar graph representation of the amplitude. It should not be applied without justification to an arbitrary nonplanar six-point integral whose forest partitions can be nonconsecutive.

## Local analyticity lemma

Consider a parametric graph integral at fixed loop order, with zero coefficients enforced by masslessness kept identically zero. Suppose all remaining coefficients of its Symanzik polynomial are strictly positive at a chosen point. Then every coefficient of its meromorphic Laurent expansion in the dimensional regulator is locally holomorphic in the nonzero invariant coefficients.

Here is the uniform extension of the sector-decomposition argument. Choose a small complex neighborhood in which each nonzero polynomial coefficient has positive real part bounded below. Use a terminating monomialization determined by the fixed monomial support. Each sector polynomial takes the form of a monomial times a unit with a positive constant term. The real part of this unit is bounded below uniformly on the compact parameter cube and on a smaller external neighborhood. The first Symanzik polynomial is independent of the external kinematics and has the same property after its monomial is removed.

The remaining integrand, including polynomial numerator insertions, is holomorphic in the external parameters. Endpoint Taylor subtraction extracts regulator poles whose denominators depend only on sector exponents, not on external kinematics. At each fixed Laurent order the residual integrands are bounded uniformly by finite sums of products of integrable endpoint powers and powers of \(|\log\alpha_i|\). Parameter integration is therefore holomorphic, by dominated holomorphic integration. Finite sums over sectors preserve this property.

This reasoning permits the ordinary soft and collinear boundary zeros responsible for dimensional poles. It excludes a new kinematic singularity when the external Gram relation (1) is imposed, because no coefficient support changes and no sector unit loses its uniform nonzero bound. It applies separately at each loop order; no bound uniform in the number of loops is required. Scaleless graphs, whose parametric scale polynomial vanishes identically, are handled separately as zero by the dimensional-regularization convention.

## Infrared subtraction and restriction

At fixed loop order, a formal quotient with tree coefficient one uses only finitely many sums and products of Laurent coefficients. The BDS-like subtraction is regular in the same Euclidean neighborhood: its infrared logarithms have nonzero negative channel arguments, and its finite one-loop conversion is regular there. Its formal inverse introduces no kinematic denominator through a vanishing tree coefficient.

The normalized raw graph coefficients and subtraction coefficients consequently yield locally holomorphic coefficients for every Laurent power of the quotient. At generic physical kinematics its negative Laurent coefficients vanish by the standard infrared cancellation. They therefore vanish at the lift as well, by continuity along generic physical configurations approaching it, or the identity theorem on the physical kinematic germ. Cancellation need not be asserted for arbitrary independent values of the auxiliary nine Mandelstam variables.

Such generic physical approximations are available at the lift: the on-shell conservation variety is smooth when the nonzero momenta span four dimensions. Indeed, a linear dependence among the gradients of \(p_i^2=0\) and \(\sum_i p_i=0\) would require one vector to be proportional to every \(p_i\), impossible for a spanning set. The all-negative real parts of the nonzero channel invariants are an open condition. Local nonzero Gram minors also permit regular momentum and helicity coordinates without a Gram-pole tensor basis.

The finite \(\epsilon^0\) quotient coefficient is thus holomorphic at the lift. Its restriction along the analytic family (2), with \(a,b,c\) chosen as positive analytic roots on the simplex, exists and is finite at every point. This establishes the required Euclidean finite restriction under the stated perturbative inputs. Different branches away from the Euclidean chamber are outside this argument; it does not address the physical-sheet self-crossing divergence discussed in the original duality paper.

## Three-point form factor

The same argument also establishes ordinary Euclidean regularity of the three-point finite form factor. Set

\[
q^2=-1,\qquad s_{12}=-u,\qquad s_{23}=-v,\qquad s_{13}=-w,
\qquad u+v+w=1.
\]

The three massless momenta have a nondegenerate three-by-three Gram matrix, with determinant \(-2uvw\), and admit a complex four-dimensional realization with \(q=p_1+p_2+p_3\). Treat the operator insertion as an external momentum \(-q\) at a local vertex. Every subset invariant of \(p_1,p_2,p_3,-q\) is either zero, \(q^2\), or one of the three pair invariants. Therefore every nonzero forest coefficient is positive, even for nonplanar integral topologies occurring in a planar-color form factor. The same local Laurent-coefficient and subtraction argument applies.

## Consequence and reproduction

Within standard perturbative QFT and generic BDS-like infrared finiteness, the finite Euclidean restriction is not an additional dynamical obstacle to the antipodal conjecture. The remaining demands are the all-loop restricted MPL representation and the equality of maximal symbols. Analyticity of parametric integrals does not imply either one: elliptic periods can also be locally holomorphic in this region.

[euclidean-lift.py](euclidean-lift.py) constructs (3), verifies the determinant factorization and sign-factor identity symbolically, and reports the symmetric-point rank and inertia:

```sh
uv run --with sympy==1.14.0 python research/antipodal-amplitude-duality/work/euclidean-lift.py
```

The source theorem assumptions, the uniform analyticity argument, and the physical subtraction step are stated above rather than delegated to that finite algebraic check. This regularity result has not received independent review.

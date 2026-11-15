# Physical graph-14 cut

A regular three-dimensional branch of the actual four-loop form-factor graph 14 has an exact rational parametrization and a unit logarithmic cut form. Including its complete supplied numerator and the thirteen-propagator residue Jacobian gives

\[
\boxed{\Omega_{14}^{\rm cut}
=d\log L\wedge d\log(M+1)\wedge
d\log\frac{r-1}{r-m},\qquad
m=\frac{1+B+M}{1+L+M}.}
\tag{1}
\]

Thus this branch does not supply a non-unipotent absolute maximal-cut period. This is an explicit physical numerator calculation, rather than a conclusion from scalar topology or a one-dimensional slice. It does not classify every cut branch, prove that the uncut graph is MPL, or determine the summed observable. Excess-dimensional components are also present and require a different residue treatment.

The exact calculation is [four-loop-graph14-cut.py](four-loop-graph14-cut.py), with the parametrization, Jacobian, and certificates in [four-loop-graph14-cut.json](four-loop-graph14-cut.json). It uses the numerator extracted independently in [four-loop-graph14-numerator.md](four-loop-graph14-numerator.md) from the actual color-kinematics integrand. The source and physical graph selection are documented in [four-loop-ff-cut-inventory.md](four-loop-ff-cut-inventory.md).

## Kinematic chart

Represent a complex four-vector by a two-by-two spinor matrix, with

\[
p^2=\det p,\qquad 2p\cdot k=\det(p+k)-\det p-\det k.
\]

Fix the nonzero overall scale \(s_{12}=1\) and choose

\[
p_1=\begin{pmatrix}1&0\\0&0\end{pmatrix},\quad
p_2=\begin{pmatrix}0&0\\0&1\end{pmatrix},\quad
p_3=\begin{pmatrix}B&C\\B&C\end{pmatrix}.
\]

Then \(s_{23}=B\), \(s_{13}=C\), and \(q^2=1+B+C\). The open-simplex variables are \((u,v,w)=(1,B,C)/(1+B+C)\); no special symmetric external point is imposed. The spinor matrices are complex algebraic coordinates and need not be real positive-energy loop momenta.

Write \(D=1+L+M\). On the selected cut branch the four loop momenta are

\[
\begin{aligned}
a&=\begin{pmatrix}(1+B+M)/D&(C-M)/D\\0&0\end{pmatrix},\\
b&=L\begin{pmatrix}(1+B+M)/D&(C-M)/D\\(1+B+M)/D&(C-M)/D\end{pmatrix},\\
c&=\begin{pmatrix}r&(M-C)(r-1)/(L-B)\\0&0\end{pmatrix},\\
d&=\begin{pmatrix}0&0\\(L-B)(1+M)/(DM)&(M-C)(1+M)/(DM)\end{pmatrix}.
\end{aligned}
\tag{2}
\]

Every one of the thirteen actual propagator determinants vanishes identically:

\[
a^2,b^2,(a-c)^2,c^2,(a-d-p_1)^2,(d+p_1-c)^2,
(p_2+p_3-b-d)^2,(p_1-c)^2,d^2,(b-p_3)^2,
(p_2-d)^2,(a+b)^2,(q-a-b)^2.
\tag{3}
\]

The three parameters \(L,M,r\) are independent on a generic open chart. At \((B,C,L,M,r)=(2,3,5,7,11)\), the full thirteen-by-sixteen constraint Jacobian has rank thirteen. Hence (2) describes an open regular three-dimensional component, not an arbitrary slice of a higher-dimensional component.

For a constructive derivation, first write

\[
c=\begin{pmatrix}r&s\\0&0\end{pmatrix},\quad
d=\begin{pmatrix}0&0\\t&-st/(1-r)\end{pmatrix},\quad
a=\begin{pmatrix}m&s(1-m)/(1-r)\\0&0\end{pmatrix},\quad
b=\begin{pmatrix}x&y\\x&y\end{pmatrix}.
\]

Ten cut equations are already solved. The equations \((p_2+p_3-b-d)^2=0\) and \(q^2-2q\cdot(a+b)=0\) are linear in \(x,y\). After solving them, the remaining equation \((a+b)^2=0\) has a numerator linear in \(t\), so it admits a rational solution. Setting \(k=s/(r-1)\), \(b=L(a_{11},a_{12};a_{11},a_{12})\), and \(M=C+k(L-B)\) gives precisely (2). No discriminant square root or elliptic equation is introduced.

## Numerator and residue

The actual graph numerator is the sum of eleven prescribed master substitutions. Its generic-dimensional restriction to the thirteen propagator equations has 56 monomials. On (2) it becomes

\[
N_{14}=-\frac{(B-L)^2(C-M)^2(M+1)[(B+C)M+C]}{M D^3}.
\tag{4}
\]

It is independent of \(r\) and nonzero generically. Replacing it by one or by a single master numerator would change the cut.

The scalar thirteen-fold residue, in the orientation recorded by the script, is

\[
\Omega_{\rm scalar}^{\rm cut}
=\frac{M D^3\,dL\wedge dM\wedge dr}
{L(B-L)(C-M)^2(M+1)^2(r-1)[(B+C)M+C]
[Dr-(1+B+M)]}.
\tag{5}
\]

The transverse determinant is derived by successive two-by-two cut Jacobians and a final linear Schur complement. The script also computes the full selected thirteen-by-thirteen determinant directly at the regular rational point above, finding \(-2217984000/371293\), and checks exact agreement with the derived expression. This check fixes the displayed orientation; the symbolic factorization follows from the sequential elimination.

Multiplying (4) and (5) cancels the nonphysical double factors and gives

\[
\Omega_{14}^{\rm cut}
=\frac{L-B}{L(M+1)(r-1)[Dr-(1+B+M)]}
\,dL\wedge dM\wedge dr.
\]

Since \(1-m=(L-B)/D\), this is exactly (1). Terms in the total differential of \(m(L,M)\) disappear upon wedging with \(d\log L\wedge d\log(M+1)\). The script checks this as a rational differential-form identity, not only numerically.

The change \(R=(r-1)/(r-m)\) is birational, with \(r=(Rm-1)/(R-1)\). On this chart the cut differential is simply \(d\log L\wedge d\log(M+1)\wedge d\log R\). Its ordinary compact torus residues are constant integer multiples of \((2\pi i)^3\), up to the common cut normalization. There is no elliptic absolute period carried by this differential on this regular branch. Relative cycles with extra boundaries and other cut components have not been identified by that statement.

Parity gives a second regular branch without another elimination. The map

\[
X\mapsto \operatorname{diag}(1,B/C)\,X^T\,
\operatorname{diag}(1,C/B)
\]

fixes all three external matrices, preserves every scalar product, and therefore preserves the physical numerator and the cut equations. Applied to (2), it produces the opposite-chirality branch with the same logarithmic form, up to the induced orientation.

## Excess component

The all-propagator cut is not globally a transverse complete intersection. For arbitrary \(z,h,\rho,\sigma\), the matrices

\[
a=\begin{pmatrix}1&z\\0&0\end{pmatrix},\quad
b=\begin{pmatrix}B&Bz\\B&Bz\end{pmatrix},\quad
c=\begin{pmatrix}\rho&\sigma\\0&0\end{pmatrix},\quad
d=\begin{pmatrix}0&h\\0&0\end{pmatrix}
\tag{6}
\]

also solve all thirteen equations. These four free parameters give an excess-dimensional component. At a generic rational benchmark the Jacobian rank is twelve. Thus there is no ordinary transverse thirteen-fold Leray residue at its smooth generic point.

The actual cut numerator belongs to the ideal \((a\cdot p_1,d\cdot p_1)\), so it vanishes on (6). The numerator note records nonzero first derivatives of that generic-dimensional cut polynomial; these are not a replacement for a four-dimensional off-cut analysis. Because the cut Jacobian also degenerates, zero numerator restriction does not by itself prove that all induced or composite residues vanish. A blowup or another resolution of the dependent cut divisors is needed before dismissing that part of the physical integration problem.

There is a second explicit four-dimensional family, recorded in the numerator note, and parity-conjugate families. No complete component classification is claimed here. The regular logarithmic branch and the excess branch demonstrate why neither a scalar graph label nor naive dimension counting suffices for a non-MPL obstruction search.

The [subsequent local resolution](four-loop-graph14-excess.md) evaluates the actual numerator before imposing the last three dependent propagators. It finds a nonzero twelve-fold composite residue near (6), so discarding the component from its zero fully-cut numerator would have been wrong. That residue is cohomologous to a finite sum of four logarithmic wedges after a rational change of coordinates. Its absolute local periods are therefore logarithmic as well, within the stated patch. The calculation uses the full off-cut numerator; the 56-monomial fully-cut polynomial would lose the necessary contact terms.

## Generic chirality scan

The [bounded branch scan](four-loop-graph14-branch-scan.py), recorded in [four-loop-graph14-branch-scan.json](four-loop-graph14-branch-scan.json), goes beyond the displayed branch without claiming a complete primary decomposition. Away from \(d\cdot p_1=0\) and the chosen elimination pivots, there are two representative \((c,d)\) chirality charts and their parity images. Each has two possible chiralities for \(a-c\) and two for \(b\), giving eight representative cases and sixteen including parity.

For every non-identically-zero remaining cut equation in these patches, each irreducible factor is linear in at least one free parameter. This yields 17 rational branch records. Twelve have exact nonzero actual-numerator evaluations and rank-thirteen Jacobian witnesses; five have a symbolically zero numerator. These are patch records, not an asserted count of distinct global components. One additional case makes the remaining equation identically zero, giving a four-dimensional rational excess component with zero numerator and a rank-twelve Jacobian witness. Its \(d\cdot p_1\) need not vanish, so excess dimension is not confined to family (6).

The exact equations, rational solutions, excluded pivot factors, and witnesses are stored per case. A nonzero rational-point numerator value proves generic nonvanishing on that rational branch; the zero claims instead use exact substitution. The scan does not compute every branch's residue form. Rationality of these open cut varieties alone is weaker than the explicit logarithmic differential (1), and loci excluded by the chosen patches still require separate treatment.

## Physical scope

Graph 14 is the only supplied topology with this graph-labelled complete propagator support, even after external permutations, and its leading-color coefficient and symmetry factor are both one. Nevertheless, branch-specific composite cut coincidences, generalized-gauge relations, and the sum over the full physical integrand still matter when interpreting a period. The numerator supplied in the source fixes one generalized-gauge representative.

The result excludes a non-unipotent absolute maximal-cut period on the two displayed regular parity-related branches. It does not exclude non-MPL behavior from other branches, partial cuts, dimensional-regulator components, or the uncut integral. It therefore narrows a real physical candidate without being a counterexample to, or proof of, the all-loop MPL proposition.

```sh
uv run research/antipodal-amplitude-duality/work/four-loop-graph14-numerator.py
uv run research/antipodal-amplitude-duality/work/four-loop-graph14-cut.py
uv run research/antipodal-amplitude-duality/work/four-loop-graph14-branch-scan.py
uv run research/antipodal-amplitude-duality/work/four-loop-graph14-excess.py
```

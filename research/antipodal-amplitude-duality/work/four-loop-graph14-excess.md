# Resolved graph-14 excess residue

The actual graph-14 numerator does not remove the dependent cut at a generic point of the displayed four-dimensional excess component. A ten-propagator cut leaves a double pole in one normal coordinate and a simple pole in the other. Its twelve-fold composite residue is nonzero, but its differential reduces exactly to a finite sum of four logarithmic wedge products modulo an exact rational form. This local composite cut therefore supplies no non-unipotent absolute period in the chosen graph representative.

The calculation uses the full eleven-term master-numerator combination before imposing the three remaining propagators. Substituting the previously computed thirteen-cut numerator would lose contact terms and give the wrong residue. The reproducible calculation and full rational coefficients are [four-loop-graph14-excess.py](four-loop-graph14-excess.py) and [four-loop-graph14-excess.json](four-loop-graph14-excess.json). The regular cut and the excess family are described in [four-loop-graph14-cut.md](four-loop-graph14-cut.md).

## Ten-cut chart

Use the same external matrices and squared-norm convention as the regular cut:

\[
p_1=\begin{pmatrix}1&0\\0&0\end{pmatrix},\quad
p_2=\begin{pmatrix}0&0\\0&1\end{pmatrix},\quad
p_3=\begin{pmatrix}B&C\\B&C\end{pmatrix},\qquad p^2=\det p.
\]

On the ten-cut chart set

\[
a=\begin{pmatrix}m&n\\0&0\end{pmatrix},\quad
b=\begin{pmatrix}B&Bn/m\\B&Bn/m\end{pmatrix},\quad
c=\begin{pmatrix}r&s\\0&0\end{pmatrix},\quad
d=\begin{pmatrix}0&h\\0&D\end{pmatrix}.
\tag{1}
\]

This solves propagators 1, 2, 3, 4, 7, 8, 9, 10, 11, and 12 in the source ordering. The remaining three are

\[
E=(1-r)D,\qquad F=-(m-1)D,\qquad
I=(1-m)\left(1+C-\frac{Bn}{m}\right).
\tag{2}
\]

The generic excess component is \(D=0,m=1\). Work away from \(r=1\), \(1+C-Bn=0\), and the displayed Jacobian divisors. The three original cut conditions now have only two independent normal coordinates. There is no transverse thirteen-fold residue at this generic point, but a composite residue in these two normals after the ten-cut operation is well defined.

In the ordered cut convention used by the script, the ten-cut transverse determinant is

\[
J_{10}=s h B(Bn-Cm)(rn-ms)(1-D+h).
\tag{3}
\]

It follows from the four two-by-two chirality Jacobians \(s,-h,By-Cx,rn-ms\), followed by the two-by-two Jacobian of \((p_2+p_3-b-d)^2\) and \((a+b)^2\) in \((x,y)\). The latter is \(-m(1-D+h)\), and substituting \(x=B,y=Bn/m\) gives (3). The product identity is checked exactly.

## Actual normal order

For efficient polynomial evaluation put \(n=mz\), but retain the fixed-\(n\) chart when defining the normal residue. The full numerator on (1) has 342 monomials. With \(\eta=m-1\), its only normal bidegrees \((\deg_D,\deg_\eta)\) are

\[
(0,1),\quad(0,2),\quad(1,1),\quad(1,2).
\]

In particular \(N_{10}\) has an exact factor \(\eta\), and has no overall factor \(D\). An exact polynomial decomposition is

\[
N_{10}=I\,P+D\eta\,Q,
\tag{4}
\]

with the explicit polynomials \(P,Q\) stored in the JSON. The first term is a contact term with respect to the uncut propagator \(I\). It must be retained here because the remaining propagator divisors are dependent. Thus the full-cut ideal certificate \(N_{14}\in(a\cdot p_1,d\cdot p_1)\) does not determine this composite residue.

Since \(EFI=(1-r)D^2\eta^2(1+C-Bn/m)\), the six-form after the ten cut has a generic \(D^{-2}\eta^{-1}\) term. Its local residue coefficient is

\[
\mathcal R=
\left.\partial_D\partial_m
\frac{N_{10}}{J_{10}(1-r)(1+C-Bn/m)}
\right|_{D=0,m=1,n=z}.
\tag{5}
\]

For the orientation \(dh\wedge dr\wedge ds\wedge dz\), up to the common choice of cut orientation, it has the form

\[
\Omega_{\rm exc}
=\frac{\alpha(B,C,z)h+\beta(B,C,z)}
{B h(h+1)^2s(r-1)(Bz-C)(rz-s)(Bz-C-1)}
\,dh\wedge dr\wedge ds\wedge dz.
\tag{6}
\]

The numerator of (6) has 75 monomials. Both \(\alpha\) and \(\beta\) have degree at most two in \(z\), and contain no \(r,s\). At \((B,C,z,r,s,h)=(2,3,5,11,13,7)\),

\[
\mathcal R=\frac{170408843}{64723276800}\ne0.
\]

This verifies that numerator vanishing on the excess locus cannot be used to discard the resolved residue. Its coefficients depend on the specified generalized-gauge representative; the result is not asserted to be the full physical composite cut after all graph contributions.

## Logarithmic reduction

The double \(h\)-pole in (6) is exact modulo logarithmic terms:

\[
\frac{\alpha h+\beta}{h(h+1)^2}\,dh
=\beta\,d\log\frac h{h+1}
-(\alpha-\beta)\,d\frac1{h+1}.
\tag{7}
\]

After wedging with \(dr\wedge ds\wedge dz\), the second term is an exact rational four-form. Derivatives of its coefficient in \(r,s,z\) vanish in that wedge. External kinematics are held fixed in this fiberwise statement.

Next set

\[
R=\frac{r-1}{r-s/z},\qquad S=\frac{s}{z-s}.
\]

The exact two-form Jacobian is

\[
\frac{dr\wedge ds}{s(r-1)(rz-s)}
=\frac1z\,d\log R\wedge d\log S
\quad\text{modulo terms containing }dz.
\tag{8}
\]

The latter terms disappear in (6). The remaining rational one-form is

\[
\frac{\beta(B,C,z)}{Bz(Bz-C)(Bz-C-1)}\,dz
=c_0\,d\log z
+c_1\,d\log\left(z-\frac CB\right)
+c_2\,d\log\left(z-\frac{C+1}{B}\right),
\tag{9}
\]

where

\[
c_0=\frac{\beta(B,C,0)}{BC(C+1)},\qquad
c_1=-\frac{\beta(B,C,C/B)}{BC},\qquad
c_2=\frac{\beta(B,C,(C+1)/B)}{B(C+1)}.
\]

The coefficients are rational functions of the external kinematics. The script checks (7)–(9) exactly and records their expanded values. Combining them, \(\Omega_{\rm exc}\) is cohomologous to the finite sum

\[
\sum_{j=0}^2 c_j\,
d\log\frac h{h+1}\wedge d\log R\wedge d\log S\wedge d\log(z-z_j),
\qquad (z_0,z_1,z_2)=\left(0,\frac CB,\frac{C+1}B\right).
\tag{10}
\]

This is a direct logarithmic cohomology certificate on the displayed local component. No arbitrary lower-dimensional slice or numerical genus inference is used. Ordinary absolute periods of this resolved differential have no elliptic or other non-unipotent component. Boundary contributions of the exact form matter for relative cycles and have not been discarded from the full Feynman integral.

## Scope

The calculation resolves one explicit dependent cut and explains why the generic full-cut numerator restriction was insufficient. It does not classify all excess components or sum all graphs contributing to the composite cut. In particular, the contact term in (4) shows why uniqueness of the graph-labelled thirteen-propagator support does not imply uniqueness of this twelve-fold composite support.

Other cut branches, dimensional-regulator sectors, and the complete observable remain separate. The result narrows the non-MPL search for a physical four-loop topology; it neither proves all-loop MPL closure nor supplies a counterexample.

```sh
uv run research/antipodal-amplitude-duality/work/four-loop-graph14-excess.py
```

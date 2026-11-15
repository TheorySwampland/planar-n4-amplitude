# Three-particle cut kernel

The two-loop form-factor side of the proposed physical pairing now has an explicit rational cut target. It is inexpensive to evaluate before integrating a candidate dual form. A separate routing witness shows why an integrated master-integral correspondence does not by itself specify the needed cut map: two equal integrated contributions have unequal residues on this labelled cut, and their physical average cannot be replaced by either routing.

This is a diagnostic for a proposed pointwise integrand lift. It does not construct the lift or challenge the integrated antipodal identity. The existing [physical connection](physical-connection.md) concerns a scalar symbol quotient; the cut below retains information discarded by that quotient.

## Compact kernel

Let the three outgoing cut momenta be \(a,b,c\), with

\[
a^2=b^2=c^2=0,\qquad a+b+c=-p_1-p_2,\qquad q=p_1+p_2+p_3.
\]

The amplitude ordering is \((1,2,c,b,a)\), and the form-factor ordering is \((-a,-b,-c,3)\). Define

\[
Q_{ij}=\langle i|q|j],\qquad A=(q+a)^2,\quad B=(q+b)^2,\quad C=(q+c)^2.
\]

Use \(\lambda_{-a}=\lambda_a\), \(\widetilde\lambda_{-a}=-\widetilde\lambda_a\), and similarly for the other cut legs. Strip the common tree form factor, coupling factors, cut measure, and overall amplitude phase consistently. The sewn scalar kernel is

\[
\begin{aligned}
K_{123}={}&
\frac{\langle12\rangle\langle23\rangle\langle31\rangle[12]^3}
{\langle ab\rangle\langle bc\rangle\langle c3\rangle\langle3a\rangle
[2c][cb][ba][a1]}\\
&+\frac{\langle23\rangle\langle31\rangle}
{\langle2c\rangle\langle cb\rangle\langle ba\rangle\langle a1\rangle}
\,H_q(a,b,c;3),
\end{aligned}
\tag{1}
\]

where

\[
H_q=
\frac{Q_{c3}^3}{C[3a][ab]Q_{cb}}
+\frac{Q_{a3}^3}{A[bc][c3]Q_{ab}}
+\frac{\langle ac\rangle^4(q^2)^2}
{B\langle c3\rangle\langle3a\rangle Q_{cb}Q_{ab}}.
\tag{2}
\]

Equation (1) follows by sewing the MHV form factor with the five-point anti-MHV amplitude and the NMHV form factor with the MHV amplitude. The input component formulas are [Brandhuber–Travaglini–Yang, arXiv:1201.4170v2, equations (3.7)–(3.9)](https://arxiv.org/html/1201.4170v2#S3). Their supersymmetry relation permits the self-dual field-strength component used in \(H_q\) while the overall tree factor remains that of the stress-tensor form factor.

The rewriting into (2) is elementary and avoids a fresh Grassmann calculation. On the cut,

\[
p_3-a=q+b+c,\qquad p_3-c=q+a+b,
\]

so

\[
\langle c|p_3-a|b]=Q_{cb},\qquad
\langle a|p_3-c|b]=Q_{ab}.
\]

Likewise \(\langle c|a+b|3]=-Q_{c3}\) and \(\langle a|b+c|3]=-Q_{a3}\). The crossed-spinor signs then cancel these two minus signs, giving the positive signs of the first two terms in (2). The three propagator sums in the source expression become \(C,A,B\), respectively. This derives the compact formula for arbitrary generic cut kinematics, rather than fitting it at sampled points.

The ratio (1) has little-group weight zero in every external and cut leg. The individual terms in (2) carry the required component form-factor weights; they need not separately be scalar.

## Rational benchmark

[triple-cut-kernel.py](triple-cut-kernel.py) implements both the literal source expression and (2), with exact rational arithmetic. It records a nonsingular complex on-shell point with

\[
q^2=-4,\qquad (u,v,w)=\left(\frac14,\frac14,\frac12\right),
\qquad \phi(u,v,w)=\left(\frac13,\frac13,\frac19\right).
\]

The six pairs of rational spinors are retained in [triple-cut-kernel.json](triple-cut-kernel.json). They obey both cut momentum-conservation equations exactly. The four terms of (1)–(2), including their sewing prefactor, are

\[
\left(-\frac1{12672},\frac{6075}{535808},\frac{45}{6688},-\frac{15}{2236}\right),
\qquad K_{123}=\frac{37601051}{3333673728}.
\]

The program checks equality with the unreduced source expression and independent little-group rescaling of each of the six legs. This benchmark is a unit check of the rational cut implementation, not a new check of an integrated loop amplitude. No reality or positive-energy condition is imposed on the cut loop momenta; this is an algebraic oriented-residue test.

## Routing obstruction

The same primary construction assigns the triangle-pentagon contribution two equal integrated routings. Their labelled three-particle cuts differ; [equation (3.10)](https://arxiv.org/html/1201.4170v2#S3) gives their average. Put

\[
N=q^2s_{12}s_{23},\qquad
D=(c+p_2)^2(c-p_3)^2(a+b)^2.
\]

The required contribution is

\[
T_{\rm avg}=\frac{N}{2D}\left(\frac1A+\frac1B\right).
\]

Replacing it by the full coefficient times the first routing gives the exact discrepancy

\[
T_{\rm avg}-\frac{N}{DA}
=\frac{N(A-B)}{2DAB}
=\frac{N\,q\cdot(a-b)}{DAB}.
\tag{3}
\]

This is generically nonzero. At the rational point above,

\[
A=-\frac{38}{3},\quad B=\frac{86}{3},\qquad
T_{\rm avg}=-\frac1{13072},\quad
\frac{N}{DA}=-\frac1{3648},\quad
T_{\rm avg}-\frac{N}{DA}=\frac{31}{156864}.
\]

Thus collapsing the two routes at the integrated-master level and then retaining only one cut embedding loses necessary physical residue data. A proposed duality lift must transport the loop-coordinate change and the labelled cut together, or sum the cut embeddings with their actual weights. The discrepancy in (3) rejects that specific single-routing lift; it does not rule out a map in relative cohomology, where cut representatives may differ by exact forms.

## Subtraction and use

For this connected three-particle graph cut, simple products of one-loop integrals have no connected three-line sewing contribution. This is also the distinction noted in BTY's footnote 7. The one-loop term in the two-loop BDS subtraction has too few loop integrations. Hence the connected cut target (1) is unchanged when passing from the unnormalized two-loop ratio to its connected remainder or the specified BDS-like coefficient. This statement concerns this graph cut, not arbitrary discontinuities of products: a product of functions can certainly have a nonzero branch discontinuity.

For a proposed pointwise amplitude-dual-to-form-factor map, evaluate its correctly routed connected cut and compare with (1). A discrepancy is an obstruction to that proposed lift. If the proposal is formulated only modulo integration-by-parts relations, compare the two cut classes or their periods instead of demanding pointwise equality. This distinction prevents a valid integrated identity from being rejected merely because two representatives differ.

```sh
uv run research/antipodal-amplitude-duality/work/triple-cut-kernel.py
```

The earliest missing input remains a physical map producing the candidate cut class. The compact target, its exact benchmark, and the routing witness make that input testable without evaluating another two-loop integral.

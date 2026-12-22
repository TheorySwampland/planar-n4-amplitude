# Relative cut lift

A physical lift of the integrated dual pairing must act on a specialized relative cohomology quotient, including its cut representatives and physical contour. Reversing the order of ordinary propagator residues supplies only an orientation sign. Moreover, taking regular limits on both sides of an intersection pairing can destroy the pairing: the dual of a surviving subspace is generally a quotient of the dual space. These statements give concrete rejection tests for proposed lifts; they do not identify the form factor with a dual amplitude period.

The new physical input is the [explicit two-loop three-particle kernel](triple-cut-kernel.md). It also exposes an integrated-routing ambiguity that a candidate lift must resolve before a pointwise cut test is meaningful. None of the completed scalar-symbol comparisons is repeated here.

## Relative structure

The primary construction in [Caron-Huot–Pokraka, arXiv:2104.06898v1, §2.3–§2.4](https://arxiv.org/html/2104.06898v1#S2.SS3) puts dual forms in twisted relative cohomology, with propagator loci as boundaries and the regulator twist inverted. Its Leray coboundary is adjoint to a propagator residue. Its cut decomposition is not canonical: restoring forgotten boundaries changes representatives by higher-cut classes. The following deductions apply this structure to the proposed amplitude/form-factor lift; they are not claims made there about antipodal duality.

Let \(V_A\) be a regulated amplitude differential module before selecting the physical scalar. If the required physical quotient is \(Q_A=R/K\), with horizontal subspaces \(K\subset R\subset V_A\), its actual dual is

\[
Q_A^\vee=K^\perp/R^\perp.
\tag{1}
\]

This follows directly by extending a functional on \(R/K\) to \(V_A\): it must annihilate \(K\), and two extensions differ by a functional annihilating \(R\). An arbitrary selection of the same number of master-integral cuts need not realize (1). Products introduced by the fixed BDS-like subtraction must already be included in \(V_A\), using their tensor-product modules when necessary.

Thus a useful cut map has domain \(K^\perp/R^\perp\), not the unreduced collection of maximal cuts. It must descend through both annihilators and identify the physical scalar and contour data. The fourteen-state scalar pairing in [physical-connection.md](physical-connection.md) specifies the result of this quotient construction at two loops, but does not determine its representatives in the original loop variables.

## Residue-order obstruction

For transverse simple propagator divisors \(D_1,\ldots,D_m\), the iterated Poincaré residues satisfy

\[
\operatorname{Res}_{D_m}\cdots\operatorname{Res}_{D_1}
=(-1)^{m(m-1)/2}
\operatorname{Res}_{D_1}\cdots\operatorname{Res}_{D_m}.
\tag{2}
\]

The sign comes only from permuting the normal differential forms \(dD_i/D_i\). When the cut measure orientation is reversed with the residue order, that sign is compensated. Therefore reversing a flag of ordinary simultaneous cuts gives the same cut functional, rather than reversal of a noncommutative kinematic word.

The distinction is already visible in the independently defined one-loop BDS-like scalars used in the existing physical-connection calculation. Their symbols are

\[
\mathcal S_2(Q_A)=-\sum_{i\ne j}[d_i]\otimes[a_j],
\qquad
\mathcal S_2(Q_F)=-\sum_{i\ne j}[a_j]\otimes[d_i].
\tag{3}
\]

Here \(a_i=u_i/(u_ju_k)\) and \(d_i=(1-u_i)/u_i\). The two alphabets together form an invertible rational change from the six primitive logarithmic letters. Consequently (3) are different tensors, not scalar-sign multiples: for example the coefficient of \([d]\otimes[b]\) is \(-1\) on the amplitude side and zero on the form-factor side. This is an operator-level objection to identifying the antipode with cut-order reversal alone. It is not another finite-loop test of the conjecture.

Successive physical discontinuities can have noncommuting continuation and boundary effects. Equation (2) does not say that those monodromy operators commute. A successful construction must retain that kinematic transport or an equivalent boundary operation; it cannot replace it by changing only the order of residues in fixed loop variables.

## Specialization obstruction

There is a second distinction at the required discriminant surface. Even if the selected amplitude scalar is analytic there, its larger cut module may have a singular basis or nontrivial normal monodromy. The finite restriction of the scalar does not by itself justify specializing an intersection pairing on both modules.

For an explicit regular-singular model, suppose the normal connection has nilpotent residue \(N\). Its invariant subspace is \(\ker N\). Linear algebra gives

\[
(\ker N)^\vee\simeq V^\vee/\operatorname{im}N^T.
\tag{4}
\]

The naive alternative \(\ker N^T\) can pair degenerately with \(\ker N\). For

\[
N=\begin{pmatrix}0&1\\0&0\end{pmatrix},
\qquad \ker N=\langle e_1\rangle,
\qquad \ker N^T=\langle e_2^*\rangle,
\]

their restricted pairing is zero. The correct quotient in (4) is represented by \(e_1^*\), which pairs to one. No nonzero nilpotent residue is asserted for the actual six-point observable; this exact example specifies what must be checked if a proposed master or cut system has one.

Finite algebraic monodromy presents a different, equally concrete normalization issue. Consider the two cut points of \(z^2-s^2=0\), with \(\Delta=s^2\). On numerators \(f(z)=a+bz\), evaluation at the two roots has matrix

\[
E(s)=\begin{pmatrix}1&s\\1&-s\end{pmatrix},
\qquad \det E=-2s.
\]

Setting \(s=0\) identifies the two evaluations and loses one functional. The regular limiting pair is instead

\[
\frac{E_++E_-}{2}:f\mapsto a,
\qquad
\frac{E_+-E_-}{2s}:f\mapsto b.
\tag{5}
\]

The second is a derivative evaluation, or first jet, at the coalesced point. This is seen directly from residues:

\[
\operatorname{Res}_{z=s}\frac{f(z)\,dz}{z^2-s^2}
+\operatorname{Res}_{z=-s}\frac{f(z)\,dz}{z^2-s^2}
=b
=\operatorname{Res}_{z=0}\frac{(a+bz)\,dz}{z^2}.
\tag{6}
\]

Thus root identification can erase a derivative-supported cut class even when the summed residue has a finite limit. This is a local algebraic model, not a claimed identification of a particular amplitude topology. A candidate physical cut lift can test it directly: put its intersection matrix over the local ring in a transverse parameter, determine its elementary divisors, and retain the rescaled combinations with a finite nonzero pairing before restricting. On a regular unramified quotient with a nondegenerate pairing, this extra issue is absent.

## Boundary defect

The chain-level requirement is more informative than an equality of integrated residue matrices. In relative notation a representative on a cut \(I\) has the form \(\delta_I(\theta\psi_I)\). Its differential contains both the differential of \(\psi_I\) and its restrictions to all additional boundaries. Hence a map built from one cut must also specify how these boundary restrictions are mapped. Matching only its interior or maximal residue does not make a chain map.

For a proposed correspondence with projections \(p_A,p_F\), a possible construction has the schematic form

\[
\mathcal T(\psi)=p_{F*}\bigl(\kappa\wedge p_A^*\psi\bigr),
\tag{7}
\]

where \(\kappa\) includes the physical numerator and fermionic sewing, and the pushforward uses a specified relative fiber cycle. The chain-map defect is then determined by the covariant derivative of \(\kappa\) and the pushforward over the fiber boundary, by Stokes' theorem. Those terms must vanish or equal the prescribed lower-loop subtraction. This is a sufficient construction route, not an existing physical correspondence. Its period map would still have to exchange the physical scalar input and output vectors required in [connection-route.md](connection-route.md).

The new [three-particle kernel](triple-cut-kernel.md) supplies a concrete local test of (7). It includes the contact-term-sensitive sewing and a routing convention; the connected cut has no ordinary one-loop-product contamination in that channel. A candidate integrand correspondence can now be rejected by an explicit rational spinor discrepancy on this cut. A map defined only modulo integrated identities first needs a compatible representative and transported cut cycle, because equality after a loop-momentum change does not imply equality on the same fixed cut locus.

## Compact tail correspondence

The [single-edge extraction theorem](qbar-edge-tail.md) makes the cut-side correspondence smaller. In its stated prefactor ansatz the required tail is

\[
G_d=J_4-J_1-I(T_1)+I(O_1),
\qquad O_1=f_{-,1}+f_{-,4}.
\]

The radical-normalized second triangle is absent from this operation. Define the rational coordinate

\[
t=\frac{\tau+u}{1+u\tau},\qquad
\tau=\frac{t-u}{1-ut}.
\]

For \(0<u<1\), the positive longitudinal ray maps monotonically to \(u<t<1/u\). Reciprocal reflection \(\tau\mapsto1/\tau\) becomes \(t\mapsto1/t\). Direct substitution of the longitudinal one-forms gives

\[
\begin{aligned}
G_d=\int_u^{1/u}\big[&
(E_1-E_4+O_1-T_1)\,d\log(t-u)\\
&+(E_1-E_4-O_1+T_1)\,d\log(1-ut)
-2E_1\,d\log t\big].
\end{aligned}
\tag{8}
\]

Every coefficient is evaluated at \(\tau=(t-u)/(1-ut)\), and the endpoints inherit the original common regulator. The \(d\log\)'s in (8) are longitudinal forms with the external variables held fixed. Equation (8) alone does not assert any restriction on the coefficient functions' own alphabet or prove MPL closure.

The left endpoint coefficient has a physical interpretation including the odd function:

\[
E_1-E_4+O_1-T_1=f_1-\bar f_4-T_1.
\tag{9}
\]

The primary NMHV bootstrap imposes \(f_4-\bar f_1+T_1=0\) on its displayed spurious divisor. Its triangle coefficient is parity even. Thus (9) is the negative of the parity-conjugate condition. The parity choice is verified directly in the present twistor chart rather than inferred from the odd-vanishing two-loop limit.

Let \(Z_1^+=Z_5\), \(Z_3^+=Z_7\), and define dual twistors by \(W_i=Z_{i-1}\wedge Z_i\wedge Z_{i+1}\). With the exact regulated insertion used throughout the source calculation,

\[
\langle Z_3Z_4Z_5Z_7\rangle=-\epsilon(\epsilon u-u+1),
\]

whereas

\[
\langle W_3W_4W_5W_7\rangle
=\epsilon^4w^2P(\epsilon,\tau),
\]

\[
P=\epsilon v\tau^2+
[1-u+\epsilon(u+v-1)-\epsilon^2(u+v)]\tau-\epsilon.
\tag{10}
\]

The small root of (10) is precisely the spurious endpoint pole,

\[
\tau_p=\frac{\epsilon}{1-u}
+\frac{\epsilon^2w}{(1-u)^2}+O(\epsilon^3).
\]

The untransformed primary divisor has no longitudinal pole; its parity conjugate does. This resolves the apparent odd-sign discrepancy between the current left endpoint kernel and the primary coefficient condition. It does not extend the existing endpoint estimate to arbitrary loops: matching the moving-divisor limit with the bulk endpoint still requires uniform control.

The other root of \(P\) gives a useful obstruction to a premature identification of the right boundary. Let \(d_\epsilon=1-\epsilon+\epsilon^2\), let \(r_2^2=\lambda(u_1,u_3,1)\) on the exact regulated kinematics, and use \(\mathcal O_i,\mathcal B_i\) for the ordinary and literal dressed boundary prefactors of the source setup, so that \(R_i=\mathcal O_i\), \(\bar R_i=-\mathcal B_i\). These calligraphic prefactors are distinct from the scalar odd coefficient \(O_1\). Exact reduction modulo \(P\) gives

\[
\operatorname{Disc}_\tau P=d_\epsilon^2r_2^2,
\qquad
\operatorname{Res}_{P=0}\mathcal O_1=\operatorname{Res}_{P=0}\mathcal B_4,
\]

\[
\frac{\operatorname{Res}_{P=0}S_1}
{\operatorname{Res}_{P=0}\mathcal O_1}
=-\frac{\partial_\tau P}{d_\epsilon r_2}.
\tag{11}
\]

Here \(S_1=\mathrm{triangle\_trace}_1/r_2\), and the equality of residue ratios includes the same longitudinal orientation in numerator and denominator. The two components on the root cover have \(\partial_\tau P=\pm d_\epsilon r_2\). They therefore select respectively

\[
f_1-\bar f_4-T_1,
\qquad
f_1-\bar f_4+T_1.
\tag{12}
\]

The second expression in (12) is \(E_1-E_4+O_1+T_1\), whereas the compact upper coefficient in (8) is

\[
E_1-E_4-O_1+T_1=\bar f_1-f_4+T_1.
\tag{13}
\]

Their difference is \(2O_1\). Thus exchanging the two spurious roots alone does not prove the desired upper-endpoint condition. Parity would convert the second expression in (12) to (13), but it also transports the divisor back to the primary bracket. A corresponding degeneration/path identification is additional physical input, not a consequence of the residue identity. In the negative-regulator right region the distant root of \(P\) also has an explicitly power-suppressed residue; it must not be identified with the generic unsuppressed upper-endpoint normal operator merely because both have \(\tau\to\infty\).

The odd leading symbols vanish for the computed two-loop input, so this distinction is invisible there, and both endpoint limits are already controlled by the separate regional calculation. Equations (11)–(13) explain why those finite-order results do not automatically establish an all-loop boundary theorem when \(O_1\) can survive.

The later [physical reversal calculation](upper-endpoint-reflection.md) does transport lower to minus upper, including the odd coefficient. It also proves that the finite reversal changes a genuine transverse normal direction, and takes the far endpoint outside the original small-regulator chart. Thus exchanging spurious roots remains insufficient; physical reversal resolves the coefficient sign but leaves a precise path-deformation requirement. A separate [three-loop contraction](qbar-three-loop-odd-limit.md) finds that the odd leading symbols also vanish at the next input loop on the standard path, without implying an all-loop or direction-independent statement.

Equations (8)–(10) supply a concrete one-dimensional relative path and its left physical boundary condition for a proposed cut correspondence. The target remains \(2\operatorname{rev}C_a^{(L)}\), the reversed amplitude first-entry tail. A map from that amplitude cut class to (8), with the required scalar and contour data, is still missing.

## Reproduction and scope

```sh
uv run research/antipodal-amplitude-duality/work/cut-specialization.py
uv run research/antipodal-amplitude-duality/work/cut-tail-coordinate.py
```

[cut-specialization.json](cut-specialization.json) records the exact invariant/quotient model, the coalescing-cut matrices and residue identity, and the residue-order signs. The script proves only these algebraic diagnostics. The physical tree sewing has its own executable calculation in the linked note.

[cut-tail-coordinate.py](cut-tail-coordinate.py) proves the rational kernel substitution, reciprocal involution, parity-divisor factorization, and finite-prefactor residue/root identities exactly, recording them in [cut-tail-coordinate.json](cut-tail-coordinate.json). The spurious coefficient and parity assignments used above are explicit in the local [primary NMHV source](source/arxiv-2605.28955v2/README.md).

No actual map \(\mathcal T\) satisfying the full physical requirements has been constructed. The progress is an explicit cut target and a sharper account of why an integrated transpose pairing, a root identification, or reversal of cut order alone is insufficient. The all-loop MPL and coefficient requirements remain open.

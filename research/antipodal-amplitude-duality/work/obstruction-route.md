# OPE mechanism and possible obstruction

The specified all-loop proposition is neither proved nor disproved by this route. Two concrete reductions clarify what an OPE proof would need: the kinematic map turns the form-factor collinear expansion into a correlated amplitude soft expansion, and the usual two-particle transition axioms admit explicit arbitrarily late perturbative deformations. An elliptic obstruction must survive in the complete restricted observable; ellipticity of a contributing integral is insufficient.

Status: exploratory derivation, 2026-11-15. The elementary deductions below have not undergone a separate independent review.

## Correlated OPE limit

The [original duality paper](../input/arxiv-2112.06243v2/source/letter.tex), in the paragraph containing its OPE parametrization, gives

\[
u=\frac1{1+S^2+T^2},\qquad
v=\frac{T^2}{1+T^2},\qquad
w=\frac{S^2}{(1+T^2)(1+S^2+T^2)},
\]

and

\[
\widehat T=\frac TS,\qquad
\widehat S=\frac1{TS},\qquad \widehat F=1.
\]

Writing \(T=e^{-\tau}\), \(S=e^\sigma\) yields the exact linear map

\[
\widehat\tau=\tau+\sigma,\qquad
\widehat\sigma=\tau-\sigma.
\]

Consequently, \(T\to0\) with fixed positive \(S\) sends both \(\widehat\tau\) and \(\widehat\sigma\) to infinity. It does not hold the amplitude's longitudinal OPE coordinate fixed. Direct substitution gives

\[
\widehat u=\frac{T^2S^2}{T^2S^2+(1+T^2)^2},\qquad
\widehat w=\frac{T^2}{S^2+T^2},
\]

\[
\widehat v=
\frac{S^2}{(S^2+T^2)\,[T^2S^2+(1+T^2)^2]}.
\]

Thus

\[
\widehat u=T^2S^2+O(T^4),\quad
\widehat w=T^2S^{-2}+O(T^4),\quad
1-\widehat v=T^2(S+S^{-1})^2+O(T^4).
\]

The entire form-factor edge reaches the amplitude corner \((0,1,0)\), while its tangential coordinate survives through \(\widehat u/\widehat w\to S^4\). This is a local coordinate blow-up of the soft corner. A comparison at the single limiting point discards the variable needed for the two-variable identity.

For a flux-tube propagation factor, the coordinate substitution alone gives

\[
e^{-E\widehat\tau+ip\widehat\sigma}
=e^{-(E-ip)\tau-(E+ip)\sigma}.
\]

This identity does not implement the antipode. It shows why a direct identification of real-energy, real-momentum states in the two ordinary OPE expansions is inadequate. Contour continuation, pole residues, and possibly resummation must account for the correlated limit. It does not prove that infinitely many twists contribute to any fixed power of \(T\); that requires the large-\(\widehat S\) behavior of the individual coefficient functions.

The [FFOPE construction](https://arxiv.org/html/2009.11297v2), equation (2), contains a separate operator-dependent terminal transition in addition to the shared pentagon transitions and GKP propagation. For three particles its schematic form is

\[
\mathcal W_3=
\sum_\psi \mathcal P(0\mid\psi)
e^{-E_\psi\tau+ip_\psi\sigma}\mathcal F(\psi).
\]

The GKP spectrum by itself therefore does not identify the form factor with the closed-polygon amplitude. A proof needs an identity for the terminal transition, or for its fully contracted spectral integral, that realizes reversed iterated-integral order and includes the known finite normalization conversion.

## Explicit ambiguity of the transition axiom

The scalar two-particle analysis of [FFOPE III](https://arxiv.org/html/2112.10569v2), equations (23)–(25) and section 3.3, leaves a symmetric CDD factor \(G(r,s;g)\). Its square is invariant under a double mirror shift \(r\mapsto r+2i\). The authors fix it using additional perturbative information and an octagon-kernel expression; the minimal candidate fails at the next order. Rapidity variables are denoted \(r,s\) here to distinguish them from the kinematic ratios.

There is a simple mathematical reason that these listed axioms and any finite number of perturbative checks cannot by themselves settle the all-loop proposition. For any positive integer \(N\), define

\[
h(r,s)=\cosh[\pi(r-s)]-1,
\qquad
M_N(r,s;g)=\exp\!\big[g^{2N}h(r,s)\big],
\]

and replace \(G\) by \(G M_N\). The multiplier has the identities

\[
M_N(r,s)=M_N(s,r)=M_N(-s,-r),\qquad
M_N(r+2i,s)=M_N(r,s),\qquad M_N(r,r)=1.
\]

They follow from the evenness and \(2\pi i\) periodicity of \(\cosh\). The multiplier is entire and nonzero in both rapidities. Therefore it preserves the scalar two-particle Watson symmetry, the actual crossing sign of \(G\), reflection, and the leading square-limit residue. It preserves the Born limit and all perturbative coefficients strictly below order \(g^{2N}\), but changes later coefficients for generic rapidities. Multiplying the transition rather than its square chooses the branch continuously from weak coupling.

This is a counterexample to uniqueness from the stated two-particle axioms plus finite data, not a counterexample to the physical duality. The deformation may violate required growth, minimality, full multiparticle consistency, or other conditions not included in this argument. Its large-rapidity growth makes those missing analytic conditions particularly relevant. It identifies a precise requirement for an all-loop OPE derivation: explain why the physical terminal transition is fixed and why its fixed value intertwines with the amplitude under the antipodal map. Merely citing shared integrability does not establish that requirement.

## Regularity and MPL existence

The positive simplex keeps all six rational form-factor letters \(u,v,w,1-u,1-v,1-w\) away from zero. Under the specified map, \(0<\widehat u,\widehat v,\widehat w<1\), and

\[
1-\widehat u=\frac{u}{(1-v)(1-w)}
\]

with cyclic analogues. These facts establish that this coordinate map has no pole on the open simplex. They do not prove analytic regularity of an arbitrary loop integral, nor do they prove MPL representability of the complete QFT coefficient.

In particular, removing the external square root \(\sqrt\Delta\) need not degenerate an independent elliptic curve arising on a loop cut. As a purely mathematical illustration, a complete elliptic period \(K(1-u)\) is analytic for \(0<u<1\) and has singular points only at familiar boundary divisors. Symmetrizing over \(u,v,w\) also enforces the permutation symmetry. This is not a uniform-weight physical candidate; it invalidates the logical inference from regular Euclidean values and rational external coordinates to MPLs.

The primary examples located in [Prescriptive Unitarity, section 3.3](https://arxiv.org/html/1704.05460v1) and [Traintracks Through Calabi-Yaus, section VI](https://arxiv.org/html/1805.09326v2) establish non-polylogarithmic sectors at higher multiplicity and helicity. The first unavoidable two-loop elliptic example discussed there is ten-point \(N^3\)MHV; the traintrack family has \(n=2L+6\), \(k=L+1\). Neither contradicts the six-point MHV proposition. The first source also explicitly distinguishes termwise integral ellipticity from ellipticity that survives the amplitude sum.

A concrete disproof search can use the one-variable restriction

\[
u=t,\qquad v=w=\frac{1-t}{2},\qquad 0<t<1,
\]

for which

\[
\phi(t)=\left(\frac{(1-t)^2}{(1+t)^2},\frac{t}{1+t},\frac{t}{1+t}\right).
\]

An irreducible elliptic differential subsystem with nonconstant modulus and a nonzero coefficient in the summed, BDS-subtracted observable on this line would refute the required MPL representation. A maximal cut of one chosen integral does not suffice: its contribution may cancel, its coefficient may vanish after restriction, or its elliptic curve may degenerate. Conversely, an MPL result on this line would be only a one-dimensional check.

## What the fishnet proof supplies

The [square-fishnet theorem](https://arxiv.org/html/2502.00862v2), equations (5), (14), and (16), combines a determinant of ladder functions with a triangular antipodal transformation of those functions. The induced logarithmic deformation drops out of the square determinant. This gives a concrete all-order algebraic mechanism, but it uses a specific correlator in a deformed theory. No determinant representation of the required amplitude and form factor has been established here.

The transferable research target is a closed family of physical building blocks on which the antipode acts triangularly, together with a sewing or determinant identity that cancels the induced deformation. The fishnet result demonstrates this route can work; it does not provide those building blocks for the present observables.

## Next calculation

The most targeted continuation is to compare the leading two-particle form-factor transition with the amplitude spectral integral in the correlated soft scaling above, preserving the ratio \(\widehat u/\widehat w\). A useful result would identify a contour or kernel identity reproducing the scalar CDD factor from amplitude data, including its analytic conditions. Success at one leading-power sector would supply a physical mechanism to extend; it would still require control of every power and of MPL existence to prove the stated proposition.

The subsequent [parity-sewing calculation](ope-parity-sewing.md) supplies an exact operator target within the terminal ansatz, including its Gaussian realization and rapidity boundary. The [one-gluon correlated kernel](amplitude-soft-kernel.md) determines that sector's \(T^2\) coefficient from a single local residue at every fixed loop. The physical relation between these two constructions remains open; neither local residue extraction nor naive parity selection on the BES resolvent implements it. Positivity of the proposed terminal kernel also leaves explicit arbitrary-late CDD deformations unless additional analytic conditions are imposed.

The [physical collinear-jet calculation](physical-collinear-jet.md) now shows why the Euclidean scalar coefficient is not the data to reverse: it has no length-three first jet at two loops, whereas the form factor has eight words. The [Regge boundary criterion](antipodal-regge-boundary.md) instead selects the large-channel first-entry tail on the real multi-Regge line. Its two-loop physical discontinuity and three-loop leading logarithm match the independently obtained form-factor boundary data. The next infinite-order comparison is between the [Born leading-log evolution](ope-leading-log-closure.md) and the proved BFKL word generator. MPL closure of that complete leading-log sector is established, while the physical intertwiner and all other sectors remain open.

# All-loop MPL closure

The remaining MPL question can be reduced to a precise property of the physical observable's differential or monodromy module. All-loop information about possible branch divisors is available, but it does not supply this property. A weight-lowering rational logarithmic connection on the restricted six-line complement, together with MPL boundary constants, would prove the desired representation at every loop. A non-unipotent component of the observable's monodromy orbit would instead obstruct it, even if every local singularity looks logarithmic.

No surviving non-MPL contribution to the integrated observables or global two-variable all-loop closure theorem has been established here. The contribution is an explicit sufficient criterion, a necessary cut-monodromy test, and a separation of these requirements from known Landau and OPE statements. The later sector theorems summarized below control part of the OPE data.

## All-loop singularity support

[Prlina, Spradlin and Stanojevic, arXiv:1805.11617v2, sections IV–V](https://arxiv.org/html/1805.11617v2) bound all first-type Landau singularities of massless planar six-particle graphs by the loci \(\hat u_i=0,1,\infty\). The reduction uses graph operations preserving solutions of the Landau equations. Section VI treats absence of second-type singularities in a dual conformal theory as an expectation, while section VIII explicitly distinguishes the singularity locus from a symbol alphabet and functional class. Thus this source gives all-loop first-type support, not an all-loop MPL theorem.

The pullback of that support is especially simple. From the specified map,

\[
\phi^*\hat u=\frac{vw}{(1-v)(1-w)},\qquad
\phi^*(1-\hat u)=\frac{u}{(1-v)(1-w)},
\]

and cyclically. Every zero or pole therefore lies on

\[
D=\{u v(1-u)(1-v)(1-u-v)(u+v)=0\}.
\]

This is an all-loop restriction on first-type singular support of the amplitude, independent of an MPL ansatz. It does not classify the corresponding periods, and it is not a first-type classification of the form factor's nonplanar integral topologies. The separate [Euclidean regularity argument](euclidean-regularity.md) controls the open simplex without requiring absence of every second-type singularity on other complex sheets.

The graph moves cannot simply be reused as identities between integrated functions. For example, the usual integrated star–triangle identity requires a condition on propagator exponents, whereas the graph-theoretic Landau move does not. Changing loop number while preserving critical loci supplies no map of integration cycles, numerators, or period spaces. The source itself leaves cut and non-polylogarithmic structure as further questions.

## Sufficient differential criterion

Fix a loop order \(L\), and let \(f_L\) be either of the independently defined finite coefficients after the required restriction. A sufficient physical result would be a finite collection of functions

\[
Y^{(0)},Y^{(1)},\ldots,Y^{(2L)},
\]

containing \(f_L\) at level \(2L\), with

\[
dY^{(k)}=\sum_{\ell\in\mathcal A}
M^{(k)}_\ell Y^{(k-1)}d\log\ell,
\qquad
\mathcal A=\{u,v,w,1-u,1-v,1-w\},
\tag{1}
\]

where the matrices are constant over \(\mathbb Q\), \(Y^{(0)}\) is constant, and the system is flat. Require its boundary values at a rational nonsingular base point to be MPL constants with compatible weights. The collection can grow with \(L\); neither a fixed finite all-loop matrix nor a full ambient-amplitude MPL representation is required.

Equation (1) must be derived for the observable's reachable quotient from QFT integrals, cuts, or a genuinely closed recursion. Choosing a common bootstrap ansatz that satisfies it would assume the relevant part of the conclusion. A larger master-integral family may contain elliptic sectors that do not enter the observable, so the physical scalar quotient, not the whole family, is the relevant object.

The implication from (1) to MPL representation is direct on this alphabet. Choose a base point \((u_0,v_0)\) away from \(D\), and use a local two-segment path

\[
(u_0,v_0)\longrightarrow(u,v_0)\longrightarrow(u,v).
\]

Along the first segment, the nonconstant logarithmic kernels have poles at

\[
u=0,1,1-v_0,-v_0.
\]

Along the second, they have poles at

\[
v=0,1,1-u,-u.
\]

Iterating the triangular differential system therefore produces ordinary GPLs on punctured projective lines, with rational arguments and parameter-dependent punctures, and finite products of such GPLs. At level \(k\) only words of length at most \(k\) occur. The compatible grading and boundary weights give total weight \(k\). Flatness makes the local expression independent of the selected path up to its specified analytic continuation.

This proves the conditional criterion. It also shows that the algebraic geometry of the six-line alphabet is not the remaining integration obstacle: the physical derivation of the weight-lowering system and its boundary periods is.

The criterion is sufficient rather than necessary. A failure to find exactly this alphabet or this gauge does not disprove the proposition, which permits a standard MPL representation without prescribing an all-loop alphabet. Conversely, an arbitrary canonical-looking \(\varepsilon\)-form is insufficient if its kernels or basis change contain elliptic periods. [Adams and Weinzierl, arXiv:1802.05020v2](https://arxiv.org/abs/1802.05020v2), explicitly exhibit an \(\varepsilon\)-form for an elliptic integral family. Rational logarithmic kernels and the physical basis are essential in (1).

## Necessary global monodromy test

A finite iterated integral of length at most \(n\) has a filtration lowered by each monodromy variation

\[
N_\gamma=T_\gamma-1.
\]

Consequently, on its analytic-continuation orbit,

\[
N_{\gamma_1}N_{\gamma_2}\cdots N_{\gamma_{n+1}}f=0
\tag{2}
\]

for arbitrary based loops avoiding the branch divisors. This follows from path concatenation for iterated integrals: the variation replaces at least one integration slot by a period of the closed loop and lowers the remaining length. Products and positive-weight constants preserve the bound on total iterated-integral length. If algebraic arguments or prefactors are used, apply the test on a finite algebraic cover where their branches are fixed.

For the target weight \(2L\), (2) is therefore necessary with \(n=2L\). Its physical use requires monodromy of the **summed finite observable**, or of its scalar differential quotient. A nonzero variation of one master integral can disappear from that quotient. Ordinary propagator cuts alone are also insufficient: the test includes monodromy of cut periods on subsequent sheets, including alternating continuations around different singularities.

This is stronger than saying that each individual local monodromy is unipotent. A useful exact illustration is the Legendre elliptic family. In a standard period basis its two monodromies are

\[
T_0=\begin{pmatrix}1&2\\0&1\end{pmatrix},\qquad
T_1=\begin{pmatrix}1&0\\-2&1\end{pmatrix}.
\]

These matrices are recorded in [Bönisch et al., arXiv:2108.05310, equation (3.69)](https://arxiv.org/abs/2108.05310). Both local variations square to zero, but

\[
N_0N_1=\begin{pmatrix}-4&0\\0&0\end{pmatrix},\qquad
(N_0N_1)^k=\begin{pmatrix}(-4)^k&0\\0&0\end{pmatrix}\ne0
\]

for every positive \(k\). The complementary product detects the other period direction. This two-dimensional period system has only the familiar branch points \(0,1,\infty\), yet no finite iterated-integral filtration.

Passing to a finite algebraic cover does not fix the example. Such a cover contains some powers \(T_0^m,T_1^n\), and

\[
T_0^mT_1^{-n}=
\begin{pmatrix}1+4mn&2m\\2n&1\end{pmatrix},
\qquad
\det(T_0^mT_1^{-n}-1)=-4mn\ne0.
\]

No power of the resulting variation can annihilate a nonzero period vector. Thus finite singular support and logarithmic local behavior do not imply MPLs even after algebraic rationalization. This is an obstruction to that inference, not a proposed term in the physical amplitude or a counterexample to the conjecture.

## Operational all-loop target

A proof can seek (1) uniformly in \(L\) on the physical quotient. A disproof search can instead restrict a candidate observable or cut module to a generic rational curve in the simplex, compute its monodromy or Picard–Fuchs system, and test (2). A surviving Legendre-type subquotient would rule out MPL representability, whereas its occurrence only in an integral with zero physical coefficient would not.

The existing [dual-connection criterion](connection-route.md) can be combined with (1): if independently derived amplitude and form-factor quotients have rational weight-lowering connections and the constant minus-transpose pairing with exchanged physical scalar vectors, then the MPL representation and symbol reversal follow together. The missing step is an all-order construction of those physical quotients and their pairing; the two-loop integrated example does not provide that construction.

Boundary values remain a separate requirement of the full MPL proposition. The maximal symbol removes positive-weight constants, but a differential argument alone does not prove that every required boundary period is an MPL constant. No freedom to alter the fixed kinematic normalization follows from this distinction.

The complementary [OPE closure analysis](ope-mpl-closure.md) gives a second possible route to (1) or directly to MPLs. It identifies finite effective-particle counting at fixed loop order, but also infinite descendant and charge sums that require a proved summation-class closure. No physical all-loop closure or counterexample is established by either criterion in this batch.

The later [physical four-loop cut inventory](four-loop-ff-cut-inventory.md) supplies exact color support, propagators, and numerator expressions for a bounded search. It leaves 49 leading-color graphs with potentially nonempty all-propagator cuts; no non-MPL period is yet identified. The separate [K3-core attachment test](period-attachment-obstruction.md) excludes a direct boundary-only embedding of the standard planar Brown–Schnetz graph into a local dual-conformal amplitude term. Both results apply physical selection conditions before treating an abstract non-Tate graph as a candidate counterexample.

An infinite sector is now controlled by the [Born leading-log closure theorem](ope-leading-log-closure.md): scalar, fermion, and gluon coordinate kernels preserve finite rational hyperlogarithmic alphabets, proving MPL representation of the leading-twist highest-collinear-log coefficient at every loop under the stated Born FFOPE input. Lower logarithms and higher powers remain outside that theorem. On the obstruction side, [physical graph 14](four-loop-graph14-cut.md) has exact logarithmic regular and resolved excess cut forms on the analyzed components; omitted strata and relative boundary periods remain possible sources of new structure.

The [conditional first-power theorem](first-power-conditional-closure.md) now covers every logarithmic degree at every loop within the explicit three-pair BES/octagon-terminal ansatz. Its proof cancels the scalar rapidity-difference Gamma factors before expansion, proves finite polygamma source algebra at each coupling order, and integrates the corresponding rational logarithmic kernels on the same fixed divisor arrangement. The coefficient of \(v(\log v)^k\) at loop \(L\) has rational-prefactor HPL length at most \(2L-1-k\), with candidate letters \(u,1-u,1-2u\). This is conditional on the stated terminal ansatz and admissible contact extension; it does not establish physical state completeness, uniform purity, or cancellation of the extra letter. The separate [NLL theorem](ff-nll-closure.md) needs only the first terminal correction and explicitly controls the combined low-moment fermion contact.

The [next-power Born analysis](next-twist-born.md) supplies a further conditional seed-class closure: charge-two bound states and small-fermion attachments preserve the same rational coordinate arrangement, even though the scalar relative kernel acquires the rate-three pole. The [normalization follow-up](next-twist-normalization.md) fixes both localized attachments and their closed contour; the scalar source still has an explicit common-convention sign qualification. Neither result closes the infinite-twist resummation required to infer an MPL representation of the full two-variable observable.

The [conditional all-log sewing theorem](first-power-sewing.md) now identifies every maximal-length first-power coefficient with the real-line BFKL symbol, removing the extra \(1-2u\) letter at that filtration. The [weak-space boundary-map kernel](boundary-injectivity.md) applies only to its listed conditions: recursive physical branch-cut regularity excludes its binary family. The [published-space reconstruction study](boundary-reconstruction.md) instead finds low-weight injectivity under stronger membership assumptions. No all-weight conclusion follows from either finite-space calculation.

The [actual graph-94 cut](four-loop-graph94-elliptic.md) provides a useful obstruction diagnostic: its fixed-spectator elliptic fiber has a nontorsion residue divisor with the physical numerator retained, but the full cut variety admits a rational routing into box factors. A fiber's elliptic content is therefore not sufficient evidence of a non-unipotent component after the physical spectator pushforward. The latter operation and the summed observable remain the relevant tests.

The [causal graph-94 completion](graph94-pushforward.md) has now been pushed forward explicitly. Its six-cut is coefficientwise MPL; the isolated seventh cut does not define an ordinary Cutkosky cycle. This controls the specified completion, not every cut or the full observable.

A separate [binomial-cube integration theorem](multiparticle-free-toric.md) supplies constructive MPL closure for finite rational integrals with integer binomial pole orders, after finite monomial root covers. The normalized four-scalar state has precisely the required Fourier/Mellin structure. Its [all-loop fixed-state corollary](multiparticle-free-fourier.md) gives length at most \(2L-2-k\) for \([T^4\tau^k]\). General matrix pole classes and infinite charge/descendant summation remain separate requirements. Fractional powers of binomials are excluded from the theorem and can produce elliptic periods.

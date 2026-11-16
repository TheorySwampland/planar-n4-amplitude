# Primitive coordinate in the symbol quotient

Research date: 2026-11-15. The 122 imported numerator directions project to a 115-dimensional physical hexagon-symbol space. Their 89 product directions project to rank **82**, so the primitive symbol quotient has dimension **33**. The first 33 source coefficients are exact coordinates in that quotient. In the present weighted-moment test, however, both necessary projected systems are inconsistent: there is no particular solution and hence no candidate primitive family to report. The quotient argument remains useful bookkeeping for subsequent tests.

## Exact rank and period direction

Use the ordered generators in [full-basis-system.json](full-basis-system.json): first the 33 imported irreducible \(A\) functions, then 89 lower products. Their complete function-space rank is 122, as recorded by the existing adapter. The [recursive symbol projection](full-basis-symbol-system.json) retains the weight-zero unit and removes positive-weight boundary periods at every weight. It has top rank 115; no generic weight-six word expansion is required.

The product-column matrix extracted from that projection has exact rational rank 82. This was the only new matrix rank calculated for this note. Its provenance and generator ordering are saved in [full-basis-symbol-primitive.json](full-basis-symbol-primitive.json).

The seven individually vanishing projected columns are all products:

| Zero-based source index | Function |
| --- | --- |
| 72 | \(\zeta_2F_1(u,v,w)\) |
| 82 | \(\zeta_2F_1(v,w,u)\) |
| 92 | \(\zeta_2F_1(w,u,v)\) |
| 118 | \(\zeta_2\ell_u\Phi\) |
| 119 | \(\zeta_2\ell_v\Phi\) |
| 120 | \(\zeta_2\ell_w\Phi\) |
| 121 | \(\zeta_3\Phi\) |

Here \(\ell_i=-\log u_i\) and \(\Phi=\widetilde\Phi_6\). The first six are \(\zeta_2\) times a basis of the complete six-dimensional odd weight-four generated space. Together with \(\zeta_3\Phi\), they account for every symbol-zero direction at the top weight. They are not additional primitive ambiguity.

## Quotient lemma

Let \(V=\mathbb Q^{122}\) be the source coefficient space, and let \(P\subset V\) be the subspace supported on the final 89 product slots. Write

\[
\sigma:V\longrightarrow\Sigma
\]

for the exact symbol map. The recorded ranks give

\[
\dim\ker\sigma=122-115=7,
\qquad
\dim(\ker\sigma\cap P)=89-82=7.
\]

Consequently

\[
\boxed{\ker\sigma\subset P.}
\]

The induced map is therefore an isomorphism

\[
\boxed{V/P\ \simeq\ \sigma(V)/\sigma(P),\qquad
\dim\bigl(\sigma(V)/\sigma(P)\bigr)=115-82=33.}
\]

For completeness, if \(\sigma(x)\in\sigma(P)\), choose \(p\in P\) with \(\sigma(x)=\sigma(p)\). Then \(x-p\in\ker\sigma\subset P\), and hence \(x\in P\). This proves injectivity on the quotient; surjectivity follows from its definition.

It follows that the primitive class of any candidate in the imported symbol span is represented exactly by

\[
\pi(x)=(x_0,\ldots,x_{32}).
\]

Two source coefficient vectors have the same primitive symbol class if and only if their first 33 entries agree. This conclusion does not depend on a choice of period completion. The remaining 82 nonzero product symbols cannot hide a relation among those 33 classes.

In fact, the seven zero columns listed above exhaust the symbol kernel. The other 115 source columns are independent, so their entire nonperiod coefficient vector is determined by a given symbol in \(\sigma(V)\). The primitive quotient statement is the part relevant to irreducible-function bookkeeping.

## Conditional use for a fit

If a necessary linear system had solutions

\[
x=x_*+Nz,
\]

then its candidate primitive classes would be the affine family

\[
\pi(x_*)+\pi(N)z.
\]

Its primitive freedom would have dimension \(\operatorname{rank}\pi(N)\), obtained simply by retaining the first 33 rows of a source-coordinate nullspace matrix. Kernel directions supported entirely on products would contribute no primitive freedom. The seven period columns necessarily give such directions in a period-free system; additional product-symbol directions could also occur in a less restrictive operator system.

This interpretation describes the primitive classes of **solutions to the stated necessary constraints**. Even if the family were nonempty and its primitive projection unique, that alone would not prove that the actual weighted integral has that symbol or primitive image. Full functional equations, physical branch information, or an independent symbol identity would still be required. The quotient here uses the imported physical lower-product space; it does not silently include symbol-visible products from a larger alphabet or from a nonphysical first-entry space.

## Present outcome

The parent calculation [full-basis-symbol-fit.json](full-basis-symbol-fit.json) reports a \(232\times122\) necessary system for the two weighted first moments. Its coefficient rank is 115, while either augmented rank is 116. The exact left certificate has support on 106 rows, annihilates the coefficient matrix, and has nonzero contractions with both right-hand sides. This note reads that result; it does not rebuild or recheck the fit.

The homogeneous kernel has dimension seven. Every symbol-zero column lies in it, so this kernel is exactly the period-product space listed above. The induced necessary operator map is injective on the 115-dimensional imported symbol space, but neither right-hand side belongs to its image. Therefore there is no particular vector \(x_*\) and no candidate affine primitive family for this test. Calling the primitive image “uniquely fixed” would be incorrect when the inhomogeneous system has no solution.

The inconsistency survives removal of all positive-weight periods and includes the complete physical lower-product span. It is thus a physical first-entry hexagon-**symbol** obstruction, not merely a mismatch of period constants. Adding only period-valued lower-weight terms cannot repair it: those terms vanish under the same maximal-symbol projection. The result still does not exclude agreement after adding symbol-visible lower products from a larger function algebra, nor does it identify which alphabet or first-entry enlargement is needed. No conclusion about four-loop amplitude derivative signs, or about the weighted degree-two family, follows from this bookkeeping calculation.

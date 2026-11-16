# First higher CDD image test

The entire homogeneous degree-four thermal CDD deformation class considered below is excluded by the six-letter structural conditions together with the necessary recursive weight-two branch-cut constraint. Its two independent target tensors raise the corresponding boundary-image rank from 40 to 42. This stronger test does not require the empirical higher-weight pruning of the published \(C\) space.

The published weight-six \(C\)-space image provides a compatible narrower test: the first proposed deformation raises its exact rank from 19 to 20. These results remain conditional on the stated alphabet, entry, symmetry, and pair constraints and on the specified two-dimensional polynomial deformation class. They do not establish full physical terminal uniqueness or show that the bootstrap axioms force that class.

## Target

Use the \(M=1\) deformation specified in the [terminal analysis](terminal-physical-cdd.md), whose first possible contribution is at three loops and changes only the constant-\(\log v\) first-power coefficient. Lower loops are unchanged, so the variation of the BDS-like coefficient equals the variation of the remainder at this order.

With \(U=[u]\), \(B=[1-u]\), \(X=B-U\), \(S=U+B\), the scaled maximal tensor is

\[
\boxed{
\mathcal T=\frac12\mathcal C(X^4S+SX^4-2X^2SX^2),
}
\tag{1}
\]

where

\[
\mathcal C(w)=\sum_{w=rs}r\shuffle\operatorname{rev}(s).
\]

The normalization of the nonzero deformation parameter does not affect image membership. Equation (1) has 30 nonzero weight-five words. It has no \(L=[v]\) letters and is invariant under \(U\leftrightarrow B\).

In the notation of the regular-last-entry map, a scaled jet with only constant rational-prefactor coefficient has \(E=0\) and \(F=\mathcal T\). Reflection then gives \(D=F\), so the compatible leading boundary symbol is zero. Thus (1) has the required leading-zero and constant-log properties; exclusion is not a mismatch of those elementary kinematic conditions.

## Reused image

The calculation does not reconstruct or solve the weight-six constrained space again. It reads the 19 saved basis vectors in primary \(C(6,i)\) coordinates, then applies the published \(MC4_6,MC5_6,MC6_6\) last-entry tables to the leading symbols of the weight-five \(C\) functions. These are precisely the \(d,e,f\) tails needed for the maximal first-power map.

The source bytes and saved-subspace hashes are retained in [boundary-cdd-image.json](boundary-cdd-image.json). The independent image dimension is reconfirmed as 19 by this coproduct-only evaluation. Exact rational elimination gives

\[
\operatorname{rank}J(C_6^{S_3,\mathrm{final}\,def})=19,\qquad
\operatorname{rank}\bigl(J(C_6^{S_3,\mathrm{final}\,def}),\mathcal T\bigr)=20.
\tag{2}
\]

Therefore no coefficient choice in the saved space produces (1). Any additional final-entry constraint would only shrink that space and cannot restore membership.

## Explicit separator

Let \([w]_0\) denote the coefficient of the boundary word \(w\) in the \(u^0\) part of the scaled jet \(u(1-u)J\), expanded in the rational-prefactor polynomial basis \(1,u,u^2\). The integer functional

\[
\begin{aligned}
\Lambda={}&4[UUUUB]_0+5[UUUBU]_0+2[UUUBB]_0+9[UUUBL]_0\\
&+[UUBUU]_0-2[UUBUB]_0+[UUBUL]_0
+2[UUBBU]_0-[UUBBB]_0\\
&+[UBUUU]_0+3[UBUUB]_0
\end{aligned}
\tag{3}
\]

annihilates every one of the 19 image columns. On the candidate deformation it gives

\[
\boxed{\Lambda(\mathcal T)=-32.}
\tag{4}
\]

This supplies a short exact exclusion certificate independent of a numerical rank threshold. The machine record uses the equivalent normalization \(\Lambda/3\), with value \(-32/3\).

## Necessary prefix constraint

The published \(C_6\) space is smaller than the space obtained from independently necessary weight-two prefix regularity. To separate those inputs, start instead with the saved 51-dimensional weight-six weak structural space and impose, at every fixed four-letter suffix,

\[
[ab]=[ba],\quad [ac]=[ca],\quad [bc]=[cb],
\qquad [bd]=[cd],\quad [ce]=[ae],\quad [af]=[bf].
\tag{5}
\]

Together with the already imposed entry and pair restrictions, these equations say exactly that the two-letter prefix belongs to the primary nine-dimensional weight-two symbol space. The [branch-cut note](boundary-physical-constraint.md) distinguishes this necessary physical prefix condition from later empirical \(C\)-space pruning.

The resulting space has exact dimension 41, and its maximal first-jet image has rank 40. Appending the target (1) raises the image rank to 41. Thus the first CDD exclusion already holds in this larger space.

The one-dimensional maximal-jet kernel of this prefix-constrained space is

\[
\mathcal O(aaaeae+aaaeaf-aaeaae-aaeaaf).
\]

It is the earlier \(K_1\) witness and has only \(AA\) first-two-slot patterns. It therefore passes (5), although the stronger \(C_6\) conditions remove it. The finite-depth cubes and the explicit weight-eight rectangle start with a \(T\) in position two and fail the prefix condition; one must not extend that particular weight-two failure to every binary-family difference.

## Homogeneous thermal class

Set \(x=\pi\tanh(\pi r)\), \(y=\pi\tanh(\pi s)\). A symmetric homogeneous degree-four polynomial vanishing on the diagonal \(x=y\) is a linear combination of

\[
Q_1=(x^2-y^2)^2,\qquad Q_2=(x-y)^4.
\tag{6}
\]

Indeed it has the form \((x-y)^2[\alpha(x^2+y^2)+\beta xy]\). Both basis polynomials also obey simultaneous reflection. This is a specified polynomial class; crossing, analyticity, or weak-coupling power counting alone has not been used to prove that all possible CDD corrections lie in it.

The first target is (1). The second is

\[
\boxed{
\mathcal T_2=\frac12\mathcal C\!\left[
X^4S+SX^4-4(X^3SX+XSX^3)+6X^2SX^2
\right].
}
\tag{7}
\]

Both have no \(\log v\), have the same leading-zero compatibility, and are linearly independent. Let \(\mathscr J_{41}\) be the maximal first-jet image of the 41-dimensional prefix-constrained space. The exact joint test gives

\[
\boxed{
\operatorname{rank}\mathscr J_{41}=40,\qquad
\operatorname{rank}(\mathscr J_{41},\mathcal T,\mathcal T_2)=42.
}
\tag{8}
\]

Consequently no nonzero linear combination of (6) has a compatible global symbol in this space. The record supplies two exact dual functionals annihilating \(\mathscr J_{41}\), with evaluation matrix

\[
\begin{pmatrix}
-64&192\\
-12&20
\end{pmatrix},
\qquad \det=1024.
\tag{9}
\]

This proves the two target classes remain independent modulo the allowed image, rather than merely checking them separately. One of these functionals has the compact expression

\[
-[UUUUB]_0+2[UUUBU]_0-[UUBUU]_0
+[UUBLL]_0-2[UBULL]_0+[BUULL]_0.
\]

All coefficients of the other functional are retained in [boundary-cdd-image.json](boundary-cdd-image.json).

Holding the other source data fixed, there is therefore at most one compatible period-free relative-\(g^4\) CDD coefficient within this two-dimensional homogeneous thermal class. This does not establish existence of that coefficient from the QFT definition, exclude non-polynomial deformations, or remove state-completeness and endpoint assumptions outside the tested representation.

## Logarithmic coupling of the allowed ambiguity

The leading-zero subspace of the saved \(C_6^{S_3,\mathrm{final}\,def}\) space has dimension two. On this two-dimensional space, the maximal first-power coefficient at each ordinary logarithmic degree \(k=0,1,2\) separately has rank two. Degrees \(k\ge3\) vanish. In particular, projecting to all words containing at least one \(L=[v]\) still has rank two.

Hence there is no nonzero candidate in that leading-zero space which changes only the constant-log first-power coefficient. The exclusion of (1) is an instance of this stronger finite-space statement. The allowed constant, leading-log, and next-log contributions are linked by the global \(C\)-space constraints.

This observation does not turn the low-weight calculation into an all-loop reconstruction theorem. The precise physical or empirical status of each \(C\)-space constraint remains as described in the primary-space note. A more general deformation that changes other logarithmic degrees or enters at a higher loop needs its own test.

## Reproduction

Run the following from the repository root:

    uv run research/antipodal-amplitude-duality/work/boundary-cdd-image.py

The script constructs (1) directly by deconcatenation and shuffle, obtains the primary image from the saved \(C_6\) coordinates, and records the exact rank increase and separator. It also computes the logarithmic-degree ranks on the leading-zero subspace. No finite form-factor coefficient is used as a fitted boundary condition.

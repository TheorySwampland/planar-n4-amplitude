# Quartic terminal coefficient from prefix regularity

Necessary global prefix regularity selects the absolute quartic period-free scalar CDD coefficient, within the specified two-dimensional homogeneous thermal class:

\[
\boxed{
G_2=(\mathsf L^2-\mathsf R^2)^2
+\frac14(\mathsf L-\mathsf R)^4.
}
\tag{1}
\]

The calculation derives the form-factor source with \(G_2\) omitted, converts its three-loop first-power coefficient to the fixed BDS-like normalization using only lower-loop data, and imposes the necessary weight-two prefix constraints. It uses neither a three-loop form-factor target nor the NNLL BFKL generator. The selected full jet is then checked against the entire constrained image, not only two separating functionals.

This establishes selection within the stated source and polynomial class. It does not prove that arbitrary physical CDD corrections lie in that class, establish mixed-sheet completeness, or determine the full physical terminal directly from QFT.

## Independent source

Write \(q=g^2\), and let \(\mathsf L,\mathsf R\) be left and right concatenation by \(X=B-U\). The elementary measure and symmetric pentagon source in [period-free-bes.md](period-free-bes.md), with the CDD term still unspecified, gives

\[
\mathcal F_{\rm no\,CDD}=
\frac{(1-z_L^2)(1-z_R^2)}
{[(1+z_L^2)(1+z_R^2)]^{1/4}(1+z_Lz_R)^{1/2}},
\qquad
z_g(Y)=gY-g^3Y^3+O(g^5).
\tag{2}
\]

Equation (2) follows directly from the elementary measure exponent and the thermal bilinear in the scalar density before adding \(\log G\). It is not obtained by inserting the desired \(G_2\) value into a full prefactor and dividing it out.

Expansion gives

\[
[\log\mathcal F_{\rm no\,CDD}]_q
=-\frac54(\mathsf L^2+\mathsf R^2)-\frac12\mathsf L\mathsf R,
\]

\[
[\log\mathcal F_{\rm no\,CDD}]_{q^2}
=\frac{17}{8}(\mathsf L^4+\mathsf R^4)
+\frac12(\mathsf L^3\mathsf R+\mathsf L\mathsf R^3)
+\frac14\mathsf L^2\mathsf R^2.
\tag{3}
\]

The already fixed lower-order coefficient is \(G_1=-(\mathsf L-\mathsf R)^2/2\), with the independent two-loop qualification documented in [ff-nll-input.md](ff-nll-input.md). Thus the known logarithmic first prefactor is

\[
f_1=-\frac74(\mathsf L^2+\mathsf R^2)+\frac12\mathsf L\mathsf R.
\]

At the next order, the bare multiplicative prefactor is the second line of (3) plus \(f_1^2/2\). In particular, the square of the known lower-order source is retained even though the new logarithmic coefficient \(G_2\) is set to zero.

## Heat, energy, and momentum

The remaining operators are independently fixed by the scalar source and dispersion. Use

\[
D_mQ=\frac12(QX^mQ-X^{m+2}),\qquad D_mX=0,\qquad Q(0)=S=U+B.
\tag{4}
\]

The common-time heat and energy terms needed here are

\[
T_1=-D_0^2Q-tD_2Q,
\]

\[
[T_2]_{t^0}=\frac12D_0^4Q+2D_0D_2Q+\frac12D_1^2Q.
\tag{5}
\]

The momentum operator through \(q^2\) is

\[
1+\frac q2\mathsf M_X(\mathsf L+\mathsf R)
+q^2\left[
-\frac12\mathsf M_X(\mathsf L^3+\mathsf R^3)
+\frac18\mathsf M_X^2(\mathsf L+\mathsf R)^2
\right].
\tag{6}
\]

Shuffle multiplication remains outside the concatenation operators. Its exact word action is

\[
\mathsf M_X=E_X+\operatorname{left}(X),\qquad
E_XX=X^2,\qquad
E_XQ=QX+\frac t2(QXQ-X^3).
\tag{7}
\]

These formulas are the physical [commuting hierarchy](ope-word-hierarchy.md) and [source sewing operator](period-free-sewing-operator.md). The present script reimplements their free-word algebra directly. It does not import the sewing script's BFKL comparison module or any NNLL target.

Let \(P_0(t)=Q(t)\), \(P_1(t)\), and \(P_{2,\rm bare}(t)\) be the resulting coefficients of the source primitive. The physical moment variable is \(t=2q\ell\), where \(\ell=\log v\). With the established first-power normalization,

\[
u(1-u)[v]\mathcal W_3
=\frac q2\mathcal C\!\left[
P_0(2q\ell)+qP_1(2q\ell)+q^2P_{2,\rm bare}(2q\ell)
\right]+\cdots.
\]

Consequently the complete maximal-length three-loop remainder jet with \(G_2=0\) is

\[
\boxed{
u(1-u)J_{R_3,\rm bare}
=\ell^2\mathcal C(Q''(0))
+\ell\mathcal C(P_1'(0))
+\frac12\mathcal C(P_{2,\rm bare}(0)).
}
\tag{8}
\]

Products with \(\ell\) in (8) are ordinary products and are implemented by shuffle. The first term uses the second Born moment, the second uses the known first correction, and only the final term contains the new source-order question. The inherited source/contour representation is the same as in the preceding sewing results.

## Fixed normalization

The necessary global symbol space concerns the BDS-like coefficient, not an arbitrary logarithmic normalization. At maximal weight,

\[
E_3=R_3+E_1R_2+\frac16E_1^3.
\]

The independent one-loop symbol is

\[
\mathcal S_2(E_1)=-\sum_{i\ne j}a_j\otimes d_i.
\]

Its boundary data, and the independently known two-loop remainder jet, are

\[
\Phi E_1=-X_{\rm fn}^2-\ell^2,\qquad
u(1-u)J_{E_1}=-2u(1-u)\ell+2\log(1-u),
\]

\[
u(1-u)J_{R_2}
=8\operatorname{Li}_3(u)+8\operatorname{Li}_3(1-u)
+4\log u\log(1-u)\ell.
\tag{9}
\]

Here \(X_{\rm fn}=\log[(1-u)/u]\), so its squared function has symbol \(2X\otimes X\). All products in the normalization conversion are shuffles at symbol level. Since the leading remainder symbol vanishes, the scaled three-loop jet is

\[
\boxed{
u(1-u)J_{E_3,\rm bare}
=u(1-u)J_{R_3,\rm bare}
+\Phi E_1\shuffle\bigl(u(1-u)J_{R_2}\bigr)
+\frac12(\Phi E_1)^2\shuffle\bigl(u(1-u)J_{E_1}\bigr).
}
\tag{10}
\]

Only data from one and two loops enter (9)–(10). The three-loop target is not consulted. The symbol calculation derives the first two formulas in (9) directly from the displayed one-loop tensor.

## Selection and full image

Write the unknown logarithmic correction as

\[
G_2=\lambda_1(\mathsf L^2-\mathsf R^2)^2
+\lambda_2(\mathsf L-\mathsf R)^4.
\tag{11}
\]

Its two jet variations are the exact targets in [boundary-cdd-image.md](boundary-cdd-image.md). The two necessary-prefix dual functionals there annihilate the entire 40-dimensional image of the 41-dimensional constrained symbol space. Evaluating them on the independently assembled bare jet (10) gives

\[
b_{\rm bare}=\begin{pmatrix}16\\7\end{pmatrix}.
\]

Their response to the two unknown coefficients is

\[
M=\begin{pmatrix}-64&192\\-12&20\end{pmatrix},
\qquad \det M=1024.
\]

Thus compatibility requires

\[
b_{\rm bare}+M
\begin{pmatrix}\lambda_1\\\lambda_2\end{pmatrix}=0,
\]

whose unique solution is

\[
\boxed{\lambda_1=1,\qquad\lambda_2=\frac14.}
\tag{12}
\]

Neither these values nor the bare values \(16,7\) are inserted as expected answers in the script: both are outputs of the source construction and the exact linear solve.

The complete selected tensor is then tested against the full necessary-prefix image. Its augmentation leaves the rank at 40, proving membership. The [record](terminal-quartic-selection.json) retains the full bare remainder jet, framing correction, selected BDS-like jet, and one explicit global orbit-coordinate lift in the 41-dimensional space. The remaining one-dimensional maximal-jet kernel means this lift is not claimed to be the unique global symbol.

The result selects the absolute quartic coefficient within the stated homogeneous thermal class using the source and necessary global prefix regularity. Higher empirical \(C\)-space pruning is unnecessary for this selection. Non-polynomial CDD factors, extra effective states, and violations of the assumed source/contour representation remain separate possibilities; this is not a general physical terminal uniqueness theorem.

## Contour independence of the unknown coefficient

The selected value must not be assumed when assigning the two unknown variations their physical jets. That check is simple at the present zeroth moment. Near a continued pair pinch, put \(a=r-i\epsilon\), \(b=r+i\epsilon\), \(d=r^2+\epsilon^2\). The leading thermal functions are \(1/a,1/b\), and the density is \(4/d\). The two independent quartic variations therefore have homogeneous local forms

\[
-\frac{64\epsilon^2r^2}{d^5},\qquad
\frac{64\epsilon^4}{d^5}.
\]

After \(r=\epsilon z\), both carry an overall \(\epsilon^{-5}\). The finite Fourier coefficient has degree five in the external logarithm. Its possible residues are proportional to those of

\[
\frac{z^7\,dz}{(1+z^2)^5},\qquad
\frac{z^5\,dz}{(1+z^2)^5}.
\]

Each form has equal residues at \(z=i\) and \(z=-i\), by oddness of its rational coefficient, and zero residue at infinity. Both residues are therefore zero separately. This covers the fermion pinch and each shifted gluon cluster; their orientation and external rational phase factors cannot change zero. Analytic remainders have lower iterated length. At the physical integer shifts the thermal differences vanish identically.

The corresponding two word variations are palindromic and invariant under \(U\leftrightarrow B\). Their weight is five, so the finite endpoint vanishes by pairing the \(U^aB^b\) coefficients with \(U^bB^a\), retaining pure words as well. Thus arbitrary values of the two unknown coefficients add no maximal-length endpoint or contact term at this order. Subtracting the quartic term to construct the bare source is legitimate without first imposing its selected value.

[terminal-quartic-contour.py](terminal-quartic-contour.py) records the two exact residue checks in [terminal-quartic-contour.json](terminal-quartic-contour.json). The selection calculation remains independent of a preselected quartic terminal.

## Reproduction

Run the following from the repository root:

    uv run research/antipodal-amplitude-duality/work/terminal-quartic-selection.py

The script checks the bare prefactor expansion directly from (2), constructs the three required source moments with exact rational free-word arithmetic, applies only lower-loop framing data, solves the two prefix equations, and verifies full-image membership. It imports no BFKL generator and reads no three-loop form-factor target.

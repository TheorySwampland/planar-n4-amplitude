# Dilogarithm wedge lift

The antisymmetric block

\[
\mathcal L(A,B)
=\frac12\left[\operatorname{Li}_{2,2}(B,A/B)-\operatorname{Li}_{2,2}(A,B/A)\right]
\]

has exactly

\[
\boxed{\delta_{2,2}\mathcal L(A,B)
=\delta\operatorname{Li}_2(A)\wedge\delta\operatorname{Li}_2(B)}
\]

in the convention of [the finite cobracket calculation](qbar-finite-cobracket.py), namely \(\delta_{2,2}(abcd)=(a\wedge b)\wedge(c\wedge d)\) and \(\delta\operatorname{Li}_2(A)=-[1-A]\wedge[A]\). There is no extra Bloch term and no further factor. The explicit factor \(1/2\) in \(\mathcal L\) is essential.

This is a universal function block, not an additional integration of the finite source. The result concerns maximal symbols and does not fix branch constants or terms invisible to that symbol.

## Function definition

Use the nested-sum convention

\[
\operatorname{Li}_{m,n}(x,y)=\sum_{N>j>0}\frac{x^N y^j}{N^m j^n}.
\]

For \(|A|,|B|<1\), define

\[
I(A,B)=\int_0^1\frac{dt}{t}\operatorname{Li}_2(tA)\operatorname{Li}_1(tB),
\qquad \operatorname{Li}_1(z)=-\log(1-z).
\]

The coefficient of \(A^mB^n\) in \(I(A,B)\) is \(1/[m^2n(m+n)]\). With \(N=m+n\), the exact identity

\[
\frac1{m^2nN}=\frac1{N^2m^2}+\frac1{N^3m}+\frac1{N^3n}
\]

therefore gives

\[
I(A,B)=\operatorname{Li}_{2,2}(B,A/B)
+\operatorname{Li}_{3,1}(B,A/B)
+\operatorname{Li}_{3,1}(A,B/A).
\]

The two \(\operatorname{Li}_{3,1}\) terms cancel under antisymmetrization, proving

\[
\mathcal L(A,B)=\frac12\int_0^1\frac{dt}{t}
\left[\operatorname{Li}_2(tA)\operatorname{Li}_1(tB)
-\operatorname{Li}_2(tB)\operatorname{Li}_1(tA)\right].
\]

The function is continued analytically from this domain. Coincident arguments satisfy \(\mathcal L(A,A)=0\); a symbolic substitution into the generic letter \(A-B\) must use that function limit first.

## Exact symbol

Write \(a=[A]\), \(b=[B]\), \(p=[1-A]\), \(q=[1-B]\), and \(c=[A-B]\). Constant signs in logarithmic letters are irrelevant to the maximal symbol. The 24-word symbol is the expansion of

\[
\begin{aligned}
\mathcal S(\mathcal L)={}&
\left[p\otimes(c-a)+q\otimes(b-c)\right]\otimes(a-b)\otimes(a-b)\\
&+\frac12\left(p\otimes a\otimes q\otimes b-q\otimes b\otimes p\otimes a\right)\\
&+\frac12(p\otimes q-q\otimes p)\otimes(a\otimes b+b\otimes a)\\
&-p\otimes q\otimes b\otimes b+q\otimes p\otimes a\otimes a.
\end{aligned}
\]

Every line except the second has a symmetric final tensor pair and is killed by \(\delta_{2,2}\). The second line maps to

\[
\frac12\left[(p\wedge a)\wedge(q\wedge b)-(q\wedge b)\wedge(p\wedge a)\right]
=(p\wedge a)\wedge(q\wedge b),
\]

which proves the boxed identity directly. In particular, the auxiliary letter \(A-B\) appears in the full function symbol but disappears from its \((2,2)\) cobracket.

The [script](qbar-dilog-wedge-lift.py) obtains this tensor independently from the existing linear-parameter symbol integrator with cutoff \(\delta<t<1\). The cutoff letter cancels. It checks the compact formula, antisymmetry, all three adjacent-slot integrability conditions in independent \(A,B\), the exact cobracket, and the series partial fraction identity. The [JSON artifact](qbar-dilog-wedge-lift.json) stores the complete symbol and check result. Reproduce with `uv run research/antipodal-amplitude-duality/work/qbar-dilog-wedge-lift.py`.

## Application to the finite source

Suppose the existing seven-wedge decomposition is

\[
\delta_{2,2}F_0=\sum_{i=1}^7 U_i\wedge V_i,
\]

and explicit dilogarithm arguments give

\[
U_i=\sum_\alpha u_{i\alpha}\,\delta\operatorname{Li}_2(A_{i\alpha}),
\qquad
V_i=\sum_\beta v_{i\beta}\,\delta\operatorname{Li}_2(B_{i\beta}).
\]

Then the explicit finite sum

\[
F_{\mathrm{mixed}}=\sum_{i,\alpha,\beta}
u_{i\alpha}v_{i\beta}\,\mathcal L(A_{i\alpha},B_{i\beta})
\]

has exactly the target nonclassical cobracket. The residual \(\mathcal S(F_0)-\mathcal S(F_{\mathrm{mixed}})\) has zero \(\delta_{2,2}\). This does not by itself provide an explicit classical function reconstruction of the residual, nor require that each mixed block use only the original source alphabet: the letters \(A_{i\alpha}-B_{i\beta}\) may enlarge that alphabet and cancel only after adding the remainder.

Seven is the minimum number of wedges between arbitrary weight-two factors for a rank-14 alternating matrix. It need not be the minimum number of individual \(\mathcal L(A,B)\) blocks after expanding those factors into dilogarithms. The choice of dilogarithm representative can alter the zero-cobracket remainder without altering the stated nonclassical match. The script exposes `compact_symbol()` and `specialize_symbol(a, b, factor_log)` for an exact rational-letter pullback using the caller's alphabet factorizer.

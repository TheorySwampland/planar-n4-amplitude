# Period-free sewing operator

The complete first-power period-free source has a single formal word operator at all logarithmic degrees. Expanding this independently derived operator through relative \(g^4\) reproduces the full NLL and NNLL BFKL generators at every moment, without fitting any final form-factor coefficient. The all-coupling expression here is a coordinate primitive; its physical use must include the endpoint and contour prescription at the requested order.

## Input and notation

Use the [period-free source reduction](period-free-bes.md), its [dispersion and chiral word map](period-free-dispersion.md), the [localized free fusion](localized-free-fusion.md), and the [commuting hierarchy](ope-word-hierarchy.md). All these statements concern the explicit terminal ansatz, not an independent uniqueness theorem for that physical transition.

Write \(q=g^2\), and define the formal series

\[
\chi_g(X)=\frac{\sqrt{1+4qX^2}-1}{2qX},
\qquad z(X)=g\chi_g(X),\qquad
gX=\frac{z(X)}{1-z(X)^2}.
\]

The apparent division by \(X\) is removable. Let \(\mathsf L,\mathsf R\) denote left and right concatenation by \(X\), and let \(\mathsf M_X\) denote shuffle multiplication by \(X\). These operations are distinct.

For independent times \(\mathbf t=(t_0,t_1,\ldots)\), let \(Q(\mathbf t)\) and \(A(\mathbf t)\) be the hierarchy solutions

\[
\partial_{t_m}Q=\tfrac12(QX^mQ-X^{m+2}),\qquad
A=e^{\sum_m t_m\mathsf L_m}1,\qquad
\delta_ZQ=2A\,\delta Z\,\operatorname{rev}A.
\]

Here \(Z=U\) is varied at fixed \(X=B-U\). The common-time differential operator associated with the \(n\)-th Bessel source is

\[
\Delta_n=\sum_{m\ge0}[X^m]\frac{z(X)^n}{X}\,\partial_{t_m}.
\]

Each coefficient at fixed \(q\) involves only finitely many terms. The common-time heat operator and the thermal multiplier are

\[
\mathcal H_g=
\exp\left[-\sum_{n\ge1}\frac{(-1)^{n-1}}n\Delta_n^2\right],
\]

\[
\mathcal F_g(\mathsf L,\mathsf R)=
\frac{(1-z(\mathsf L)^2)(1-z(\mathsf R)^2)
\sqrt{1+z(\mathsf L)z(\mathsf R)}}
{[(1+z(\mathsf L)^2)(1+z(\mathsf R)^2)]^{3/4}}.
\]

These are formal concatenation operators with rational coefficients. They are not ordinary powers or quotients of HPL functions.

## Complete primitive

The scalar momentum correction is \(-2ig\,z(X)\) per leg. Along the sewing curve, the sum of the two coordinate logarithms is \(2\ell\), with \(\ell=\log[(1-u)/u]\). The bilocal completion is a shuffle-algebra homomorphism, and \(\mathcal C(X)=2X\). Therefore multiplication by the external ordinary \(\ell\), before completion, is \(\mathsf M_X/2\).

Define a normal-ordered operator by placing every shuffle multiplication outside the concatenation operators:

\[
\mathcal P_g=
\sum_{j\ge0}\frac{(g/2)^j}{j!}
\mathsf M_X^{\,j}\,
[z(\mathsf L)+z(\mathsf R)]^j.
\]

The order is essential because \(\mathsf M_X\) does not commute with \(\mathsf L,\mathsf R\). The full coordinate primitive is

\[
\boxed{
P_{\rm FF}(g,t)=
\left.
\mathcal P_g\,\mathcal F_g\,\mathcal H_g\,Q(\mathbf t)
\right|_{t_{2r}=t(-1)^rC_rq^r,\ t_{2r+1}=0},
}
\tag{1}
\]

where \(C_r\) is the \(r\)-th Catalan number. All common-time derivatives act **before** substitution of this energy trajectory; differentiating the external \(t\) factors after substitution would add spurious terms.

To prove (1), the sum of the two \(n\)-th scalar source charges is represented by \(\Delta_n\) on \(A(p)A(q)\). Its quadratic source exponent is precisely \(\mathcal H_g\). The remaining elementary and thermal source terms are left concatenations on the two factors, producing \(\mathcal F_g\). The corrected Fourier phase gives \(\mathcal P_g\). Finally, the period-free energy fixes the displayed trajectory, for which \(\Theta=t\chi_g(X)\).

Applying these operations to \(\delta_ZQ=2A\,\delta Z\,\operatorname{rev}A\) gives the corresponding inserted bilocal product. Along the physical curve the \(X\) differential cancels, so the same logarithmic kernel integrates it. Localized free fusion allows the scalar source to be continued to the two paired kernels. The complete rational Born kernel differs from its logarithmic part only by a polynomial and a double pole; at source order \(q^m t^k\) these produce length at most \(k+2m\), below the primitive length \(k+2m+1\).

This establishes the formal coordinate primitive at every fixed source and moment order. The finite endpoint and the comparison of meromorphic and physical contours remain additional terms, and are not discarded by (1).

## NNLL expansion

The first source terms in (1) are particularly short. Define

\[
f_1=-\tfrac74(\mathsf L^2+\mathsf R^2)+\tfrac12\mathsf L\mathsf R,
\]

\[
f_2=\tfrac12f_1^2+
\tfrac{27}{8}(\mathsf L^4+\mathsf R^4)
-\tfrac12(\mathsf L^3\mathsf R+\mathsf L\mathsf R^3)
-\tfrac14\mathsf L^2\mathsf R^2.
\]

The heat and energy factors give \(Q+qT_1+q^2T_2+O(q^3)\), with

\[
T_1=-\partial_0^2Q-t\partial_2Q,
\]

\[
\begin{aligned}
T_2={}&\tfrac12\partial_0^4Q+2\partial_0\partial_2Q
+\tfrac12\partial_1^2Q
+t\partial_0^2\partial_2Q\\
&+2t\partial_4Q+\tfrac{t^2}{2}\partial_2^2Q.
\end{aligned}
\]

The momentum operator is

\[
\mathcal P_g=1+\frac q2\mathsf M_X(\mathsf L+\mathsf R)
+q^2\left[-\frac12\mathsf M_X(\mathsf L^3+\mathsf R^3)
+\frac18\mathsf M_X^2(\mathsf L+\mathsf R)^2\right]+O(q^3).
\]

To reduce shuffle multiplication exactly, use

\[
\mathsf M_X=E_X+\operatorname{left}X,\qquad
E_XX=X^2,\qquad
E_XQ=QX+\frac t2(QXQ-X^3).
\]

The last identity is proved by the linearized Riccati equation in the NLL sewing note. Combining the displayed source terms gives the exact finite polynomial identities

\[
\boxed{[q]P_{\rm FF}=2P_{\rm BFKL}^{\rm NLL},\qquad
[q^2]P_{\rm FF}=4W_{\rm BFKL}^{\rm NNLL}.}
\tag{2}
\]

The NNLL generator on the right is independently obtained from the primary spectral eigenvalue and impact factor in [bfkl-nnll-symbol-generator.md](bfkl-nnll-symbol-generator.md). Equation (2) is an identity in \(Q,X,t\), so it proves agreement at every moment, rather than extrapolating a truncated moment series.

The factors two and four follow from \(a_{\rm BFKL}=2g^2\). The subsequent [independent all-log BFKL transform](all-log-bfkl-word.md) now proves the general operator equality \([q^m]P_{\rm FF}=2^mW_{\rm BFKL}^{(m)}\) directly from the closed spectral measure. The finite source expansion above remains a normalization check of that unrestricted derivation.

## Scope and reproduction

The [all-log endpoint theorem](all-log-endpoint.md) and [all-relative-order pinch theorem](nnll-pinch.md) now complete the prescription comparison for every coefficient of (1). The resulting [conditional first-power sewing theorem](first-power-sewing.md) retains the terminal ansatz, mixed-sheet completeness, full two-variable MPL representation, and higher collinear powers as separate issues.

Run the script with uv run research/antipodal-amplitude-duality/work/period-free-sewing-operator.py. Its [exact record](period-free-sewing-operator.json) stores the finite source polynomials and zero residuals against both independently derived BFKL generators. The source construction does not use the independent form-factor anchor.

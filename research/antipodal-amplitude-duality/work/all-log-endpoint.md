# All-log endpoint invariance

Every positive source-order correction to the maximal-length endpoint of the [period-free FF primitive](period-free-sewing-operator.md) vanishes, at every moment. Its endpoint is exactly the Born endpoint. The proof retains the normal ordering of the momentum operator and uses a formal inverse Zhukowski change of variables; it is not an extrapolation of the NLL and NNLL cancellations.

Write \(q=g^2\), and let \(P_{\rm FF}(g,t)\) be the source primitive defined in that note. For all \(m\ge1\) and \(k\ge0\),

\[
\boxed{\operatorname{FP}_{x=0}
\mathbb B\!\left([q^m]\partial_t^kP_{\rm FF}(g,0)\right)=0.}
\tag{1}
\]

At source order zero, the existing [Born endpoint](bfkl-endpoint-contact.md) remains unchanged. This theorem concerns the period-free source representation and its maximal iterated length. It does not by itself identify a physical contour or an all-order amplitude generator.

## Source in the monotone quotient

Use the quotient \(BU=0\), since only the words \(U^aB^b\) survive the bilocal endpoint. As in [nnll-endpoint.md](nnll-endpoint.md), represent

\[
U=\begin{pmatrix}z&z\\0&0\end{pmatrix},\qquad
B=\begin{pmatrix}0&0\\0&w\end{pmatrix},\qquad
X=B-U=\begin{pmatrix}-z&-z\\0&w\end{pmatrix}.
\]

Diagonalize \(X\) by

\[
X=T\begin{pmatrix}-z&0\\0&w\end{pmatrix}T^{-1},
\qquad
T=\begin{pmatrix}1&-z/(z+w)\\0&1\end{pmatrix}.
\]

The hierarchy solution in this eigenbasis has stationary diagonal entries \(z,w\), and off-diagonal entry

\[
\widetilde Q_{12}=
\frac{2zw}{z+w}
\exp\left[\frac12\sum_{m\ge0}t_m
\{z(-z)^m+w^{m+1}\}\right].
\tag{2}
\]

Indeed the \(m\)-th Riccati flow multiplies this off-diagonal entry by \(\{z(-z)^m+w^{m+1}\}/2\), while its diagonal flow vanishes identically.

Set

\[
\chi_g(z)=\frac{\sqrt{1+4qz^2}-1}{2qz},\qquad
\alpha=g\chi_g(z),\quad \beta=g\chi_g(w).
\]

The \(n\)-th common-time source derivative acts on (2) with eigenvalue

\[
\Delta_n\longmapsto\frac12\{\beta^n-(-\alpha)^n\}.
\]

The heat operator therefore multiplies (2) by

\[
\exp\left[-\frac14\sum_{n\ge1}\frac{(-1)^{n-1}}n
\{\beta^n-(-\alpha)^n\}^2\right]
=\frac{\sqrt{1-\alpha\beta}}
{[(1+\alpha^2)(1+\beta^2)]^{1/4}}.
\tag{3}
\]

The source prefactor, evaluated on the off-diagonal eigenvalues \((-z,w)\), contributes

\[
\frac{(1-\alpha^2)(1-\beta^2)\sqrt{1-\alpha\beta}}
{[(1+\alpha^2)(1+\beta^2)]^{3/4}}.
\]

After the physical energy trajectory is substituted, the off-diagonal source before the momentum operator is thus

\[
\boxed{\widetilde S_{12}=
\frac{2zw}{z+w}\,G(z,w)\,
\exp\left[\frac t2\{\chi_g(z)+\chi_g(w)\}\right],}
\tag{4}
\]

\[
G(z,w)=
\frac{(1-\alpha^2)(1-\beta^2)(1-\alpha\beta)}
{(1+\alpha^2)(1+\beta^2)}.
\]

The diagonal source terms are independent of \(t\); explicitly they are
\(z(1-\alpha^2)^2/(1+\alpha^2)\) and
\(w(1-\beta^2)^2/(1+\beta^2)\). Consequently, at every positive moment \(k\ge1\), the diagonal vanishes and (4) is also the ordinary off-diagonal coefficient in the original monotone basis. No pure-word term has been discarded at such a moment.

## Normal ordering at the endpoint

Write \(\ell=\log[(1-u)/u]\). The common-cutoff finite-part map is

\[
\mathfrak E_0(z^aw^b)=\frac{(-\ell)^a\ell^b}{a!\,b!}.
\tag{5}
\]

On mixed monotone words, shuffle multiplication by \(X=B-U\) becomes

\[
\mathsf M_X=-z^2\partial_z+w^2\partial_w-z+w.
\]

The insertion multiplicities are \(a+1\) for the extra \(U\) and \(b+1\) for the extra \(B\). Applying (5) therefore gives the exact identity

\[
\mathfrak E_0\mathsf M_X=2\ell\,\mathfrak E_0.
\tag{6}
\]

The concatenation operator \(z(\mathsf L)+z(\mathsf R)\), using the source notation \(z(X)=g\chi_g(X)\), multiplies the off-diagonal entry in the \(X\) eigenbasis by \(\beta-\alpha\). Because the momentum operator is normal ordered with all shuffle operations outside, (6) converts it at the endpoint into

\[
\sum_{j\ge0}\frac{(g\ell)^j}{j!}(\beta-\alpha)^j
=\exp[g\ell(\beta-\alpha)].
\tag{7}
\]

Replacing the normal-ordered series by an un-ordered exponential before applying (6) would not justify (7).

For every positive moment, the complete endpoint is consequently

\[
\mathfrak E_0\left[
\frac{2zw}{z+w}G(z,w)
\left(\frac{\chi_g(z)+\chi_g(w)}2\right)^k
e^{g\ell(\beta-\alpha)}
\right].
\tag{8}
\]

Since \(\chi_g\) is odd, \(\chi_g(z)+\chi_g(w)\) is divisible by \(z+w\) at every source order. For \(k\ge1\), the expression in (8) is therefore a formal power series in \(q\) with polynomial coefficients in \(z,w,\ell\). This removes any need to assign an independent expansion or finite part to \(1/(z+w)\).

## Formal residue change

The map (5) has the formal double-residue representation

\[
\mathfrak E_0F=
\operatorname{Res}_{z=w=0}
F(z,w)e^{-\ell/z+\ell/w}\frac{dz}{z}\frac{dw}{w}.
\tag{9}
\]

This is coefficientwise residue extraction, not a choice of analytic integration cycles. Make the formal change

\[
r=\chi_g(z),\qquad s=\chi_g(w),\qquad
z=\frac r{1-qr^2},\quad w=\frac s{1-qs^2}.
\tag{10}
\]

Both substitutions have linear coefficient one, so formal residues are invariant. The momentum correction in (7) cancels the nonlinear part of the reciprocal exponential exactly:

\[
-\frac{\ell}{z}+\frac{\ell}{w}+g\ell(\beta-\alpha)
=-\frac{\ell}{r}+\frac{\ell}{s},
\qquad
g(\beta-\alpha)=q(s-r).
\tag{11}
\]

The source and Jacobians also cancel exactly. In the new variables,

\[
\frac{2zw}{z+w}
=\frac{2rs}{(r+s)(1-qrs)},\qquad
G=
\frac{(1-qr^2)(1-qs^2)(1-qrs)}
{(1+qr^2)(1+qs^2)},
\]

\[
\frac{dz}{z}=\frac{1+qr^2}{r(1-qr^2)}\,dr,
\qquad
\frac{dw}{w}=\frac{1+qs^2}{s(1-qs^2)}\,ds.
\]

Thus

\[
\boxed{\frac{2zw}{z+w}G\,\frac{dz}{z}\frac{dw}{w}
=\frac{2}{r+s}\,dr\,ds.}
\tag{12}
\]

The energy moment in (8) becomes \((r+s)^k/2^k\). Combining (8)–(12) proves, for every \(k\ge1\),

\[
\boxed{
\operatorname{FP}_{x=0}\mathbb B(\partial_t^kP_{\rm FF})
=2^{1-k}\operatorname{Res}_{r=s=0}
(r+s)^{k-1}e^{-\ell/r+\ell/s}\,dr\,ds.}
\tag{13}
\]

The right side is independent of \(q\). Expanding the polynomial gives precisely the known Born endpoint

\[
2^{1-k}\sum_{a=1}^k
\binom{k-1}{a-1}
\frac{(-\ell)^a\ell^{k+1-a}}{a!\,(k+1-a)!}
=T_k(0,\ell).
\]

Hence every positive source-order endpoint vanishes at every positive moment.

## Zeroth moment

At \(k=0\), the source diagonal terms must be retained. They can be handled without separating the rational pieces in (4).

The full source primitive is invariant under word reversal and under interchange \(U\leftrightarrow B\). Reversal invariance follows because the hierarchy flow preserves palindromic words, the common-time heat derivatives preserve that property, the left/right source prefactor is symmetric, and both the symmetric concatenation multiplier and shuffle multiplication preserve reversal.

For interchange, \(X\mapsto-X\), and the hierarchy times transform as \(t_m\mapsto(-1)^mt_m\). Each \(\Delta_n\) has interchange parity \(n-1\), so \(\Delta_n^2\) is invariant. The physical energy trajectory has only even-indexed times. The source prefactor is invariant when both of its odd functions \(z(\mathsf L),z(\mathsf R)\) change sign. In each normal-ordered momentum term, the sign from \(\mathsf M_X^j\) cancels the sign from its \(j\) concatenation multipliers. This proves interchange invariance of the complete primitive.

Combining reversal and interchange makes the coefficient of \(U^aB^b\) equal to that of \(U^bB^a\), including the pure-word cases. At source order \(q^m\) and moment zero, the homogeneous length is \(2m+1\), which is odd. Under (5), each paired contribution changes sign. Therefore its finite part vanishes. This establishes (1) also for \(k=0\), while retaining all pure-word contributions.

## Scope and reproduction

The result extends the [NLL](nll-endpoint.md) and [NNLL](nnll-endpoint.md) endpoint cancellations to all source orders of the explicit period-free transition representation. It leaves the Born endpoint unchanged, so the known Born pinch correction remains necessary at source order zero. Positive-weight periods and shorter-length terms are not determined here. Physical contour comparison, terminal-ansatz completeness, and the all-order amplitude identification remain separate requirements.

Run the script with uv run research/antipodal-amplitude-duality/work/all-log-endpoint.py from the repository root.

[all-log-endpoint.py](all-log-endpoint.py) checks the exact rational Jacobian and momentum-exponent identities, the mixed shuffle map, and direct source expansions through \(q^3\) at moments one and three. The [JSON record](all-log-endpoint.json) preserves their normalization. The proof for every order is the formal residue change and symmetry argument above.

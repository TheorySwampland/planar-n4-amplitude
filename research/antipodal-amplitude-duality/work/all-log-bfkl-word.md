# All-log BFKL word primitive

The independent period-free BCHS eigenvalue and measure transform exactly into the all-log form-factor coordinate operator. The equality holds as a formal word series, before any truncation in coupling or collinear logarithm:

\[
\boxed{P_{\rm BFKL}(g,t)=P_{\rm FF}(g,t).}
\tag{1}
\]

Both sides use \(q=g^2\), \(a_{\rm BFKL}=2q\), and \(t=a_{\rm BFKL}\log v\). The equality is between the independent Fourier–Mellin word transform derived below and equation (1) of [period-free-sewing-operator.md](period-free-sewing-operator.md). It includes every relative source order and every moment. In particular, it explains the previously established factors \([q]P_{\rm FF}=2P_{\rm NLL}\) and \([q^2]P_{\rm FF}=4W_{\rm NNLL}\) without extrapolating those checks.

This is a coefficientwise maximal-length operator identity. The form-factor coordinate source still uses its stated finite-coupling terminal ansatz and localized fusion assumptions. Its integration endpoints and physical contour contacts must accompany the primitive; equation (1) does not silently set them to zero. It also does not prove the ambient cut/restriction identification, higher collinear powers, or the full two-variable antipodal conjecture.

## Independent spectral input

The [period-free dispersion](period-free-dispersion.md) and [period-free BFKL measure](period-free-bfkl-measure.md) derive the following expressions from BCHS, independently of the form-factor source. Write

\[
c=|n|/2,\qquad d=r^2+c^2,\qquad
x_\pm=x(r\pm ic),\qquad
x(z)=\frac{z+\sqrt{z^2-4q}}2,
\]

\[
p=x_+x_-,\qquad
R=\left(1-\frac q{x_+^2}\right)\left(1-\frac q{x_-^2}\right).
\]

Let \(E(r,n)\) be the leading DDP eigenvalue, including its rational term. The spectral coordinate, eigenvalue, and measure are

\[
\nu=\frac{x_++x_-}{2},\qquad
-\omega=2q\mathcal B_gE,
\qquad
\mathcal B_g=\sum_{a\ge0}\frac{q^a\partial_r^{2a}}{a!(a+1)!},
\tag{2}
\]

\[
\mu(r)=\frac q p\left(1-\frac q p\right)^{1/2}R^{-3/4}
\exp\!\left[-\sum_{j\ge1}j q^j(\mathcal O_jE)^2\right],
\]

\[
\mathcal O_j=\sum_{a\ge0}\frac{q^a\partial_r^{j-1+2a}}{a!(j+a)!}.
\tag{3}
\]

The Jacobian bridge is \(\mu(r)dr=q\Phi_{\rm Reg}(\nu,n)d\nu/(\nu^2+c^2)\). Therefore the Born-normalized integrand at fixed \(r\), apart from the original Fourier phase and angular signature, is

\[
\frac d p\left(1-\frac q p\right)^{1/2}R^{-3/4}
e^{2i(\nu-r)\ell}
\exp\!\left[-\sum_{j\ge1}j q^j(\mathcal O_jE)^2\right]
e^{t\mathcal B_gE},
\quad \ell=\log\frac{1-u}{u}.
\tag{4}
\]

No Jacobian is dropped in (4): it has already been absorbed by the exact change from the DDP measure to \(\mu(r)dr/q\). The all-log transform below is applied coefficientwise with the DDP prescription; it is not a replacement of that prescription by the unmodified BCHS displaced contour.

## Universal insertion map

Use the free algebra on \(X,Z\), with \(Q(0)=X+2Z\), and the commuting hierarchy derivations

\[
\partial_mX=0,\qquad
\partial_mQ=\frac12(QX^mQ-X^{m+2}),\qquad m\ge0.
\tag{5}
\]

The multiple-mark theorem of [bfkl-nnll-symbol-generator.md](bfkl-nnll-symbol-generator.md) gives

\[
\delta_jX=0,\qquad
\delta_jQ=\frac12(Q+X)X^{j-1}(Q-X)
=\partial_{j-1}Q+\frac12[X^j,Q].
\tag{6}
\]

Thus, as derivations on the entire free algebra,

\[
\delta_j=\partial_{j-1}+\frac12\operatorname{ad}_{X^j}.
\]

Set \(D=-i\partial_r\). At the holomorphic nonzero-spin residues, the regular digamma derivative contributes \((-1)^ss!h_{s+1}\), while the rational part of \(D^sE\) contributes the opposite inner derivation. The complete insertion operator is consequently

\[
\begin{aligned}
\mathscr A_s
&=(-1)^ss!\delta_{s+1}
+\frac{(-1)^{s+1}s!}{2}(\mathsf L^{s+1}-\mathsf R^{s+1})\\
&=\boxed{(-1)^ss!\partial_s},
\end{aligned}
\tag{7}
\]

where \(\mathsf L,\mathsf R\) prepend and append \(X\). The cancellation in (7) uses the rational term of the leading eigenvalue; keeping only the digamma part would miss it.

Since \(\partial_r=iD\), the universal ordinary-derivative rule is

\[
\boxed{\partial_r^sE\longmapsto(-i)^ss!\partial_s.}
\tag{8}
\]

Products of spectral insertions map to compositions of these commuting derivations. Rational insertions map to commuting functions of \(\mathsf L,\mathsf R\), which also commute with every \(\partial_m\) because \(\partial_mX=0\). Thus (8) applies directly to the exponentials in (4), not just to one marked factor or finitely many moments.

## Energy trajectory

Applying (8) to (2) gives

\[
\mathcal B_gE\longmapsto
\sum_{a\ge0}(-1)^a\frac{(2a)!}{a!(a+1)!}q^a\partial_{2a}
=\sum_{a\ge0}(-1)^aC_aq^a\partial_{2a},
\tag{9}
\]

where \(C_a\) is a Catalan number. Therefore the transformed energy is exactly the form-factor hierarchy trajectory

\[
t_{2a}=t(-1)^aC_aq^a,\qquad t_{2a+1}=0.
\tag{10}
\]

Define the regular formal series

\[
\chi_g(X)=\frac{\sqrt{1+4qX^2}-1}{2qX},\qquad
z(X)=g\chi_g(X),\qquad
gX=\frac{z(X)}{1-z(X)^2}.
\tag{11}
\]

The trajectory has \(\Theta=t\chi_g(X)\), exactly as on the form-factor side.

## Heat operator

Define

\[
\Delta_j=\sum_{m\ge0}[X^m]\frac{z(X)^j}{X}\,\partial_m.
\]

Lagrange inversion of (11), equivalently the power of the Catalan generating function, gives

\[
\frac{z(X)^j}{X}
=jg^j\sum_{a\ge0}(-1)^a
\frac{(j+2a-1)!}{a!(j+a)!}q^aX^{j+2a-1}.
\tag{12}
\]

Using (8) in (3), one obtains

\[
\boxed{\mathcal O_jE\longmapsto
\frac{(-i)^{j-1}}{jg^j}\Delta_j.}
\tag{13}
\]

The apparent negative power of \(g\) cancels the leading \(g^j\) of \(\Delta_j\). Consequently the complete spectral quadratic exponent becomes

\[
\boxed{
\exp\!\left[-\sum_{j\ge1}j q^j(\mathcal O_jE)^2\right]
\longmapsto
\mathcal H_g=
\exp\!\left[-\sum_{j\ge1}\frac{(-1)^{j-1}}j\Delta_j^2\right].}
\tag{14}
\]

This is precisely the independently derived form-factor common-time heat operator. Multiple marks in (6) include repeated-index contributions, so no additional diagonal term or combinatorial correction is required in (14).

## Algebraic factor

For \(\chi_\pm=V\pm N/2\), the rational Fourier–Mellin rules give \(\chi_-\mapsto-\mathsf L\), \(\chi_+\mapsto-\mathsf R\). Since

\[
\frac1{r\pm ic}=-i\chi_\pm,
\]

the Zhukowski relation implies

\[
\boxed{\frac1{x_+}\longmapsto i\chi_g(\mathsf R),\qquad
\frac1{x_-}\longmapsto i\chi_g(\mathsf L).}
\tag{15}
\]

Write \(z_L=z(\mathsf L)\), \(z_R=z(\mathsf R)\). Then

\[
\frac q p\longmapsto-z_Lz_R,\quad
R\longmapsto(1+z_L^2)(1+z_R^2),
\]

\[
\frac d p
=\left(1+\frac q{x_+^2}\right)\left(1+\frac q{x_-^2}\right)
\longmapsto(1-z_L^2)(1-z_R^2).
\]

The entire algebraic factor in (4) therefore becomes

\[
\boxed{
\mathcal F_g(\mathsf L,\mathsf R)=
\frac{(1-z_L^2)(1-z_R^2)\sqrt{1+z_Lz_R}}
{[(1+z_L^2)(1+z_R^2)]^{3/4}}.}
\tag{16}
\]

This agrees with the form-factor thermal multiplier without an extra normalization or scalar function.

## Fourier phase and order

The same Zhukowski relation gives

\[
\nu-r=-\frac q2\left(\frac1{x_+}+\frac1{x_-}\right)
\longmapsto-\frac{ig}{2}(z_L+z_R).
\tag{17}
\]

At fixed transverse coordinate, each ordinary factor \(\ell\) multiplies the transformed function after the spectral insertion has been evaluated. Let \(\mathsf M_X\) denote shuffle multiplication by \(X\). Since \(\mathcal C(X)=2X\), ordinary multiplication by \(\ell\) is represented before completion by \(\mathsf M_X/2\). Expanding the phase in (4) therefore gives the exact normal-ordered operator

\[
\boxed{
\mathcal P_g=
\sum_{j\ge0}\frac{(g/2)^j}{j!}
\mathsf M_X^{j}[z(\mathsf L)+z(\mathsf R)]^j.}
\tag{18}
\]

Every shuffle multiplication stands to the left of the rational insertion operators. Commuting it through them would change the answer. The same coefficient follows in the holomorphic residue chart, where the Fourier exponent is \(i\nu\log w\) and multiplication by \(\log w\) is one shuffle by \(X\).

Combining (9), (14), (16), and (18) proves the independent BFKL primitive

\[
\boxed{
P_{\rm BFKL}(g,t)=
\left.\mathcal P_g\mathcal F_g\mathcal H_gQ(\mathbf t)
\right|_{t_{2a}=t(-1)^aC_aq^a,\,t_{2a+1}=0}.
}
\tag{19}
\]

Common-time derivatives act before the trajectory substitution. Equation (19) is identical to the independent coordinate source operator, proving (1).

## Formal zero mode

The marked map retains the bare holomorphic zero-mode word \(X\). The higher-period Taylor coefficients of \(E(r,0)\) remain excluded by the maximal-length filtration. It is nevertheless necessary to ensure that the algebraic prefactor and phase do not generate an extra period-free zero-mode polynomial.

Specialize \(Q=X\). Every hierarchy flow vanishes, so the energy and heat factors do nothing. Equation (16) reduces to

\[
f(X)=\mathcal F_gX=X\frac{(1-z^2)^2}{1+z^2}.
\]

On pure powers, \(\mathsf M_XX^n=(n+1)X^{n+1}\). Hence the coefficient of \(X^N\), \(N\ge1\), after applying (18) is

\[
\begin{aligned}
[X^N]\sum_{j\ge0}\frac{g^j}{j!}\mathsf M_X^j[z(X)^jf(X)]
&=[X^N]f(X)(1+gXz(X))^N\\
&=[X^{N-1}]\frac{(1-z^2)^{2-N}}{1+z^2}.
\end{aligned}
\]

Changing the coefficient residue with \(X=z/[g(1-z^2)]\) gives

\[
g^{N-1}\operatorname{Res}_{z=0}z^{-N}dz=\delta_{N,1}.
\]

The constant term is zero, proving the exact identity

\[
\boxed{\left.P_{\rm BFKL}(g,t)\right|_{Q=X}
=\mathcal P_g\mathcal F_gX=X.}
\tag{20}
\]

Thus the coefficientwise DDP half-residue sector is preserved, with no new positive-order pure-\(X\) contribution. Equation (20) is a formal residue statement; it does not assert an unregulated finite-coupling contour deformation through the BCHS shrinking cut.

## Consequence and scope

At relative source order \(q^m\), let \(W_{\rm BFKL}^{(m)}\) be the generating insertion defined with the DDP expansion parameter \(a\). The all-log equality gives

\[
\boxed{[q^m]P_{\rm FF}=2^mW_{\rm BFKL}^{(m)},\qquad m\ge0.}
\tag{21}
\]

The coefficient \([q^mt^k]\) has length \(k+2m+1\), and its real-line completion uses only \(u,1-u\). This proves the first-power coordinate-symbol comparison for every logarithmic order, under the independently stated spectral and terminal inputs. The phase-generated periods, Regge-pole cosine, and logarithm products have shorter length after extracting the single discontinuity; the existing clockwise sign and energy-scale convention are unchanged.

The physical interpretation must still include the separately established or outstanding endpoint/contact identities at each scope being claimed. In particular, (19) alone does not prove the all-order lower sewing endpoint vanishes or equals its physical contour correction. No inference about terminal uniqueness, additional mixed-sheet states, full two-variable MPL closure, higher collinear powers, or the ambient cut/restriction interchange is made here.

The subsequent [all-log endpoint theorem](all-log-endpoint.md) and [all-relative-order pinch theorem](nnll-pinch.md) supply those terms. Their combination with (19) is recorded as the [conditional first-power sewing theorem](first-power-sewing.md), with the terminal and global qualifications retained.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/all-log-bfkl-word.py
```

The script certifies the scalar algebraic identities underlying (12), (16), (17), and the exact residue cancellation in (20), and records the universal marked cancellation (7). It does not generate another finite logarithmic tower or use a form-factor coefficient. The all-order proof is the operator derivation (6)–(19); [all-log-bfkl-word.json](all-log-bfkl-word.json) stores its normalization and qualifications.

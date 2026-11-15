# Upper endpoint reflection

Physical reversal resolves the apparent odd-function sign mismatch: it exchanges \(E_1,E_4\), fixes \(O_1=f_{-,1}+f_{-,4}\), and fixes \(T_1\) on the transported triangle-root branch. Thus the reflected lower-endpoint coefficient is minus the required upper coefficient, even when \(O_1\ne0\). However, the exact reflection does not preserve the fixed transverse insertion path used by the source calculation. It changes a genuine transverse direction, not only the regulator scale. This leaves a precise deformation/normal-direction condition before reflection becomes an all-loop endpoint theorem.

The coefficient action is proved in [qbar-dihedral-prefactor.md](qbar-dihedral-prefactor.md). The finite path and its obstruction are calculated here in [upper-endpoint-reflection.py](upper-endpoint-reflection.py), with exact data in [upper-endpoint-reflection.json](upper-endpoint-reflection.json). No completed loop-symbol integral is rerun.

## Physical reversal

For the periodic four-point configuration, reverse the external momentum order by

\[
(p_1,p_2,p_3,p_4)\mapsto(p_2,p_1,p_4,p_3).
\]

In periodic momentum twistors this is

\[
Z'_i=MZ_{3-i},\qquad M=\operatorname{diag}(I_2,-I_2),
\qquad \chi'_i=-\chi_{3-i}.
\tag{1}
\]

The inverse index direction and \(M\) together preserve the positive period \(P(\lambda,\mu)=(\lambda,\mu+\lambda)\). The corresponding region coordinates obey \(X'_i=-X_{4-i}\), so the physical momenta have the displayed permutation without an additional overall sign.

The exact prefactor calculation gives \(R_i\mapsto R_{5-i}\), \(\bar R_i\mapsto\bar R_{5-i}\). The first triangle is fixed: its region/fermion differences and its root \(r_2^2=\lambda(u_1,u_3,1)\) are preserved. Keeping the root branch by continuation therefore gives

\[
E_1\leftrightarrow E_4,\qquad O_1\mapsto O_1,
\qquad T_1\mapsto T_1.
\tag{2}
\]

These statements apply to coefficient functions at any loop within the stated leading-singularity ansatz and physical dihedral symmetry. They do not depend on the two-loop odd symbols vanishing. The linear redundancy among the four odd prefactors causes no ambiguity in the invariant combination \(O_1\).

Let

\[
L=E_1-E_4+O_1-T_1,\qquad
U=E_1-E_4-O_1+T_1.
\]

Equation (2) implies \(\mathscr R L=-U\) on the reflected finite path. This uses physical reversal, rather than exchanging the two roots of the same spurious divisor. The latter operation alone was shown in [cut-relative-lift.md](cut-relative-lift.md) to leave the wrong odd sign.

## Exact transverse path

Enlarge the insertion by a parameter \(\rho\):

\[
Z_4=Z_3-\epsilon Z_2+\epsilon\tau PZ_1
+\epsilon^2\rho PZ_2.
\tag{3}
\]

The existing source path has \(\rho=1\). Set \(w=1-u-v\),

\[
d=1-\epsilon+\epsilon^2\rho,\qquad
h=1+\epsilon\tau,\qquad
D=v\tau-\epsilon\rho(u+v).
\]

After (1), a period-preserving linear frame transformation and projective column rescalings restore the canonical first three twistors. The new insertion has exactly the same form (3), with

\[
\begin{aligned}
v'&=\frac{w}{h},&
u'&=\frac{1-v-\epsilon}{d}-\frac{w}{h},\\
\epsilon'&=\frac{\epsilon D}{vh},&
\tau'&=\frac{[v+\epsilon\rho(1-v)]h}{dD},\\
\rho'&=\frac{v\rho w h}{D^2}.&&
\end{aligned}
\tag{4}
\]

For completeness, take \(A=\operatorname{diag}(d^{-1},h^{-1})\begin{psmallmatrix}0&1\\1&0\end{psmallmatrix}\) and \(C=\operatorname{diag}(A,-A)\). The four canonical reflected columns are

\[
dCZ_2,\qquad hCZ_1,\qquad CZ_0,
\qquad (1+\epsilon^2\rho/v)CZ_{-1}.
\]

Substituting (4) into (3) reproduces each column exactly. This is a rational identity at finite regulator, away from the displayed coordinate-chart denominators; it is not an asymptotic fit.

At fixed finite \(\tau\), the leading normal map is

\[
(u,v,\tau,\rho,\epsilon)
\mapsto
\left(u,w,\frac1\tau,\frac{\rho w}{v\tau^2},\epsilon\tau\right).
\tag{5}
\]

In particular, the unit-\(\rho\) path does not map back to a unit-\(\rho\) path. Matching only the ordinary collinear invariant suggests the familiar effective regulator \(\epsilon\sqrt{w/v}\), but this does not match every transverse invariant.

## Invariant direction test

The generalized path has

\[
u_3=\epsilon^2\rho w+O(\epsilon^3),\qquad
\mathrm{tr}_5^2=
\epsilon^2w^2\frac{(\rho u-\tau v)^2}{(1+\tau)^2}
+O(\epsilon^3).
\tag{6}
\]

The script obtains the second formula directly from the determinant of the four external-momentum Gram matrix. The zero and first-order coefficients vanish exactly. It retains only the second-order coefficient, avoiding an unnecessary full finite rational determinant.

Consequently the normal-direction invariant is

\[
\nu:=\lim_{\epsilon\to0}\frac{\mathrm{tr}_5^2}{u_3}
=\frac{w(\rho u-\tau v)^2}{\rho(1+\tau)^2}.
\tag{7}
\]

It is preserved by the full normal map (5). If one instead resets \(\rho'=1\), keeping only \(v\leftrightarrow w\), \(\tau\mapsto1/\tau\), the reflected unit-path value is

\[
\nu_{\rm reset}=
\frac{v(u\tau-w)^2}{(1+\tau)^2},
\]

which is generically different from \(\nu|_{\rho=1}\). At \((u,v,\tau)=(1/3,1/5,2)\), the values are respectively \(1/1125\) and \(7/30375\). A scalar rescaling of \(\epsilon\) cannot change this ratio. Thus the omitted direction is geometrically meaningful.

The earlier [two-loop even-symbol reflection](qbar-cyclic-relation.md) remains an exact property of those computed leading coefficient tensors. Equations (6)–(7) show why that property must not be inferred at arbitrary loop order solely from finite dihedral symmetry and a regulator rescaling. It can require additional independence from the transverse direction or a controlled deformation between the two paths.

## Endpoint order

The failure of path closure also affects uniform endpoint transport. For \(\epsilon>0\), \(\tau=T/\epsilon\), and fixed \(T>0\), equation (4) gives

\[
\epsilon'\to\frac{T}{1+T},\qquad
\tau'\sim\epsilon\frac{1+T}{T},\qquad
\rho'\sim\epsilon^2\frac{\rho w(1+T)}{vT^2}.
\]

The new configuration is still physically collinear, but smallness is carried by \(\rho'\) rather than by \(\epsilon'\). Its canonical three-point parameters also move:

\[
v'\to\frac{w}{1+T},\qquad
u'\to1-v-\frac{w}{1+T}.
\]

At deeper right scales, the new canonical base can itself approach a simplex boundary. Therefore a left-endpoint estimate proved only for \(\rho=1\), small \(\epsilon\), and a compact interior set of canonical external parameters cannot simply be applied to the reflected right region. A joint boundary resolution or equivalent uniform deformation argument is needed.

A sufficient additional input would be a normal expansion of each required coefficient in logarithms of the intrinsic collinear invariant, with coefficients independent of the remaining transverse direction, together with uniform control as the longitudinal endpoint is approached. No such all-loop theorem is established here. First-entry restrictions or a finite list of successful loop checks alone have not been substituted for it.

## Scope

The exact result is the physical coefficient transport, the finite generalized-path map, and an invariant witness that the standard path is not closed. It resolves the algebraic odd sign while isolating the remaining analytic/path requirement. The completed three-loop source and its separately proved two-loop-input endpoint estimates are unaffected. No all-loop upper-endpoint closure, physical source-to-cut map, or MPL theorem is claimed.

```sh
uv run research/antipodal-amplitude-duality/work/qbar-dihedral-prefactor.py
uv run research/antipodal-amplitude-duality/work/upper-endpoint-reflection.py
```

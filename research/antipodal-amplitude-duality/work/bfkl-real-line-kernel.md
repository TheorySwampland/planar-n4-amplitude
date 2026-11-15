# BFKL kernel on the real boundary line

The form-factor edge maps to the positive real multi-Regge coordinate, with a useful cancellation of the BFKL energy-scale shift. The standard two-loop Mandelstam discontinuity then reproduces the proposed boundary first-entry tail modulo a single \(\zeta_3\) constant. The Fourier–Mellin formula also gives an all-loop leading-logarithm boundary target and an explicit three-loop coefficient.

These results concern the physical Mandelstam continuation of the amplitude. They do not identify an ordinary Euclidean one-gluon residue with that continuation, and they do not prove that taking a channel cut commutes with restriction to the discriminant surface. The latter remains a separate requirement of the source-to-cut mechanism.

## Coordinate and energy scale

Write the form-factor variables as \((u,v,b-v)\), with \(b=1-u\), and take \(v\to0^+\) at fixed \(0<u<1\). In the standard Regge order choose

\[
(u_1,u_2,u_3)=(\hat v,\hat w,\hat u),\qquad
\lambda=1-u_1,\qquad x=u_2/\lambda,\quad y=u_3/\lambda.
\]

Direct substitution of the antipodal map gives the exact identities

\[
\lambda=\frac{v}{b(u+v)},\qquad
x=\frac{u(u+v)}{1-v},\qquad
y=\frac{b(b-v)}{1-v}.
\tag{1}
\]

The usual definition \(x=1/|1+z|^2\), \(y=|z|^2/|1+z|^2\) therefore yields

\[
z=\bar z=\frac bu>0,
\qquad x\to u^2,\quad y\to b^2.
\tag{2}
\]

Here \(z\) is the variable called \(w\) in [Dixon–Duhr–Pennington, arXiv:1207.0186v2, §2](https://arxiv.org/html/1207.0186v2#S2). Their SVHPL argument is instead \(-z\). The physical angular phase on (2) is zero; the Fourier signature \((-1)^n\) remains present.

Set

\[
A=\log u,\qquad B=\log b,\qquad Y=\log(1-\hat v).
\]

Then

\[
Y=\log v-A-B+O(v),\qquad
\frac12\log\frac{|z|^2}{|1+z|^4}=A+B.
\]

Consequently the energy combination in the Regge exponential simplifies to

\[
Y+i\pi+\frac12\log\frac{|z|^2}{|1+z|^4}
=\log v+i\pi+O(v).
\tag{3}
\]

Equivalently, \(\sqrt{\hat w\hat u}=v[1+O(v)]\). A comparison with the form-factor boundary can therefore use \(v^{-\omega}\) directly, without a remaining \(u\)-dependent shift of the energy variable. When coefficient functions are expressed in powers of \(Y\) instead, this shift must be restored.

## Transform convention

Use \(a=\lambda_{\rm tHooft}/(8\pi^2)=2g^2\). For the clockwise continuation \(u_1\mapsto e^{-2\pi i}|u_1|\), the standard Regge formula has

\[
e^{R+i\pi\delta}
=\cos(\pi\omega_{ab})
+\frac{i\pi a}{2}\,
\mathcal I_z\!\left[
\Phi_{\rm Reg}\,e^{-\omega(Y+i\pi+\log(ub))}
\right],
\tag{4}
\]

\[
\mathcal I_z[f]=\frac1\pi\sum_{n\in\mathbb Z}(-1)^n
\int_{\mathbb R}\frac{d\nu}{\nu^2+n^2/4}\,
z^{2i\nu}f(\nu,n).
\tag{5}
\]

The required leading input is

\[
\omega=-aE+O(a^2),\qquad \Phi_{\rm Reg}=1+O(a),
\]

\[
E(\nu,n)=-\frac{|n|}{2(\nu^2+n^2/4)}
+\psi(1+i\nu+|n|/2)+\psi(1-i\nu+|n|/2)-2\psi(1),
\tag{6}
\]

\[
\delta=\frac{\gamma_K(a)}4(A+B),\qquad
\omega_{ab}=\frac{\gamma_K(a)}4(B-A),\qquad
\gamma_K(a)=4a-4\zeta_2a^2+O(a^3).
\]

Equations (4)–(6), including the phase \(e^{-i\pi\omega}\), use [DDP equations (2.6)–(2.18), (4.1), and (4.4)](https://arxiv.org/html/1207.0186v2#S4). The real line does not allow deletion of the phase or the signature.

The zero-spin part of \(\mathcal I[1]\) is defined by the paper's half-residue prescription at \(\nu=0\), equivalently the corresponding finite-part Fourier transform. It is not an ordinary convergent integral of \(1/\nu^2\). For \(0<z<1\), the zero mode contributes \(2\log z\), and the nonzero modes give \(4\sum_{n\ge1}(-z)^n/n\). Thus

\[
\mathcal I_z[1]=2\log z-4\log(1+z)=2(A+B).
\tag{7}
\]

Inversion extends this result to all \(z>0\). For leading-logarithm terms at loop \(L\ge2\), the integrand at the zero mode is regular because

\[
E(\nu,0)=2\zeta_3\nu^2-2\zeta_5\nu^4+O(\nu^6).
\tag{8}
\]

## Finite-coupling convention bridge

The finite-coupling construction of [Basso–Caron-Huot–Sever, arXiv:1407.3766v2, footnote 7 and equations (27), (60), (73)](https://arxiv.org/html/1407.3766v2#A1.SS4) uses

\[
\nu_{\rm BCHS}=2\nu_{\rm DDP},\qquad
\gamma_K(a)=2\Gamma_{\rm cusp}(g),\qquad
\Phi_{\rm Reg}(\nu,n)=\Phi_{\rm BCHS}(2\nu,n).
\tag{9}
\]

Its rapidity measure satisfies

\[
\mu_n(q)=2g^2\frac{d\nu_{\rm BCHS}}{dq}
\frac{\Phi_{\rm BCHS}(\nu_{\rm BCHS},n)}{\nu_{\rm BCHS}^2+n^2}.
\]

The \(2\to4\) formula has positive \(2\pi i\) in front of that measure and the same \(e^{-i\pi\omega}\) phase. BCHS absorbs the explicit cosine in (4) into a displaced zero-spin contour, whose real poles occur at \(\nu_{\rm BCHS}=\pm\pi\Gamma_{\rm cusp}/2\). Its prescribed \(i0\) depends on the scattering region. Combining the missing-cosine version with the DDP half-residue contour would change the answer. Equation (9) and the Jacobian restore exactly the prefactor in (4).

## All-loop leading logarithm

Expand (4) in \(a\). The coefficient of \(a^L Y^{L-1}\) in \(R/(2\pi i)\) is

\[
g_{L-1}^{(L)}(z)=\frac{\mathcal I_z[E^{L-1}]}{4(L-1)!},\qquad L\ge2.
\tag{10}
\]

Only the leading eigenvalue and impact factor enter. Taking the logarithm of (4) does not modify this highest power: a product of two nontrivial lower-loop remainders has at most \(Y^{L-2}\). In the requested \(g^{2L}\) convention, the continued remainder is therefore

\[
\left.R^{(L)}_{\rm cont}\right|_{\rm LLA}
=2\pi i\,\frac{2^{L-2}Y^{L-1}}{(L-1)!}\,
\mathcal I_z[E^{L-1}].
\tag{11}
\]

If this clockwise discontinuity is identified with an ambient physical first-entry tail, its sign is reversed after division by \(2\pi i\): clockwise continuation produces \(-2\pi i D_{u_1}\). The interpretation of that ambient tail after restriction remains conditional; (11) itself is the Regge expansion.

## Complete two-loop coefficient

The DDP transforms and their weight-three SVHPL give

\[
\mathcal I_z[E]=4AB,
\qquad
R^{(2)}_{\rm cont}=8\pi i\,[YAB+g_0(u)],
\tag{12}
\]

\[
\boxed{
g_0(u)=2\left[\operatorname{Li}_3(u)+\operatorname{Li}_3(b)
-A\operatorname{Li}_2(u)-B\operatorname{Li}_2(b)-\zeta_3\right].
}
\tag{13}
\]

To obtain (13), use [DDP equations (4.17) and (A.4)](https://arxiv.org/html/1207.0186v2#A1.SS4), set \(z=b/u\), and reduce the resulting negative-ratio arguments with

\[
\operatorname{Li}_2(-b/u)=-\operatorname{Li}_2(b)-A^2/2,
\]

\[
\operatorname{Li}_3(-b/u)=\zeta_3+\zeta_2A-BA^2/2+A^3/6
-\operatorname{Li}_3(u)-\operatorname{Li}_3(b).
\]

Both identities follow by differentiation and their \(u\to1^-\) values, with no cut crossing on \(0<u<1\). Dilogarithm reflection then gives (13).

In particular,

\[
-\frac{R^{(2)}_{\rm cont}}{2\pi i}
=8[-\operatorname{Li}_3(u)-\operatorname{Li}_3(b)
+A\operatorname{Li}_2(u)+B\operatorname{Li}_2(b)]-4ABY+8\zeta_3.
\tag{14}
\]

The displayed representative matches the independently normalized boundary tail supplied by the root calculation, with difference exactly \(8\zeta_3\). Their length-three symbols therefore agree. This normalization check does not erase the analytic cut/restriction gap.

The same reduction of the three-loop LLA formula in DDP equation (4.18) gives an explicit next target,

\[
\mathcal I_z[E^2]=g_0(u)+2AB(A+B),
\qquad
\left.R^{(3)}_{\rm cont}\right|_{\rm LLA}
=2\pi iY^2\,[g_0(u)+2AB(A+B)].
\tag{15}
\]

No full three-loop amplitude symbol is imported to obtain (15). The result can be used to test the boundary source-to-cut mechanism; it does not identify the two observables at generic kinematics.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/bfkl-real-line-kernel.py
```

The script checks the exact coordinate map, energy-scale cancellation, polylogarithm reduction, zero-mode expansion, and normalization difference. [bfkl-real-line-kernel.json](bfkl-real-line-kernel.json) stores all formulas and source references. The two-loop comparison uses the supplied root representative without repeating its independent symbol calculation.

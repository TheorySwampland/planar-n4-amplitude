# Higher-log pinch cancellation

The NNLL pair continuation has zero maximal-length physical contact for every moment. The mechanism extends to **every positive relative coupling order** in the homogeneous period-free source: a formal Zhukowski coordinate change turns each correction into a regulator Euler derivative. Its Laurent finite part is zero.

This result supplies the physical contour step for the separately constructed NNLL sewing primitive. Its [NNLL endpoint](nnll-endpoint.md) also vanishes at every moment. The broader contact theorem does not establish a BFKL word primitive or endpoint identity at uncomputed logarithmic accuracy; those remain separate requirements.

The physical scope is the conditional three-pair terminal representation, its established pole-preserving continuation, and the period-free filtration of [period-free-bes.md](period-free-bes.md). The [integer fusion calculation](localized-free-fusion.md) identifies the continued scalar source with the physical fermion and gluon source at this filtration. No independent completeness theorem for the finite-coupling terminal is assumed.

## Local source

Use \(\eta=g^2\), with \(q\) the local rapidity and \(\epsilon\) the pinch regulator. At \(j=1-2\epsilon\), set

\[
a=q-i\epsilon,\qquad b=q+i\epsilon.
\]

The normalized leading density is \(4/(ab)\). For the two scalar legs, the homogeneous polygamma and thermal functions are

\[
h_-(a)=\frac{i}{2a},\qquad h_+(b)=-\frac{i}{2b},
\qquad d_-(a)=-\frac1{2a},\qquad d_+(b)=-\frac1{2b}.
\tag{1}
\]

Thus \(h_-=-id_-\) and \(h_+=id_+\). At either gluon pinch, the same homogeneous functions occur, while the leading density changes sign and the Fourier phase acquires an external factor \(e^{\pm\ell}\). Analytic remainders are controlled below.

Let

\[
x(z)=\frac{z+\sqrt{z^2-4\eta}}2,\qquad
x_\pm=x(a),x(b),\qquad w_\pm=\frac g{x_\pm},
\]

where \(x(z)\sim z\) is understood coefficientwise as a formal coupling series. The Bessel source operator satisfies the exact expansion identity

\[
M_n(\partial_z)\frac1z
=\frac{(-1)^{n-1}}n\left(\frac g{x(z)}\right)^n.
\tag{2}
\]

Indeed the coefficient of \(g^{n+2r}\) on either side is
\((-1)^{n-1}(n+2r-1)!/[r!(n+r)!z^{n+2r}]\). Consequently

\[
\mathcal B_g[d_i,d_j]=-\frac14\log(1-w_iw_j),\qquad
I_\mu^\circ(z)=\log(1+w(z)^2).
\]

The latter identity follows from
\(\sum_{r\ge1}\binom{2r}{r}t^r/(2r)=\log C(t)\) and
\(C(\eta/z^2)=z/x(z)=1+w(z)^2\).

The complete homogeneous log density therefore reduces to

\[
U_{\rm p}
=I_\mu^\circ(a)+I_\mu^\circ(b)
+4\mathcal B_g[d_-,d_-]+4\mathcal B_g[d_+,d_+]
-4\mathcal B_g[d_-,d_+].
\]

It includes the CDD contribution and every source correction at the chosen filtration. Exponentiation gives

\[
\boxed{
e^{U_{\rm p}}=
\frac{(1+w_-^2)(1+w_+^2)(1-w_-w_+)}
{(1-w_-^2)(1-w_+^2)}.
}
\tag{3}
\]

After multiplying the Born density,

\[
\boxed{
\frac{\rho_{\rm p}}4
=\frac{x_-x_+-\eta}{(x_-^2-\eta)(x_+^2-\eta)}.
}
\tag{4}
\]

The [reduced dispersion](period-free-dispersion.md) supplies the equally simple pair energy and momentum:

\[
H_{\rm p}=\frac i2\left(\frac1{x_-}-\frac1{x_+}\right),
\qquad P_{\rm p}=2(x_-+x_+).
\tag{5}
\]

The phase is \(e^{i\sigma P_{\rm p}}=e^{i\ell(x_-+x_+)}\), with \(\ell=2\sigma\). Equations (3)–(5) retain density exponentiation, momentum exponentiation, all higher energies, and their cross terms before any coupling coefficient is extracted.

## Coordinate change

Introduce \(Q,E\) by

\[
x_-=Q-iE,\qquad x_+=Q+iE,\qquad D=Q^2+E^2.
\]

Since \(z=x+\eta/x\),

\[
q=Q\left(1+\frac{\eta}{D}\right),\qquad
\epsilon=E\left(1-\frac{\eta}{D}\right).
\tag{6}
\]

The phase becomes exactly \(e^{2i\ell Q}\), and \(H_{\rm p}=-E/D\). The Jacobian of \((Q,E)\mapsto(q,\epsilon)\) is

\[
J=\left(1-\frac{\eta}{x_-^2}\right)
\left(1-\frac{\eta}{x_+^2}\right).
\]

Equation (4) gives \((\rho_{\rm p}/4)J=(1-\eta/D)/D\). On the fixed-\(\epsilon\) curve,
\(dq/dQ=J/(\partial\epsilon/\partial E)_Q\), so

\[
\boxed{
\frac{\rho_{\rm p}}4H_{\rm p}^k\,dq
=\epsilon\,\frac{\partial E}{\partial\epsilon}
\frac{(-1)^kE^{k-1}}{(Q^2+E^2)^{k+1}}\,dQ.
}
\tag{7}
\]

The formula holds also at \(k=0\), since \(E\) is close to nonzero \(\epsilon\) before the regulator limit.

Choose a local primitive \(F_k(E,Q)\) with

\[
\partial_EF_k(E,Q)
=\frac{(-1)^kE^{k-1}}{(Q^2+E^2)^{k+1}}.
\tag{8}
\]

Equation (7) is \(\epsilon\partial_\epsilon F_k(E,Q)\,dQ\). At zero coupling it is the ordinary Born factor
\((-\epsilon)^k/(Q^2+\epsilon^2)^{k+1}\,dQ\).
Thus every positive coupling correction is

\[
\epsilon\partial_\epsilon
\bigl[F_k(E(Q,\epsilon,\eta),Q)-F_k(\epsilon,Q)\bigr]dQ.
\tag{9}
\]

No choice of integration constant in \(F_k\) affects (9).

## All-order coefficient

Equation (6) is the implicit relation

\[
E=\epsilon+\eta\frac{E}{Q^2+E^2}.
\]

Lagrange inversion applied to (8) gives, for every \(m\ge1\),

\[
[\eta^m]\,[F_k(E,Q)-F_k(\epsilon,Q)]
=\frac1{m!}\partial_\epsilon^{m-1}
\frac{(-1)^k\epsilon^{k+m-1}}
{(Q^2+\epsilon^2)^{k+m+1}}.
\]

Therefore the complete pushed-forward local coefficient has the closed form

\[
\boxed{
[\eta^m]\left(\frac{\rho_{\rm p}}4H_{\rm p}^k\,dq\right)
=\frac{\epsilon}{m!}\partial_\epsilon^m
\left[
\frac{(-1)^k\epsilon^{k+m-1}}
{(Q^2+\epsilon^2)^{k+m+1}}
\right]dQ,\qquad m\ge1.
}
\tag{10}
\]

Each coefficient is \(\epsilon\partial_\epsilon\) of a rational function. A primitive \(F_k\) itself can contain logarithms, but its positive-order difference in (9) does not: Lagrange inversion gives the rational expression explicitly.

After multiplication by \(e^{2i\ell Q}\), either a Fourier integral or an individual transported-pole residue of that rational function has a Laurent expansion in \(\epsilon\), with no regulator logarithm. This follows directly from the elementary Fourier transform of \((Q^2+\epsilon^2)^{-n}\), or from finite-order residues at \(Q=\pm i\epsilon\). Its Euler derivative has zero constant coefficient. Hence

\[
\boxed{
\operatorname{FP}_{\epsilon=0}
[\eta^m]\left(\text{continued pair}-\text{physical pair}\right)_
{\text{length }k+2m+1}=0,
\qquad k\ge0,\ m\ge1.
}
\tag{11}
\]

The leading-log order \(m=0\) is excluded. Its known nonzero contact is consistent with (9), which applies to the coupling-dependent difference of primitives.

## NNLL specialization

For NNLL, \(m=2\), (10) becomes

\[
\boxed{
[\eta^2]\left(\frac{\rho_{\rm p}}4H_{\rm p}^k\,dq\right)
=\frac{\epsilon}{2}\partial_\epsilon^2
\left[
\frac{(-1)^k\epsilon^{k+1}}
{(Q^2+\epsilon^2)^{k+3}}
\right]dQ.
}
\tag{12}
\]

Its maximal Fourier-log degree is \(k+5\). Dividing the right side by the Born factor gives the simple rational ratio

\[
\frac{k(k+1)}{2d^2}
-\frac{(k+3)(2k+3)\epsilon^2}{d^3}
+\frac{2(k+3)(k+4)\epsilon^4}{d^4},
\qquad d=Q^2+\epsilon^2.
\tag{13}
\]

For a direct check before the coordinate change, the relative density coefficients are

\[
d_1=\frac{3q^2-5\epsilon^2}{(q^2+\epsilon^2)^2},\qquad
d_2=\frac{10q^4-64q^2\epsilon^2+22\epsilon^4}
{(q^2+\epsilon^2)^4}.
\]

The energy is \(e_0+\eta e_0''/2+\eta^2e_0^{(4)}/12+\cdots\), with \(e_0=-\epsilon/(q^2+\epsilon^2)\). Expanding its \(k\)-th power includes both the three-loop energy and the square of the two-loop energy. The phase in (5) includes the two-loop momentum and the square of its first correction. Expanding (6) at fixed regulator,

\[
q=Q+\eta\frac Qd-2\eta^2\frac{Q\epsilon^2}{d^3}+O(\eta^3),
\]

reproduces (13) from these raw terms for symbolic \(k\). Thus (12) contains every NNLL cross term, not only the highest-energy insertion.

## Contour and remainder

For fixed nonzero \(\epsilon\) and sufficiently small coupling, the \(j=1\) Fourier coordinate change is an ordinary analytic change of variable, asymptotic to the identity at infinity. Coupling coefficients can be extracted there first. The subsequent regulator finite part is coefficientwise; no uniform finite-coupling limit near the shrinking cut is asserted.

For the gluon detours, the same change is used as a formal meromorphic coordinate substitution at each transported pole. Residues are invariant under such a substitution coefficientwise. One proof differentiates the substitution with respect to the formal deformation parameter: the variation of a pulled-back one-form is a total derivative, whose residue is zero. This remains valid when higher coupling coefficients have poles at the zeroth-order pole location. The residue of (10) is therefore an Euler derivative, and its finite part vanishes separately at each gluon cluster. The known orientation signs and the rational prefactors \(e^{\pm\ell}\) do not change zero.

There is also no new maximal-length contact from the fixed-integer fermion prescription. At \(j=1\) the homogeneous variables coincide, \(x_-=x_+=x(q)\), and the period-free local energy is zero. For \(k\ge1\) the leading local moment therefore vanishes; analytic energy terms contain positive-weight periods or have smaller pole degree. At \(k=0\), the complete local density and momentum obey

\[
\frac{\rho_{\rm p}}4=\frac1{x(q)^2-\eta},\qquad
e^{i\sigma P_{\rm p}}=e^{2i\ell x(q)},\qquad
\frac{dq}{x(q)^2-\eta}=\frac{dx}{x^2}.
\]

The residue is consequently independent of \(\eta\). Its positive-order coefficients vanish. This recovers the NLL cancellation and extends it to the NNLL and higher positive orders at maximal length; shorter period-weighted physical contacts are outside this statement.

The remaining terms in the actual local source cannot restore that length. Assign joint degree one to the rapidity displacement and \(\epsilon\). At relative order \(m\), the homogeneous density, energy, and momentum insertions give maximum Fourier-log degree \(k+2m+1\). Replacing any leading simple polygamma pole by its analytic remainder raises joint degree by at least one; derivatives preserve this improvement relative to the corresponding singular derivative. The same applies to nonconstant corrections to the Born thermal density. Explicit positive-weight source periods consume degree without adding variable logarithms. Thus all omitted terms have iterated length at most \(k+2m\). In particular, the nonzero regular energy constant at the gluon clusters lowers the bound by one when used.

The continuation crosses the same finite set of pole locations as the Born construction. Higher corrections raise pole orders but do not introduce an extra pole location at fixed perturbative order. Away from the tracked clusters, the source has the ordinary physical integer limit. This establishes that (11) accounts for the entire maximal-length prescription difference within the stated representation.

## Endpoint and consequence

The independent [NNLL endpoint proof](nnll-endpoint.md) factors the two-block quotient of the word generator as

\[
W_{12}=\mathscr R F,\qquad
\mathscr R=z^2\partial_z+w^2\partial_w+z+w.
\]

Its endpoint map obeys
\(\mathfrak E_{\lambda,\ell}\mathscr R=2\lambda\mathfrak E_{\lambda,\ell}\).
The common finite part at \(\lambda=\log x=0\) is therefore zero at every moment. This is a statement about the combined NNLL primitive; individual source terms can have nonzero endpoint constants and pinch contacts.

Together with the separately proved equality between the full period-free scalar sewing primitive and the independent NNLL BFKL generator, (12) and the endpoint theorem remove the remaining NNLL boundary and contour terms. The result remains conditional on the terminal/fusion representation. The all-\(m\) local contact theorem above can be reused at further logarithmic orders, but it does not by itself establish their word-generator equality, the full two-variable duality, or a general cut/restriction interchange.

## Reproduction

Run from the repository root:

    uv run research/antipodal-amplitude-duality/work/nnll-pinch.py
    uv run research/antipodal-amplitude-duality/work/nnll-endpoint.py

[nnll-pinch.py](nnll-pinch.py) checks the closed density/Jacobian relation and the complete NNLL pushforward for an arbitrary nonnegative integer \(k\). The [JSON record](nnll-pinch.json) retains the exact formulas. The all-relative-order proof is the Bessel sum, coordinate identity, Lagrange inversion, and Laurent finite-part argument, rather than a fit to those checks.

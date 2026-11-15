# Localized polygamma closure

The localized Fourier map preserves rational-prefactor HPLs on \(\{A,1-A,1+A\}\) under any finite product of unit-slope polygammas with half-integer shifts, rational rapidity factors with poles on the imaginary half-integer lattice, and powers of \(\tanh\pi r\). Thus fixed-order corrections of this form do not obstruct first-power OPE MPL closure. This is an analytic lemma about a specified multiplier algebra; a physical all-loop claim still needs a proof that the complete measure, creation amplitude, terminal transition, and propagation corrections belong to that algebra at every fixed coupling order.

## Fourier map

Use the localized convention

\[
F(A)=\mathscr F[\rho](A)=\int_{\mathcal C}\frac{dr}{2\pi}\rho(r)A^{2ir},\qquad A=e^{2\sigma}>0.
\tag{1}
\]

The contour \(\mathcal C\) and any fermion finite part are held fixed. Assume \(\rho\) has the usual exponential decay in real rapidity, with at most a finite distributional singularity at zero, and that \(F\) belongs to the rational-prefactor HPL algebra

\[
\mathscr H=\mathbb C[A,A^{-1},(1-A)^{-1},(1+A)^{-1}]
\,[\operatorname{HPL}_{\{0,1,-1\}}(A)].
\tag{2}
\]

The restriction on rational poles is part of the hypothesis: allowing arbitrary extra rational poles would require carrying their locations as additional letters. Coefficient constants may contain zeta values, powers of \(\pi\), and \(\log 2\); their arithmetic does not affect the variable alphabet.

The relevant examples are the finite-part fermion and gluon seeds in [ope-leading-log-closure.md](ope-leading-log-closure.md). The bound-state seeds in [bound-pair-leading-log.md](bound-pair-leading-log.md) also lie in \(\mathscr H\).

## Polygamma multiplier

For \(s>0\) and integer \(m\ge1\), the elementary Laplace formula gives

\[
\psi^{(m)}(s\pm ir)=(-1)^{m+1}\int_0^\infty\frac{t^m e^{-st}e^{\mp irt}}{1-e^{-t}}\,dt.
\]

Setting \(z=e^{-t/2}\), multiplication by this factor becomes

\[
\boxed{\mathscr P_{m,s}^{\pm}F(A)
=-2^{m+1}\int_0^1\frac{z^{2s-1}(\log z)^m}{1-z^2}
F(Az^{\pm1})\,dz.}
\tag{3}
\]

The plus superscript corresponds to \(s+ir\) and \(F(Az)\). For the digamma, its convergent subtraction is

\[
\boxed{\mathscr P_{0,s}^{\pm}F(A)
=2\int_0^1\frac{zF(A)-z^{2s-1}F(Az^{\pm1})}{1-z^2}\,dz,}
\tag{4}
\]

with spectral multiplier \(\psi(s\pm ir)-\psi(1)\). The missing constant \(\psi(1)\) is harmless. The numerator in (4) vanishes at \(z=1\); in (3), \((\log z)^m\) removes that endpoint divergence. If intermediate HPL decompositions split cancellation terms, they must retain a common regulator before taking the combined limit.

For \(s\in\tfrac12\mathbb Z_{>0}\), the power \(z^{2s-1}\) is an integer power. The \(F(Az)\) integral has poles only at

\[
0,\quad1,\quad-1,\quad1/A,\quad-1/A,
\]

and the \(F(A/z)\) integral only at

\[
0,\quad1,\quad-1,\quad A,\quad-A.
\]

Their endpoint values and pairwise differences produce only \(A,1-A,1+A\). Powers of \(\log z\) are HPLs at the existing letter zero. Products can be shuffled before integration, and higher rational poles reduced by integration by parts. Thus each operator (3) or (4) maps \(\mathscr H\) to itself. The two shift directions remain separate integrals, so cross-resultants between \(A\) and \(1/A\) are unnecessary. A polygamma of order \(m\) increases the iterated-length upper bound by at most \(m+1\).

## Rational multiplier

For integer \(q\ge1\),

\[
\boxed{\mathscr R_{q,s}^{\pm}F(A)
=\frac{2^q}{(q-1)!}\int_0^1z^{2s-1}(-\log z)^{q-1}F(Az^{\pm1})\,dz,}
\tag{5}
\]

has spectral multiplier \((s\pm ir)^{-q}\). Again this is a rational hyperlogarithmic integration when \(s\) is a positive half-integer, and it adds at most \(q\) to the iterated-length upper bound. Polynomial factors in rapidity correspond to the derivative

\[
r\longleftrightarrow\frac{A\partial_A}{2i},
\tag{6}
\]

which preserves the algebra and does not increase iterated length. Partial fractions therefore handle every rational factor whose poles are at nonzero imaginary half-integers. A negative shift is rewritten as \((s\pm ir)^{-q}=(-1)^q(-s\mp ir)^{-q}\), so (5) applies with a positive shift and the opposite direction.

Nonpositive half-integer polygamma shifts reduce to positive ones plus rational factors through

\[
\psi^{(m)}(z+1)=\psi^{(m)}(z)+\frac{(-1)^m m!}{z^{m+1}}.
\tag{7}
\]

At \(s=0\), the original pole prescription is essential. One may analytically continue the regulated formulas to zero, carrying the same contour, or solve the corresponding Euler antiderivative equation with the prescribed boundary term. Changing a contour across a finite-order pole at \(r=in/2\) adds a residue of the form \(A^{-n}\) times a finite polynomial in \(\log A\), with constant coefficients. These terms remain in \(\mathscr H\). This statement does not authorize multiplying undefined distributions: the physical rapidity prescription must specify the product first.

## Hyperbolic multiplier

The digamma reflection and recurrence formulas imply the exact identities

\[
\boxed{\tanh\pi r=
\frac{\psi(1/2+ir)-\psi(1/2-ir)}{i\pi},}
\tag{8}
\]

\[
\boxed{\coth\pi r=
\frac{\psi(1+ir)-\psi(1-ir)-1/(ir)}{i\pi}.}
\tag{9}
\]

Thus every finite power of either hyperbolic function is already in the multiplier algebra, subject to the zero-pole prescription for \(\coth\). No separate convolution kernel or extra alphabet is introduced. As a useful alternative for a gluon seed, differentiation of \(\operatorname{sech}^2(\pi r)\tanh^n(\pi r)\) lowers arbitrary tanh powers recursively after integration by parts:

\[
\operatorname{sech}^2(\pi r)\tanh^{n+1}(\pi r)
=\frac{n}{n+2}\operatorname{sech}^2(\pi r)\tanh^{n-1}(\pi r)
-\frac{\partial_r[\operatorname{sech}^2(\pi r)\tanh^n(\pi r)]}{\pi(n+2)}.
\tag{10}
\]

This alternative also preserves rational/polygamma factors because differentiating them stays in the same multiplier algebra.

## Scope of induction

A finite product of allowed spectral multipliers is the composition of their coordinate operators. Each step preserves \(\mathscr H\), so arbitrary finite sums and products of those multipliers preserve it. This proves every fixed perturbative coefficient once its spectral expression has the stated form; it does not require convergence of the perturbative series.

The physical step not supplied by this lemma is an all-order characterization of the complete integrand. The existing first corrections in [arXiv:1407.1736v1, expansions.txt](source/arxiv-1407.1736v1/expansions.txt) display precisely half-integer shifted polygammas, products thereof, and rational poles at the corresponding Zhukovsky endpoints. The local [Papathanasiou algorithm](source/arxiv-1310.5735v2/algorithm.m), associated with [arXiv:1310.5735v2](https://arxiv.org/abs/1310.5735v2), independently implements the same multiplier structure for single-particle amplitude OPE data using residues. Neither finite examples nor that amplitude result by themselves establish the missing all-order form-factor terminal input.

## Obstruction boundary

The half-integer lattice and unit rapidity slope are substantive hypotheses.

* For a shift \(s\) outside the half-integer lattice, (3) and (5) have fractional or nonrational powers of \(z\). Rational shifts may be treated on an algebraic cover with a cyclotomic alphabet, but preservation of \(\{A,1-A,1+A\}\) in the original variable is no longer implied.
* A generic nonrational shift produces Euler integrals with noninteger local exponents and can leave rational-prefactor MPLs altogether.
* Real translations of rapidity poles introduce factors \(A^{2ic}\); these are not rational prefactors at generic \(c\).
* Multipliers such as \(\psi(s+icr)\) with a different slope require a separate reduction. The unit-slope proof must not be applied by silently replacing \(F(Az^c)\) with \(F(Az)\).
* New rational prefactor poles in the coordinate seed propagate as new letters. The lemma assumes the initial rational coefficient ring has only \(0,\pm1,\infty\).

These restrictions are explicit and testable in a proposed BES expansion. No obstruction arises merely from arbitrarily high polygamma order, repeated factors, or finite powers of \(\tanh\pi r\).

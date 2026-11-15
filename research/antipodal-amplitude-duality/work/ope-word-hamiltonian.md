# Scalar word Hamiltonian

The compact scalar Born-OPE Hamiltonian has an exact action on the highest-length symbols of pure one-variable HPLs. In the letters \(U=[u]\), \(B=[1-u]\), it is

\[
\boxed{\mathsf L=\mathsf D+\tfrac12\mathsf M_{U+B},
\qquad \mathsf D(U)=UB,\quad \mathsf D(B)=BU,}
\tag{1}
\]

where juxtaposition is **concatenation**, \(\mathsf D\) is its derivation, and \(\mathsf M\) denotes left concatenation. After a commutator change, this is exactly the noncommutative Riccati evolution of the holomorphic BFKL generator. The physical scalar evolution of the unit seed supplies its holomorphic propagator at every order.

This establishes the one-body operator correspondence. The actual Born form-factor source contains rational prefactors and a two-coordinate scalar seed, as well as localized fermion/gluon contributions. Their complete sewing into the real-line BFKL answer is a distinct step; (1) does not make it automatic.

## Physical kernel

The [Born OPE construction](ope-leading-log-closure.md), after dividing the scalar wavefunction by \(\operatorname{sech}\sigma\) and setting \(u=(1+e^{2\sigma})^{-1}\), gives

\[
\mathcal L h(u)=\frac12\log[u(1-u)]h(u)
+\frac12\int_0^u\frac{h(u)-h(x)}{u-x}\,dx
+\frac12\int_u^1\frac{h(u)-h(x)}{x-u}\,dx.
\tag{2}
\]

For a pure HPL of weight \(n\), let \(\mathsf L\) act on its length-\(n\) symbol and return the length-\(n+1\) symbol of (2). The source has no rational prefactor in this definition. Positive-weight periods in lower-length representatives cannot affect this action.

Denote by \(H_w\) an iterated integral whose symbol is the word \(w\), with the convention

\[
dH_{wa}=H_w\,d\log a,
\qquad a\in\{u,1-u\}.
\]

This fixes the symbol ordering; it need not be the index order of a particular HPL software package. Write \(\overline U=B\), \(\overline B=U\). The word form of (1) is

\[
\mathsf L(a_1\cdots a_n)
=\tfrac12(U+B)a_1\cdots a_n
+\sum_{j=1}^n a_1\cdots a_j\overline a_j a_{j+1}\cdots a_n.
\tag{3}
\]

Thus the derivation inserts the opposite letter immediately after each existing letter, while the boundary term prepends half the sum of the two letters.

## Endpoint proof

Introduce a cutoff \(\delta\) at the removable integration pole \(x=u\), and a separate endpoint cutoff \(\eta\). Put

\[
J_w=\frac12\left[
\int_\eta^{u-\delta}\frac{H_w(x)}{x-u}\,dx
-\int_{u+\delta}^{1-\eta}\frac{H_w(x)}{x-u}\,dx\right].
\]

At leading cutoff order, equation (2) becomes

\[
\mathcal L H_w=J_w+
\{\log[u(1-u)]-\log\delta\}H_w.
\tag{4}
\]

The endpoint integrals are convergent for HPL logarithmic asymptotics. The cutoffs only make the intermediate symbol manipulations explicit; they do not define separate finite parts for divergent pieces.

Let \(E=[\eta]\), \(D=[\delta]\), and let \(\Phi_0,\Phi_1\) be the leading symbol maps at \(x=0,1\). The exact linear-letter integration recursion, applied to \(w=pa\), gives

\[
\begin{aligned}
\mathcal S(J_{pa})={}&pa\,D
-\tfrac12\Phi_0(pa)U-\tfrac12\Phi_1(pa)B\\
&+\left[\mathcal S(J_p)-pa
+\tfrac12\Phi_0(pa)+\tfrac12\Phi_1(pa)\right]a.
\end{aligned}
\tag{5}
\]

Here the pole of the last input letter is zero or one. Its integral against the prefix is the corresponding boundary difference of \(H_{pa}\); there are no parameter-dependent root or leading-coefficient terms. This is why a pure one-variable input has the simple rule (5).

For nonempty words, \(\Phi_0(w)\) vanishes unless every letter is \(U\), and \(\Phi_1(w)\) vanishes unless every letter is \(B\). In those exceptional cases the final letter \(a\) is respectively \(U\) or \(B\). Hence all explicit \(\eta\)-endpoint terms in (5) cancel.

Use (4) in (5) and the elementary shuffle identity

\[
Z\shuffle(pa)=(Z\shuffle p)a+paZ
\]

for a single letter \(Z\). The \(D\) terms cancel, and the result is

\[
\mathsf L(pa)=(\mathsf Lp)a+pa(U+B-a).
\tag{6}
\]

The empty-word value is directly \(\mathsf L(1)=(U+B)/2\), since the finite-difference integrals in (2) vanish on a constant. Induction in word length now proves (3), hence (1), at every weight. No finite fit or extrapolation is used.

As a normalization check,

\[
\mathcal L\log u
=\frac14\log^2u+\frac12\log u\log(1-u)
-\frac12\operatorname{Li}_2(1-u)+\frac12\zeta_2.
\]

Its symbol is \(UU/2+UB+BU/2\), exactly (3). The reflected formula checks the other generator.

## Riccati correspondence

Set

\[
S=U+B,\qquad X=B-U,\qquad
\nabla=\mathsf D+\tfrac12\operatorname{ad}_S.
\]

Directly from (1),

\[
\mathsf D S=\tfrac12(S^2-X^2),\qquad
\mathsf D X=\tfrac12[X,S].
\]

Consequently

\[
\boxed{\nabla X=0,\qquad \nabla S=\tfrac12(S^2-X^2).}
\tag{7}
\]

Because \(\nabla\) is a derivation of concatenation, \(Q(t)=e^{t\nabla}S\) satisfies

\[
Q'=\tfrac12(Q^2-X^2),\qquad Q(0)=S.
\tag{8}
\]

This is precisely the [BFKL Riccati equation](bfkl-riccati-evolution.md), after identifying its second letter with \(U\), so \(X+2U=S\). The same note proves the stronger propagator identification: if \(A(t)=e^{t\mathsf L}1\), then

\[
A(t)=e^{tX/2}\left(1-U\frac{e^{tX}-1}{X}\right)^{-1},
\qquad Q(t)=2A'(t)A(t)^{-1}.
\tag{9}
\]

The apparent division by \(X\) in (9) is its regular formal power series. Every product and inverse in (7)–(9) is in the completed concatenation algebra, not ordinary multiplication or division of integrated functions. This distinction is essential when returning to physical observables.

The all-order holomorphic BFKL factor is therefore realized by physical compact scalar evolution of the unit seed at highest length. The [bilocal completion](bfkl-bilocal-completion.md) retains two copies before the final shuffle product. The separate [leading-log sewing theorem](leading-log-sewing.md) proves that the actual Born Green kernel and localized pair terms implement this completion, including the nonzero endpoint counterterm. The pure-word operator alone would not establish that final physical step.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/ope-word-hamiltonian.py
```

[ope-word-hamiltonian.json](ope-word-hamiltonian.json) records the operator, the analytic logarithm checks, and finite noncommutative checks of the normalization. The all-order proof is the endpoint recursion (4)–(6) and derivation argument (7)–(8); the bounded series checks only test the implementation. Rational-prefactor corrections and external-parameter letters require the separate physical channel analysis, not an unqualified application of (3).

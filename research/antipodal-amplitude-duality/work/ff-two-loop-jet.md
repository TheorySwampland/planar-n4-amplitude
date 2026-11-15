# Physical form-factor collinear jet

The independent two-loop three-point remainder has an explicit first power correction whose tangential dependence contains logarithms and trilogarithms. It is therefore not a polynomial in the OPE variable \(\sigma\). This gives a physical input to the investigation of why a scalar amplitude OPE truncation is insufficient for antipodal reconstruction; no antipodal equality is used in deriving this result.

## Result

Use the full function-level BTY remainder, including its constant term, from [arXiv:1201.4170v2, equations (4.32)–(4.33)](https://arxiv.org/html/1201.4170v2#S4.SS5). Set \(b=1-u\), hold \(0<u<1\) fixed, and take \(v\to0^+\), \(w=b-v\). Then

\[
R_3^{(2)}(u,v,b-v)
=v\,[C_1(u)\log v+C_0(u)]
+O\!\left(v^2|\log v|^3\right),
\tag{1}
\]

where

\[
\boxed{C_1(u)=
\frac{4[\log(1-u)+u][\log u+1-u]}{u(1-u)}}
\tag{2}
\]

and

\[
\boxed{C_0(u)=-C_1(u)-8+8\zeta_2
+\frac{8[\operatorname{Li}_3(u)+\operatorname{Li}_3(1-u)-\zeta_3]}{u(1-u)}.}
\tag{3}
\]

Both coefficients are symmetric under \(u\leftrightarrow1-u\). All coefficients of \(v\log^3v\) and \(v\log^2v\) cancel in the complete remainder. The error bound is a conservative power-log bound, uniform on compact subintervals of \(0<u<1\).

The OPE coordinates used throughout this unit satisfy

\[
v=\frac{T^2}{1+T^2},\qquad
u=\frac1{1+S^2+T^2},\qquad
T=e^{-\tau},\quad S=e^\sigma.
\]

Because the remainder vanishes identically on its collinear boundary, the order-\(T^2\) change in the tangential coordinate does not change the first power correction. With \(u_0=1/(1+S^2)\), equation (1) becomes

\[
R_3^{(2)}\big|_{T^2}=T^2[-2C_1(u_0)\tau+C_0(u_0)].
\tag{4}
\]

In particular, \(\log u_0=-\log(1+e^{2\sigma})\) and \(\log(1-u_0)=2\sigma-\log(1+e^{2\sigma})\). The tangential functions in (2)–(3) are nonpolynomial in \(\sigma\).

## Derivation

The BTY formula is a sum of three \(J_4\) functions, single-variable fourth-order polylogarithms, a dilogarithm square, and logarithm polynomials. For negative real arguments, inversion gives

\[
J_4(z)+J_4(1/z)=-\frac74\zeta_4.
\tag{5}
\]

This converts the large argument \(-uw/v\) into the small argument \(-v/(uw)\). All three \(J_4\) terms can then be expanded using \(\operatorname{Li}_n(z)=z+O(z^2)\), retaining every power of \(\log(-z)\).

For the remaining large arguments use the ordinary inversion identities for \(\operatorname{Li}_2\) and \(\operatorname{Li}_4\). Write \(A=\log u\), \(B=\log b\), and \(\ell=\log v\). The three small-argument logarithms at leading order are

\[
\ell+A-B,\qquad \ell+B-A,\qquad \ell-A-B.
\]

Combining their first power corrections with the dilogarithm square and logarithm terms gives precisely a polynomial of degree one in \(\ell\). The coefficient of \(\ell\) is (2). Before simplification, its constant coefficient is

\[
-C_1-8+8\zeta_2+
\frac{-8\operatorname{Li}_3(-u/b)-4AB^2+\frac43B^3+8\zeta_2B}{ub}.
\tag{6}
\]

The Landen identity

\[
\operatorname{Li}_3(-u/b)
=-\operatorname{Li}_3(u)-\operatorname{Li}_3(b)+\zeta_3
+\zeta_2 B-\frac12AB^2+\frac16B^3
\tag{7}
\]

reduces (6) to (3). To prove (7), differentiate both sides and use \(\operatorname{Li}_2(-u/b)=-\operatorname{Li}_2(u)-B^2/2\) and \(\operatorname{Li}_2(u)+\operatorname{Li}_2(b)=\zeta_2-AB\). Their derivatives agree, and both sides tend to zero at \(u=0\). Thus no undetermined boundary constant is introduced in (3).

## Symbol-level implication

The first power coefficient is not of one homogeneous iterated length. Its length-three part, modulo positive-weight constants and shorter functions, is

\[
\frac{8\operatorname{Li}_3(u)+8\operatorname{Li}_3(1-u)
+4\log u\log(1-u)\log v}{u(1-u)}.
\tag{8}
\]

This part already has a nonzero eight-word symbol in the boundary letters \(u,1-u,v\). It is useful to distinguish it from the complete coefficient (3), whose \(\zeta\)-valued terms require the full physical function normalization and cannot be recovered from maximal-symbol duality alone.

The [one-gluon amplitude-sector result](amplitude-soft-kernel.md) gives a polynomial in \(\tau,\sigma\) in the correlated limit. It cannot be identified directly with (4). This observation does not show that higher-twist amplitude sectors contribute before the antipode, nor does it contradict the duality: symbol reversal and taking a fixed power coefficient are distinct operations. The parent collinear-jet calculation supplies the precise algebraic reason.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/ff-two-loop-jet.py
```

The script derives (2)–(3) by exact polynomial algebra, checks the Landen derivative and reflection identities, and compares the resulting jet with the full primary formula at one generic external value and two small positive values of \(v\). This last check fixes the Euclidean branch used in the asymptotic manipulation; it is not a new integrated two-loop duality test. Exact formulas and the recorded comparisons are in [ff-two-loop-jet.json](ff-two-loop-jet.json).

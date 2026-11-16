# Bound-pair Born charge sum

The infinite Born gluon-bound-pair tower has the exact sum

\[
\boxed{\sum_{a=1}^{\infty}T^{2a}P_a(A)
=\log^2A-\operatorname{arcosh}^2\!\left(\frac{A+A^{-1}+T^2}{2}\right),}
\tag{1}
\]

where \(A=e^{2\sigma}>0\), and \(P_a\) is the Fourier transform of the independently normalized density

\[
\rho_a(r)=\frac{(-1)^a[\Gamma(a/2+ir)\Gamma(a/2-ir)]^2}{\Gamma(a)\Gamma(a+1)},
\qquad
P_a(A)=\int_{\mathbb R}\frac{dr}{2\pi}\rho_a(r)A^{2ir}.
\tag{2}
\]

Equation (1) uses no aggregate form-factor coefficient or finite-charge fit. Its physical interpretation remains conditional on the localized bound-pair terminal described in [bound-pair-leading-log.md](bound-pair-leading-log.md). It sums only this Born state family and contains no one-loop-energy moment insertion.

## Beta convolution

For positive integer \(a\), Euler's beta integral gives

\[
\frac{\Gamma(a/2+ir)\Gamma(a/2-ir)}{\Gamma(a)}
=\int_{\mathbb R}\frac{e^{irx}\,dx}{[2\cosh(x/2)]^a}.
\tag{3}
\]

Since \(\Gamma(a+1)=a\Gamma(a)\), the Fourier transform of its square is a convolution. Put \(\ell=\log A\) and \(C=\cosh\ell\). Shifting the convolution variable yields

\[
\boxed{P_a(A)=\frac{(-1)^a}{a}
\int_{\mathbb R}\frac{dz}{[2(\cosh z+C)]^a}.}
\tag{4}
\]

For example, the \(a=1\) integral gives \(-\ell/\sinh\ell=-2A\log A/(A^2-1)\), including the known normalization. Equation (4) also implies the exact seed recurrence

\[
\boxed{P_{a+1}(A)=\frac{1}{2(a+1)}\partial_C P_a(A)
=\frac{A^2}{(a+1)(A^2-1)}\partial_A P_a(A).}
\tag{5}
\]

The apparent singularity of (5) at \(A=1\) is removable on this symmetric physical seed family. This recurrence is a relation among zeroth moments; the charge-dependent one-loop energies prevent treating it as a relation among arbitrary energy moments.

## Rational logarithmic kernel

Let \(q=T^2\). Summing the elementary logarithmic series in (4) gives

\[
\boxed{S_0(q,A)=-\int_{\mathbb R}dz\,
\log\left[1+\frac{q}{2(\cosh z+C)}\right].}
\tag{6}
\]

The variable \(y=e^z\) turns this into the rational Euler integral

\[
\boxed{S_0(q,A)=-\int_0^\infty\frac{dy}{y}
\log\left[1+\frac{qy}{(y+A)(y+A^{-1})}\right].}
\tag{7}
\]

Both endpoints converge: the logarithm is \(O(y)\) at zero and \(O(1/y)\) at infinity. No endpoint finite part or contour contact is required for the Born sum.

Define \(\eta\ge0\) by \(\cosh\eta=C+q/2\), for physical \(q\ge0\). Differentiating (6) under the convergent integral gives

\[
\partial_qS_0=-\frac12\int_{\mathbb R}\frac{dz}{\cosh z+\cosh\eta}
=-\frac\eta{\sinh\eta}.
\]

Since \(dq=2\sinh\eta\,d\eta\), integration with \(S_0(0,A)=0\) yields \(S_0=\ell^2-\eta^2\), proving (1). The square removes the choice \(\eta(0,A)=|\ell|\) between \(A\) and \(A^{-1}\).

## Discriminant and rationalization

Introduce

\[
\Delta(A,q)=(A^2+qA+1)^2-4A^2
=[(A-1)^2+qA][(A+1)^2+qA],
\]

\[
B=\frac{A^2+qA+1+\sqrt\Delta}{2A}.
\tag{8}
\]

For positive \(A\) and \(q\), \(B=e^\eta\ge1\). The logarithmic kernel numerator factors exactly:

\[
(y+A)(y+A^{-1})+qy=(y+B)(y+B^{-1}),
\]

and the final answer is simply

\[
\boxed{S_0(q,A)=\log^2A-\log^2B.}
\tag{9}
\]

Thus this infinite charge sum introduces a quadratic algebraic dependence but no elliptic period. Its algebraic surface is rationalized by the variables \((A,B)\), because

\[
q=B+B^{-1}-A-A^{-1}.
\tag{10}
\]

In these variables (9) is a weight-two logarithmic MPL. The zero of \(\Delta\) at \(q=-A-A^{-1}+2\) is a removable branch of the squared-arcosh function: \(\operatorname{arcosh}^2(1+s)\) is analytic at \(s=0\). The first actual singularity of the Taylor series about \(q=0\) is \(q=-A-A^{-1}-2\), where the denominator inside (6) first vanishes at \(z=0\). Consequently the nontrivial discriminant alone must not be used as evidence of an elliptic obstruction, or even as the location of every genuine branch point.

At \(A=1\), the result takes the regular form

\[
S_0(T^2,1)=-4\operatorname{arsinh}^2(T/2).
\tag{11}
\]

## Uniform two-coordinate lift

For the joint charge/rapidity variables \(x=qA\), \(y=q/A\), define \(z=AB\), \(w=A/B\). The same algebraic cover then has the rational parametrization

\[
\boxed{x=-(1-z)(1-w),\qquad
y=-\frac{(1-z)(1-w)}{zw},\qquad S_0=\log z\log w.}
\tag{12}
\]

Indeed, \(\log A=(\log z+\log w)/2\) and \(\log B=(\log z-\log w)/2\). The square root in these variables is

\[
\Delta_{xy}=(x+y+xy)^2-4xy,
\quad z,w=\frac{x+y+xy\pm\sqrt{\Delta_{xy}}}{2y}.
\tag{13}
\]

The curves needed when integrating one variable while holding the other fixed are Möbius curves in the lifted coordinates:

\[
\left.y\ \text{fixed}:\quad w=\frac{z-1}{(1+y)z-1},\right.
\qquad
\left.x\ \text{fixed}:\quad w=1+\frac{x}{1-z}.\right.
\tag{14}
\]

Consequently a single integral in either \(x\) or \(y\), with the other held fixed, can be pulled back to a rational integration path on this cover. Equations (12)–(14) are useful for a uniform energy-moment Hamiltonian. They do not by themselves prove that the divisor arrangement closes under alternating integrations; that requires tracking the new parameter-dependent poles and their resultants.

## Convergence and exchange

For fixed positive \(A\), the logarithmic series in (6) converges uniformly on the integration variable after an integrable bound whenever

\[
|q|<2(1+\cosh\ell)=A+A^{-1}+2.
\tag{15}
\]

This proves the charge resummation directly in a nonzero convergence domain; the convergent logarithmic integral continues it along the entire positive \(q\) axis.

For exchanging the charge sum with the original real-rapidity Fourier integral, an especially simple uniform estimate is

\[
\int_{\mathbb R}\frac{dr}{2\pi}|\rho_a(r)|
=\frac{\Gamma(a)^2}{a\Gamma(2a)}.
\tag{16}
\]

Equation (16) follows either from Barnes' first lemma or by setting \(A=1\) in the positive integral (4). Its large-\(a\) behavior is proportional to \(4^{-a}a^{-3/2}\). Hence the charge/Fourier exchange is absolutely dominated for \(|q|<4\), independently of \(A>0\), because \(|A^{2ir}|=1\). The larger domain (15) belongs to the already Fourier-transformed seed series and need not hold for an arbitrary pointwise spectral sum.

This closes the infinite charge sum at zeroth energy moment. General moment insertions \([\gamma_{1+a/2}(r)/2]^k\) retain charge dependence and require additional lifted rapidity or convolution information. Neither (1) nor the seed recurrence (5) alone removes that dependence.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/all-twist-born-bound-seed.py
```

The certificate checks the quadratic factorization, the independent charge-one and charge-two normalizations, the general coefficient at \(A=1\), and agreement of the rational Euler integral with the closed expression at generic positive points. The infinite-series identity follows analytically from (3)–(7), not from the numerical samples.

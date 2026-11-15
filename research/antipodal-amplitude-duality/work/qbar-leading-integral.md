# Integral of the highest regulator logarithm

The highest regulator logarithm in the fixed-longitudinal source has an exact classical-polylogarithmic primitive. With one common pair of longitudinal cutoffs, its integrated maximal weight-three symbol tends to zero. The chosen function representatives retain only \(\zeta_2\log\) cutoff and kinematic terms. This establishes the first symbol-level integrated cancellation test for the assembled source; it does not establish function-level cancellation or justify exchanging the transverse residue with longitudinal integration.

## Source and convention

Use the coefficient functions and kernels from [qbar-leading-log.md](qbar-leading-log.md) and [qbar-source-assembly.md](qbar-source-assembly.md). The expansion is

\[
F(\epsilon)=\sum_k\frac{\log^k\epsilon}{k!}F_k,
\]

so the integral considered here multiplies \(\log^2\epsilon/2\), not \(\log^2\epsilon\). It includes the five assembled NMHV prefactors, of which the second triangle coefficient has zero weight-two symbol. The nonlinear BDS conversion and nonuniform endpoint regions of the exact regulated source remain outside this calculation.

Set

\[
s=v+w=1-u,\qquad A=\frac1{sv},\qquad B=\frac1{sw},
\qquad A+B=\frac1{vw},
\]

\[
t=\log\tau,\qquad U=\log u,
\qquad q(r)=\log(1+e^r),
\]

and define

\[
H(r)=r^2-8r q(r)+8q(r)^2,
\qquad J(r)=-r^2-4\operatorname{Li}_2(-e^r).
\]

These are exactly the representatives \(h(e^r)\) and \(j(e^r)\) already obtained from the source symbols. The first triangle representative simplifies to

\[
4[-U t+\operatorname{Li}_2(-e^{t-U})-
\operatorname{Li}_2(-e^{t+U})]
=J(t+U)-J(t-U).
\tag{1}
\]

The equality is exact for the displayed representatives: the difference of the two quadratic logarithms equals \(-4Ut\).

## Separation of the integrand

Multiplying each rational kernel by \(d\tau=\tau\,dt\) and using (1) gives

\[
\begin{aligned}
&\tau\bigl(K_1^+F_{2,+,1}+K_2^+F_{2,+,2}
+K_4^+F_{2,+,4}+K_{S_1}F_{2,s,1}\bigr)\\
&\hspace{12mm}=A\,G(t-U)+B\,G(t+U),
\end{aligned}
\tag{2}
\]

where the universal one-variable integrand is

\[
G(r)=\tanh(r/2)H(r)-J(r).
\]

In detail, the even kernels give \(A\tanh((t-U)/2)\), \(-(A+B)\), and \(B\tanh((t+U)/2)\); the first triangle kernel gives \(-B\). The \(J(t-U)\) and \(J(t+U)\) terms then separate into (2). No change of cutoff has been made in this step.

## Exact primitive

An antiderivative of \(G\) is

\[
\boxed{\displaystyle
P(r)=2r^2q(r)-8r q(r)^2+\frac{16}{3}q(r)^3
-4r\operatorname{Li}_2(-e^r)+8\operatorname{Li}_3(-e^r).
}
\tag{3}
\]

For a direct proof, let \(p=q'(r)=e^r/(1+e^r)\). Differentiating (3), using \(d\operatorname{Li}_2(-e^r)/dr=-q\) and \(d\operatorname{Li}_3(-e^r)/dr=\operatorname{Li}_2(-e^r)\), gives

\[
P'=2pH+8rq-8q^2+4\operatorname{Li}_2(-e^r)
=(2p-1)H-J=G.
\]

Therefore for common finite endpoints \(0<a<b<\infty\), the integrated coefficient is exactly

\[
\boxed{\displaystyle
I_2(a,b)=A\,[P(\log(b/u))-P(\log(a/u))]
+B\,[P(\log(ub))-P(\log(ua))].
}
\tag{4}
\]

Equation (4) is a statement about the explicitly selected symbol representatives. Unknown positive-weight constants in the physical coefficient functions are not fixed by it.

## Endpoint polynomial

The dilogarithm inversion relation follows by differentiation and evaluation at \(r=0\):

\[
\operatorname{Li}_2(-e^r)+\operatorname{Li}_2(-e^{-r})
=-\frac{r^2}{2}-\frac{\pi^2}{6}.
\]

Consequently \(J(-r)=-J(r)+2\pi^2/3\). Since \(H\) is even, \(G(-r)=-G(r)-2\pi^2/3\), and (3) satisfies the exact reflection relation

\[
P(-r)=P(r)+\frac{2\pi^2}{3}r.
\tag{5}
\]

For \(r\to-\infty\), each term in (3) is \(O((1+r^2)e^r)\). Equation (5) then determines both endpoint expansions:

\[
P(r)=
\begin{cases}
O((1+r^2)e^r),&r\to-\infty,\\
-\dfrac{2\pi^2}{3}r+O((1+r^2)e^{-r}),&r\to+\infty.
\end{cases}
\]

For fixed \(u,v,w\) in the open simplex, (4) becomes

\[
\boxed{\displaystyle
I_2(a,b)=
-\frac{2\pi^2}{3vw}\log b
+\frac{2\pi^2(w-v)}{3svw}\log u
+O\!\left(a(1+\log^2a)+\frac{1+\log^2b}{b}\right).
}
\tag{6}
\]

Thus there is no lower-end logarithmic divergence in these representatives. With \(a=\delta\), \(b=\delta^{-1}\), the divergent term is \(2\pi^2\log\delta/(3vw)\); the finite part after subtracting that term is \(2\pi^2(w-v)\log u/(3svw)\).

Every surviving endpoint term in (6) is a positive-weight constant times a logarithm. Its length-three maximal symbol vanishes. After multiplication by \(\log^2\epsilon/2\), the length-five symbol also vanishes. A kinematic rescaling of a common endpoint cutoff shifts only \(\pi^2\log\) terms and does not change this conclusion. The derivation does not assert that the uncompleted representatives have a convergent function-level integral.

## Physical interpretation

The 149 weight-two component words in the highest-regulator sector therefore pass a nontrivial integrated maximal-symbol test even though their assembled pointwise regulator coefficient was nonzero. The cancellation uses the relation between the triangle and even representatives and is obscured in the original four-point alphabet.

The chosen representatives leave \(\zeta_2\log b\) and \(\zeta_2\log u\) terms. These cannot be used to test a function-level cancellation condition without the missing constant completion. The exact transverse endpoint regions and nonlinear BDS term may also contribute when the original order of limits is respected. The present result establishes the fixed-longitudinal, maximal-symbol cancellation of this one logarithmic sector; it does not establish the full three-loop equation, much less the all-loop duality.

## Calculation record

[qbar-leading-integral.py](qbar-leading-integral.py) performs one bounded numerical comparison between the original four-kernel integral and the endpoint formula (4), using \(u=1/5\), \(v=1/3\), \(a=10^{-5}\), \(b=10^5\) at sixty-digit precision. It saves the result in [qbar-leading-integral.json](qbar-leading-integral.json). The analytic derivation above establishes the general endpoint limit; the quadrature is only a check on the signs and normalizations in the finite-cutoff formula.

```sh
uv run research/antipodal-amplitude-duality/work/qbar-leading-integral.py
```

The script pins `mpmath==1.3.0` through its inline dependency metadata. No previously checked source tensor is recomputed.

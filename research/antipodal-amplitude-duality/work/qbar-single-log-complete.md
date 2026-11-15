# Complete bulk single logarithm cancellation

The leading fixed-longitudinal source's entire single-transverse-logarithm coefficient integrates to zero at maximal-symbol level. This includes its longitudinal cutoff logarithms and its finite endpoint symbol, for generic positive \(u,v,w\) with \(u+v+w=1\). Together with the previous highest-logarithm result, both bulk regulator-logarithm sectors now cancel.

This is a finite-order source result. It does not evaluate the finite weight-five source, justify exchanging the transverse and longitudinal limits, include the nonlinear BDS correction, or establish the all-loop antipodal identity. All statements below concern maximal symbols; positive-weight constants remain invisible.

## Source reduction

Let \(E_i\) denote the weight-three coefficient of \(\log\epsilon\) in the \(i\)-th cyclic even function, and \(T_1,T_2\) the corresponding triangle coefficients. The [cyclic calculation](qbar-cyclic-relation.md) proves

\[
E_2+E_3+T_1=0
\]

as a tensor identity. In fact the same relation holds for the complete leading weight-four coefficient and separately at each regulator-logarithm power.

Put \(s=1-u=v+w\), \(A=1/(sv)\), and \(B=1/(sw)\), so \(1/(vw)=A+B\). Use the common finite interval

\[
x_0+\delta<x<x_1-\delta,\qquad x_0=uw/v,\quad x_1=w/v.
\]

Define pure integrals

\[
J_1=\int E_1[-d\log\tau+2d\log(\tau+u)],\qquad
J_4=\int E_4[-d\log\tau+2d\log(1+u\tau)],
\]

\[
I_2=\int E_2\,d\log\tau,\qquad I_3=\int E_3\,d\log\tau,
\qquad J_T=\int T_2\,d\log R,
\]

where \(R=(x+1)(x+u)/[(vx-uw)(vx-w)]\). The complete integrated source coefficient is

\[
A\,(J_1-I_2+J_T)+B\,(J_4+I_3+J_T).
\tag{1}
\]

All differentials in these integrals are longitudinal. Rational external prefactors are multiplied only after the pure integrations.

## Quadratic cover

The original linear-letter engine already supplied \(J_1,J_4\) and the integral of \(H\) in \(T_2=16\mathcal Q_3+H\). The remaining pure integrals can also be reduced to linear longitudinal letters by rationalizing their external pole discriminants separately.

For \(\mathcal Q_3\), introduce \(r^2=-uw/v\) and parametrize

\[
v=\frac{u(1-u)}{u-r^2},\qquad
w=-\frac{r^2(1-u)}{u-r^2}.
\]

Then \(vx^2+uw=v(x-r)(x+r)\), while \(x_0=-r^2\) and \(x_1=-r^2/u\). Every letter of the triangle symbol is a product of parameter-only factors and linear longitudinal factors. On the positive physical simplex, \(r\) is imaginary; a fixed local branch gives an algebraic cover of the physical germ.

For \(I_2\), the only additional quadratic is

\[
Q_1=v x^2+v(1+u)x-uw,
\qquad \operatorname{disc}_x Q_1=v(1-u)[v(1-u)+4u].
\]

Use a separate parameter, again denoted \(r\) only within this calculation,

\[
v=\frac{4ur^2}{(1-u)(1-r^2)},\quad w=1-u-v,
\quad x_\pm=-\frac{1+u}{2}\pm\frac{1-u}{2r}.
\]

Then \(Q_1=v(x-x_+)(x-x_-)\). For \(I_3\), interchange \(v,w\) in the external parametrization. Its quadratic

\[
Q_2=vx^2-(1+u)wx-uw
\]

has roots \(\frac{w}{2v}[(1+u)\pm(1-u)/r]\). These are separate computational covers; their \(r\) parameters are not identified with one another.

The recursions in [qbar_linear_integration.py](qbar_linear_integration.py) now involve only rational parameter functions and linear longitudinal letters in each cover. They preserve the same physical moving \(x\) cutoff throughout. No numerical reconstruction of coefficients is used.

## Exact descent

An invariant tensor on a quadratic cover need not be a tensor on the physical alphabet. Descent is therefore checked explicitly rather than inferred from conjugation symmetry.

[qbar-q3-descent.py](qbar-q3-descent.py) constructs the multiplicative-letter map from

\[
u,v,w,1-u,1-v,1-w,\delta
\]

to the irreducible rational factors in each cover. It finds an exact rational left inverse, reconstructs the complete cover tensor from the candidate physical tensor, and requires exact equality. All three endpoint symbols pass. No cover-dependent component is projected away.

| Integral | Cover endpoint words | Physical endpoint words | Physical finite-part words |
| --- | ---: | ---: | ---: |
| \(\int\mathcal Q_3d\log R\) | 2903 | 844 | 436 |
| \(I_2\) | 7734 | 1296 | 804 |
| \(I_3\) | 7425 | 1092 | 684 |

The triangle's full integral is reconstructed as \(J_T=16\int\mathcal Q_3d\log R+\int H\,d\log R\). It has 900 endpoint words, including 488 cutoff-free words. The factor sixteen is essential and is already fixed by the [triangle decomposition](qbar-triangle-q3.md).

There is also a compact structural explanation for handling \(\mathcal Q_3\): the [weight-four triangle identity](qbar-triangle-q4.md) expresses its integral as a known boundary function plus integrals with linear longitudinal letters. That identity was derived independently as a route toward a physical function basis; the present computation used the explicit covers and exact descent.

## Cancellation

[qbar-single-log-complete.py](qbar-single-log-complete.py) combines the physical endpoint tensors in (1). Its exact output is

\[
\boxed{
\operatorname{Asym}_{\delta\to0}\mathcal S_4(J_1-I_2+J_T)=0,
\qquad
\operatorname{Asym}_{\delta\to0}\mathcal S_4(J_4+I_3+J_T)=0.
}
\tag{2}
\]

Here \(\operatorname{Asym}\) retains every leading cutoff logarithm as well as the finite symbol. Both tensors contain zero words after exact rational combination. Thus (2) is stronger than cancellation at a symmetric kinematic point or cancellation only of the highest cutoff logarithm. It holds in the reduced multiplicative alphabet on the full simplex.

The individual input word counts are 1599 for \(J_1\), 1513 for \(J_4\), 1296 for \(I_2\), 1092 for \(I_3\), and 900 for \(J_T\). Every input's logarithmic decomposition reconstructs its full endpoint tensor by shuffle products. The combined result and inputs are identified in [qbar-single-log-complete.json](qbar-single-log-complete.json).

After multiplication by \(\log\epsilon\), (2) gives zero maximal length-five symbol for the bulk single-logarithm sector. The previously [integrated highest logarithm](qbar-leading-integral.md) similarly gives zero length-five symbol for the \(\log^2\epsilon\) sector.

## Physical limit still required

The computation first expands at fixed longitudinal parameter, then integrates with a common cutoff. The periodic equation instead requires the prescribed regulated integral and transverse residue. Boundary regions can distinguish these operations. The separate [global BDS argument](qbar-endpoint-global.md) now controls the displayed nonlinear remainder term under a common-cutoff realization. The NMHV endpoint contribution, finite Ward–kink matching, and finite weight-five source remain distinct tasks.

The result is a nontrivial consistency condition for the proposed physical source, not a proof of its all-loop Ward identity or the amplitude–form-factor duality. It supplies a complete finite-order regulator cancellation that the earlier alphabet and prefactor calculations could not establish on their own.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/qbar_linear_integration.py --triangle-q3
uv run research/antipodal-amplitude-duality/work/qbar_linear_integration.py --even2-cover
uv run research/antipodal-amplitude-duality/work/qbar_linear_integration.py --even3-cover
uv run research/antipodal-amplitude-duality/work/qbar-q3-descent.py
uv run research/antipodal-amplitude-duality/work/qbar-q3-descent.py --even2
uv run research/antipodal-amplitude-duality/work/qbar-q3-descent.py --even3
uv run research/antipodal-amplitude-duality/work/qbar-single-log-complete.py
```

The other integrated inputs are reproduced by the commands in [qbar-linear-integration.md](qbar-linear-integration.md). All commands above have been executed successfully.

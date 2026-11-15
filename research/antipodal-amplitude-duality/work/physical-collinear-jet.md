# Physical collinear jet and antipodal reconstruction

The independently defined two-loop remainders provide a physical example of the collinear-jet obstruction. The first power coefficient of the restricted amplitude has iterated length at most two. The first power coefficient of the form factor has a nonzero length-three symbol, including trilogarithmic tangential dependence. Therefore word reversal cannot be applied directly to the scalar first OPE coefficient to obtain the other observable. This conclusion is already visible in maximal-symbol data and cannot be repaired by the omitted positive-weight constants.

The full amplitude first power is derived here from the GSVV function, rather than assumed to equal a single OPE sector. At two loops it does equal the previously computed one-gluon contribution. Thus the mismatch of scalar jets does not require an unaccounted higher-twist amplitude contribution at that order. It requires treating the antipode before scalar power truncation, or retaining the appropriate matrix boundary data.

This is a mechanism diagnostic, not another proof of the two-loop duality and not an all-loop exclusion of higher-twist contributions.

## Full physical coefficient

Hold \(0<u<1\) fixed, put \(b=1-u\), and take \(v\to0^+\), \(w=b-v\). Write \(L=\log v\). The restricted six-point remainder in the coupling convention of the problem is

\[
\boxed{
R_6^{(2)}\circ\phi
=v\left[2L^2-8L+12
-2\log^2\frac{b}{u}-\frac{2\pi^2}{3}\right]
+O(v^2\operatorname{poly}(\log v)).}
\tag{1}
\]

The independent form-factor result is

\[
\boxed{
R_3^{(2)}
=v\left[C_1(u)(L-1)-8+8\zeta_2
+\frac{8[\operatorname{Li}_3(u)+\operatorname{Li}_3(b)-\zeta_3]}{ub}\right]
+O(v^2|\log v|^3),}
\tag{2}
\]

where

\[
C_1(u)=\frac{4[\log b+u][\log u+b]}{ub}.
\tag{3}
\]

The complete primary-formula derivations, branch convention, and executable expansions are in [amplitude-two-loop-jet.md](amplitude-two-loop-jet.md) and [ff-two-loop-jet.md](ff-two-loop-jet.md). The amplitude uses \(4R_{\rm GSVV}\), accounting for the historical coupling conversion. The form factor uses the complete BTY remainder, including its constant term. Neither derivation uses antipodal duality.

For (1), the discriminant restriction sets \(x_i^+=x_i^-=-d_i\) in the GSVV expression and permits ordinary real-negative polylogarithm inversion. The resulting first power is a polynomial in \(L\) and \(\log(b/u)\). For (2), inversion first converts the large \(J_4\) argument to a small one. All \(v\log^3v\) and \(v\log^2v\) terms cancel. The remaining trilogarithm is simplified with

\[
\operatorname{Li}_3(-u/b)
=-\operatorname{Li}_3(u)-\operatorname{Li}_3(b)+\zeta_3
+\zeta_2\log b-\frac12\log u\log^2b+\frac16\log^3b.
\]

Its derivative and the \(u\to0\) boundary fix the identity, including the constant. Thus the \(\zeta\)-valued terms in (1)–(2) are determined by the original physical functions, not inferred from their maximal symbols.

## OPE comparison

The coordinates in the original duality map are

\[
v=\frac{T^2}{1+T^2},\qquad
u=\frac1{1+S^2+T^2},\qquad T=e^{-\tau},\quad S=e^\sigma.
\]

Both remainders vanish on their corresponding collinear/soft boundary. Therefore the order-\(T^2\) change in \(u\) does not add a boundary derivative term. Set \(u_0=1/(1+S^2)\). Equation (1) gives

\[
R_6^{(2)}\circ\phi\big|_{T^2}
=T^2\left[8(\tau^2-\sigma^2)+16\tau+12-\frac{2\pi^2}{3}\right].
\tag{4}
\]

This is exactly the [one-gluon sector result](amplitude-soft-kernel.md), now obtained independently from the full two-loop amplitude. The total of any additional sectors therefore contributes no extra first power at this order. The computation does not exclude their presence at higher powers or higher loop order, nor prove termwise vanishing of each omitted sector.

The form factor instead gives

\[
R_3^{(2)}\big|_{T^2}=T^2[-2C_1(u_0)\tau+C_0(u_0)],
\]

with \(C_0\) the constant coefficient in (2). It contains \(\log(1+e^{2\sigma})\) and trilogarithms of \(u_0\) and \(1-u_0\). This is a nonpolynomial dependence on the tangential variable \(\sigma\). The antipodal statement is about the complete weight-four symbols before this power expansion; it does not equate (4) with a reversal of a truncated scalar coefficient.

## Highest-length jet formula

There is a reusable way to detect the issue without expanding a complete integrated function. Let \(F\) be a pure weight-\(n\) MPL with the physical six-letter alphabet and a regular-singular collinear expansion

\[
F(u,v)=F_0(u,L)+vF_1(u,L)+O(v^2\operatorname{poly}(L)),
\qquad
dF=\sum_\ell F^\ell\,d\log\ell.
\]

Keep all powers of \(L=\log v\) in the leading endpoint map \(\Phi\). In logarithmic letters it is

\[
\begin{array}{c|cccccc}
\ell&u&v&w&1-u&1-v&1-w\\\hline
\Phi[\ell]&[u]&[v]&[1-u]&[1-u]&0&[u].
\end{array}
\]

Then the maximal length-\(n-1\) tensor of the first power coefficient is

\[
\boxed{
\mathcal S_{n-1}(F_1)
=-\frac{\Phi\mathcal S_{n-1}(F^w)}{1-u}
-\Phi\mathcal S_{n-1}(F^{1-v})
+\frac{\Phi\mathcal S_{n-1}(F^{1-w})}{u}.}
\tag{5}
\]

Rational functions of \(u\) are held outside the pure tensors in (5). To derive it, expand the transverse differential:

\[
\partial_vF=
\frac{F^v}{v}-\frac{F^w}{1-u-v}
-\frac{F^{1-v}}{1-v}+\frac{F^{1-w}}{u+v}.
\]

The constant part of the three regular kernels produces the right side of (5). A first positive power of a pure weight-\(n-1\) tail has maximal iterated length at most \(n-2\); the singular term \(F^v/v\) therefore cannot modify the length-\(n-1\) first-jet tensor. Integrating a polynomial in \(\log v\) against \(dv\) preserves its top-length term, while derivatives with respect to \(L\) give only shorter terms. Equivalently, the weight-graded Frobenius recursion in [antipode-collinear-jet.md](antipode-collinear-jet.md) gives this statement from the degree-one part of its first analytic matrix correction.

Positive-weight constants multiplying shorter MPLs in the original function also cannot alter (5). Their first power coefficient has correspondingly shorter iterated length. The formula deliberately does not determine those constants or the complete lower-length part of \(F_1\).

## Physical symbol diagnostic

[physical-collinear-symbol-jet.py](physical-collinear-symbol-jet.py) reconstructs the two scalar symbols from the stored residue matrices in [physical-connection.json](physical-connection.json), subtracts the independently specified one-loop squares to form the logarithmic remainders, and applies (5). It does not recompute the dual pairing or use reversal to construct either side.

For the amplitude, the result is zero. For the form factor, it is the eight-word tensor represented by

\[
\boxed{
\frac{8\operatorname{Li}_3(u)+8\operatorname{Li}_3(1-u)
+4\log u\log(1-u)\log v}{u(1-u)}.}
\tag{6}
\]

In the ordered boundary alphabet \((U,V,L)=([u],[1-u],[v])\), the two words \(U\otimes V\otimes V\) and \(V\otimes U\otimes U\) have coefficient \(-8/[u(1-u)]\). The six permutations of \(U\otimes V\otimes L\) have coefficient \(4/[u(1-u)]\). The unmatched permutations of the repeated-letter words also show that this is not merely a polynomial in logarithms.

The full formulas (1)–(3) and the symbol-only operation (5) agree on this highest-length content. The contrast is therefore a property of the independently normalized physical observables, rather than a choice of beyond-symbol constants. It demonstrates why the scalar first OPE jet is not the data on which to apply the antipode. A proof must retain enough connection/boundary information to reverse transport before taking the scalar power coefficient, or supply a physical operation with the same effect.

```sh
uv run research/antipodal-amplitude-duality/work/physical-collinear-symbol-jet.py
```

The exact output is [physical-collinear-symbol-jet.json](physical-collinear-symbol-jet.json), including the hash of the stored input module. This calculation adds a collinear mechanism test; it does not rerun the completed two-loop scalar pairing or prove the all-loop duality.

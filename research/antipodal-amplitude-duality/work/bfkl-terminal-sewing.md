# BFKL source and terminal sewing

There is an exact linear-source transformation from the adjoint BFKL data to the scalar terminal sources: take the even component of \(\kappa\), the odd component of \(\widetilde\kappa\), and sum **all positive odd conformal spins coherently**. This produces the terminal scalar source differences at every coupling in their integral representation. Combining this identity with the [octagon precision sewing](ope-parity-sewing.md) gives a concrete operator target for a discontinuity-based OPE mechanism.

The result concerns source vectors, not the full BFKL spectral integral. Its quadratic form contains cross terms between different spins, whereas the ordinary Fourier–Mellin formula sums individual impact factors. Deriving those cross terms, the change of precision operator, and the symbol antipode from the physical cut remains the essential task.

## Physical cut to compare

On the form-factor edge, set \(b=1-u\) and send \(v\to0\). The amplitude image has

\[
\hat u\sim\frac{b}{u}v,\qquad
\hat w\sim\frac{u}{b}v,\qquad
1-\hat v\sim\frac{v}{ub}.
\]

Thus its reduced multi-Regge ratios are \(\hat u/(1-\hat v)\to b^2\) and \(\hat w/(1-\hat v)\to u^2\). With the standard order \((u_1,u_2,u_3)=(\hat v,\hat w,\hat u)\), the transverse coordinate is

\[
z=\frac bu>0,\qquad
\frac{u_2}{1-u_1}=\frac1{|1+z|^2},\qquad
\frac{u_3}{1-u_1}=\frac{|z|^2}{|1+z|^2}.
\tag{1}
\]

The large-channel first-entry tail is the appropriate candidate to compare with the terminal sector. If restriction, the edge limit, and the specified clockwise Mandelstam continuation can be interchanged, the leading iterated-length discontinuity is \(-2\pi i\) times that tail. This physical interchange is an additional assumption: the algebraic first-entry coefficient after regular Euclidean restriction is not defined here by the ambient cut formula.

The [real-line BFKL calculation](bfkl-real-line-kernel.md) fixes the convention \(a=2g^2\) and the Fourier signature \((-1)^m\), and matches the independently extracted two-loop boundary tail modulo its constant period. It provides the spectral side of the comparison. An ordinary Euclidean one-gluon limit does not supply this Mandelstam discontinuity.

The energy scale simplifies on this edge as well. Write \(Y=\log(1-\hat v)\), \(A=\log u\), and \(B=\log b\). The standard transverse energy-scale shift is

\[
\log\frac{|z|}{|1+z|^2}=A+B,
\qquad Y+A+B=\log v+o(1).
\]

Equivalently, \(\sqrt{\hat u\hat w}\sim v\). The \(2\to4\) BFKL propagation factor therefore becomes

\[
e^{-\omega_m(r)(\log v+i\pi)}
\]

at leading power, with no remaining \(u\)-dependent energy-scale shift. This is a useful normalization fact for comparison with form-factor propagation, since \(v\sim e^{-2\tau}\). It does not itself identify the BFKL and form-factor energies.

## Finite-coupling input

Use the BFKL source vectors of [Basso–Caron-Huot–Sever, arXiv:1407.3766v2, equations (50), (61), and (62)](https://arxiv.org/html/1407.3766v2#A1.SS4). Denote their spectral rapidity by \(r\) and positive conformal spin by \(m\). They use the ordinary BES resolvent \(R=(1+K)^{-1}\). The scalar terminal sources and octagon resolvent are those defined in [arXiv:2112.10569v2, equations (28)–(33)](https://arxiv.org/html/2112.10569v2#S3.SS3).

In the BFKL expressions, the selected parity factors simplify drastically. For even Bessel index \(n\),

\[
\kappa^B_{m,n}(r)
=c_n(g)-\frac12\int_0^\infty\frac{dt}{t}J_n(2gt)
\cos(rt)e^{-mt/2},
\qquad
c_n(g)=\int_0^\infty\frac{dt}{t}\frac{J_n(2gt)J_0(2gt)}{e^t-1}.
\tag{2}
\]

For odd \(n\),

\[
\widetilde\kappa^B_{m,n}(r)
=\frac12\int_0^\infty\frac{dt}{t}J_n(2gt)
\sin(rt)e^{-mt/2}.
\tag{3}
\]

These follow by cancelling \((e^t-1)/2\) or its negative against the thermal denominator in the original source. In particular, the selected BFKL sources are algebraic functions of rapidity at each fixed integer spin. For \(\Re p>0\),

\[
L_n(p):=\int_0^\infty\frac{dt}{t}e^{-pt}J_n(2gt)
=\frac1n\left(\frac{\sqrt{p^2+4g^2}-p}{2g}\right)^n.
\tag{4}
\]

Their cosine and sine transforms are the half-sum and \(1/(2i)\) difference of \(L_n(m/2-ir)\) and \(L_n(m/2+ir)\). The derivative of (4) is minus the standard Laplace transform of \(J_n\), and both sides vanish at \(p\to+\infty\), which fixes the integration constant.

## Coherent odd-spin identity

Let \(\Delta f=f(r)-f(s)\). The terminal scalar sources have

\[
\Delta\kappa^F_n
=-\int_0^\infty\frac{dt}{t}J_n(2gt)
\frac{\cos(rt)-\cos(st)}{2\sinh(t/2)}
\quad(n\text{ even}),
\]

\[
\Delta\widetilde\kappa^F_n
=-\int_0^\infty\frac{dt}{t}J_n(2gt)
\frac{\sin(rt)-\sin(st)}{2\sinh(t/2)}
\quad(n\text{ odd}).
\]

The common rapidity-independent term in (2) must be removed **before** summing spins. Then the convergent geometric identity

\[
\sum_{m=1,3,5,\ldots}e^{-mt/2}
=\frac1{2\sinh(t/2)}
\]

proves

\[
\boxed{
\Delta\kappa^F_+=2\sum_{m\text{ odd}>0}\Delta\kappa^B_{m,+},
\qquad
\Delta\widetilde\kappa^F_-=-2\sum_{m\text{ odd}>0}\Delta\widetilde\kappa^B_{m,-}.
}
\tag{5}
\]

For real rapidities on compact sets, the summed integrands are absolutely integrable. Near zero, the cosine difference supplies \(t^2\), the sine difference supplies \(t\), and \(J_n(2gt)=O(t^n)\); the geometric sum supplies only \(t^{-1}\). At infinity it supplies exponential decay. This justifies the sum–integral exchange for each source component without an asymptotic or weak-coupling approximation.

At the first weak-coupling order, (3) reads

\[
\widetilde\kappa^B_{m,1}(r)
=\frac{gr}{2(r^2+m^2/4)}+O(g^3).
\]

The odd-spin sum therefore gives

\[
-2\sum_{m\text{ odd}>0}\widetilde\kappa^B_{m,1}(r)
=-g\sum_{k\ge0}\frac{r}{(k+1/2)^2+r^2}
=-\frac{\pi g}{2}\tanh(\pi r),
\]

which is the terminal source entering the leading CDD term. The last equality follows from the digamma reflection identity. This explicitly shows how a hyperbolic terminal function is generated by an infinite tower of algebraic BFKL source components.

## Required quadratic transform

Set \(\eta^B_m=P_e\kappa^B_m-P_o\widetilde\kappa^B_m\), where \(P_e,P_o\) project onto even and odd Bessel modes. Equations (3) and (5) of [the sewing note](ope-parity-sewing.md) give

\[
\Delta\eta^F=2\sum_{m\text{ odd}>0}\Delta\eta^B_m,
\]

\[
\boxed{
\log G(r,s)=8\sum_{m,n\text{ odd}>0}
(\Delta\eta^B_m)^T
D\left(R^{-1}+\Pi R^{-1}\Pi-1\right)^{-1}
\Delta\eta^B_n.
}
\tag{6}
\]

Equation (6) is exact within the scalar terminal ansatz. It specifies two operations absent from a naive single-mode comparison:

* The odd-spin sources are summed before forming the quadratic expression. Terms with \(m\ne n\) are essential. Summing the separate quadratic expressions loses those terms.
* The inverse kernel is replaced by the parity-sewn precision inverse. Simply projecting the BES resolvent misses the explicit rapidity-dependent term calculated in the sewing note.

The physical BFKL impact factor involves a same-mode quadratic form with the full sources and the ordinary BES resolvent. Its Fourier–Mellin expansion sums exponentials of those quadratic forms, multiplied by the measure and propagation. Equation (6) is not an identity equating that spectral sum with the terminal factor. It tells a proposed physical derivation precisely which coherent resummation and operator transform it would have to generate.

On the positive real Regge line the signature is \((-1)^m\), so all positive odd spins have the same negative signature. An odd-spin projection can be formed from the difference of angular Fourier values separated by \(\pi\). The actual physical cut includes even spins and the subtle zero-spin contour as well. Neither is eliminated by (5). In particular, although the zero-spin BFKL mode has a scalar-pair interpretation, the source identity here is not a statewise identification of that mode with the scalar terminal transition.

## Proof target

At leading form-factor power, a concrete target is now to derive the spectral transform (6) from the real-line Mandelstam cut, retaining its spin signature, zero-mode prescription, phase, and fixed BDS normalization, and then show that its iterated-integral coefficients realize the required word reversal. The independent two-loop boundary match fixes the normalization of that target. The source identities prove part of its kernel algebra, while the physical resummation, cut/restriction interchange, and antipodal action remain unproved.

```sh
uv run research/antipodal-amplitude-duality/work/bfkl-terminal-sewing.py
```

The script checks the parity cancellation, geometric source weight, Laplace-Bessel differential identity, and the cross-spin term lost by an incoherent quadratic sum. [bfkl-terminal-sewing.json](bfkl-terminal-sewing.json) records the precise transformation and scope. No complete amplitude or form-factor symbol is defined through this transformation.

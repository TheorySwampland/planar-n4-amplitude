# Leading-log OPE closure

The complete leading-twist, highest-collinear-logarithm form-factor sector admits an all-order MPL closure argument. It uses only the Born two-particle densities and one-loop flux-tube energies. It does not need the finite-coupling scalar CDD ansatz, and it includes the scalar, fermion, and gluon pairs. This is a sector theorem conditional on the physical Born FFOPE representation; it does not establish the full two-variable MPL proposition or the antipodal identity.

At loop \(L=k+1\), the coefficient of the first collinear power times \((\log v)^k\) has iterated length at most \(k+1\). The proof constructs the corresponding moment by a finite sequence of rational hyperlogarithmic integrations on a closed divisor arrangement. The stronger equality with the BFKL word recursion is established in the separate [leading-log sewing proof](leading-log-sewing.md); it does not follow from alphabet closure alone.

## Physical moment

The Born source densities, their contour prescriptions, and their independent normalization are established in [born-lla-transform.md](born-lla-transform.md), using [the Born FFOPE calculation, arXiv:2105.13367v2](https://arxiv.org/html/2105.13367v2).

The three listed pairs exhaust the nonzero Born contribution at twist two. The additional effective one-particle singlets have zero Born transition; states beginning at a higher coupling order cannot supply the highest \(\tau^{L-1}\) power at loop \(L\). This is why higher-loop corrections to the terminal transition do not enter this sector. Write

\[
\gamma_s(r)=2[\psi(s+ir)+\psi(s-ir)-2\psi(1)]
\]

for the one-loop energy, with \(s=1/2,1,3/2\) for scalars, fermions, and gluons. After stripping the common \(g^2\), the scalar density is

\[
\rho_\phi(r,s')=-\frac{12\pi^2}
{\cosh\pi r\cosh\pi s'[(r-s')^2+1][(r-s')^2+4]},
\]

and the localized fermion and gluon densities are

\[
\rho_\psi(r)=2\pi^2\operatorname{csch}^2(\pi r),
\qquad \rho_F(r)=-\pi^2\operatorname{sech}^2(\pi r).
\]

All integrations carry \(dr/(2\pi)\) per surviving rapidity. The total energy \(\gamma_{\rm tot}\) is the sum of the two constituent energies, and the propagation phase is \(e^{2i(r+s')\sigma}\), or \(e^{4ir\sigma}\) after localization. Define

\[
\mathcal B_k(\sigma)=\sum_{a=\phi,\psi,F}
\int\rho_a\,e^{ip_a\sigma}
\left(\frac{\gamma_{{\rm tot},a}}4\right)^k.
\tag{1}
\]

At \(k\ge1\), the fermion integral is regular at zero: \(\gamma_1(r)=4\zeta_3r^2+O(r^4)\) cancels its double pole. The zeroth moment keeps the prescribed contact term and framing normalization. Since \(\log v=-2\tau+O(v)\), the first-power highest-log contribution at loop \(k+1\) is

\[
v\,\frac{2^k}{k!}(\log v)^k\mathcal B_k(\sigma).
\tag{2}
\]

Products of two non-vacuum leading-twist contributions start at \(v^2\), so taking the logarithm does not alter (2). At maximal iterated length the fixed BDS-like conversion contributes only the separately specified one-loop term and positive-weight constants multiplying shorter functions. Thus for \(k\ge1\), (1) is the relevant highest-length leading-log sector of the requested logarithmic observable.

## Scalar evolution

The digamma integral gives a coordinate-space operator with the exact eigenvalue

\[
\mathcal H_s e^{2ir\sigma}=\frac{\gamma_s(r)}4e^{2ir\sigma},
\]

\[
\mathcal H_s f(\sigma)=\int_0^\infty\frac{dt}{e^t-1}
\left[f(\sigma)-\frac{e^{-(s-1)t}}2
\{f(\sigma+t/2)+f(\sigma-t/2)\}\right].
\tag{3}
\]

For the scalar, set \(u=(1+e^{2\sigma})^{-1}\), \(b=1-u\), and \(f(\sigma)=\operatorname{sech}\sigma\,h(u)\). A direct change of variables in (3) yields

\[
\frac{\mathcal H_{1/2}f}{\operatorname{sech}\sigma}
=\mathcal Lh(u),
\]

\[
\boxed{\mathcal Lh(u)=\frac12\log(ub)h(u)
+\frac12\int_0^u\frac{h(u)-h(x)}{u-x}\,dx
+\frac12\int_u^1\frac{h(u)-h(x)}{x-u}\,dx.}
\tag{4}
\]

For example, \(\mathcal L1=\tfrac12\log(ub)\), which also follows by differentiating the elementary Fourier transform of \(\Gamma(s+ir)\Gamma(s-ir)/\Gamma(2s)\) at \(s=1/2\). The integral differences in (4) remove the coincident-point singularity. The substitution \(y=e^{-t}\), followed by \(x=uy/(b+uy)\) and \(x=u/(u+by)\) in the two shifted terms, proves the kernel and normalization directly.

The scalar requires two independent coordinates before diagonal restriction. Its Born seed \(S_0(\sigma_1,\sigma_2)\), divided by \(\operatorname{sech}\sigma_1\operatorname{sech}\sigma_2\), is

\[
h_0(u_1,u_2)=-\frac12\int_0^1\left(y-\frac{y^2}2\right)
\left[
\frac1{(b_1+u_1y)(u_2+b_2y)}
+\frac1{(u_1+b_1y)(b_2+u_2y)}
\right]dy,
\tag{5}
\]

where \(b_i=1-u_i\). One derivation uses

\[
\frac1{(d^2+1)(d^2+4)}
=\frac16\int_{-\infty}^{\infty}e^{idy}
\left(e^{-|y|}-\frac12e^{-2|y|}\right)dy
\]

and \(\int dr\,\pi\operatorname{sech}(\pi r)e^{2ir\sigma}/(2\pi)
=\tfrac12\operatorname{sech}\sigma\). Equation (5) is a rational one-dimensional integral; it has length at most one.

The scalar moments are exactly

\[
\mathcal B_k^\phi(\sigma)=
4ub\left[(\mathcal L_1+\mathcal L_2)^kh_0(u_1,u_2)\right]_{u_1=u_2=u}.
\tag{6}
\]

This supplies an explicit all-order evolution and an independently normalized seed.

## Closed divisor arrangement

The seed (5) belongs to the algebra of rational-prefactor MPLs on

\[
\mathcal A_5=\{u_1,u_2,1-u_1,1-u_2,1-u_1-u_2\}.
\tag{7}
\]

Indeed, the two linear integration poles in each summand of (5), their endpoint values, and their resultant produce only these factors. For the first summand the nontrivial resultant is \(b_1b_2-u_1u_2=1-u_1-u_2\); the second has the same factor.

Suppose an iterate belongs to this MPL algebra. In the variable acted on by \(\mathcal L_1\), its nonconstant alphabet has poles \(0,1,1-u_2\). Equation (4) adds only the moving simple pole \(u_1\). All differences among these poles and all endpoint values factor in (7). Therefore rational partial fractions, integration by parts for higher rational poles, and ordinary hyperlogarithmic integration express the new iterate in the same algebra. The logarithmic multiplication term also stays in it. The same argument applies to \(\mathcal L_2\).

Induction proves that every finite iterate in (6) is an MPL on (7), with iterated length at most \(k+1\). This is a finite constructive integration argument, not an inference from the location of singularities alone. Rational prefactors may change and may develop apparent higher-order poles; partial fractions and integration by parts keep them within the same rational field and do not increase the length bound.

The hyperlogarithmic reduction may first be performed at generic complex parameters with non-endpoint poles off the integration paths, then continued to the physical real parameters. Apparent poles of separate partial-fraction terms are not assigned unrelated finite parts. The combined physical moment is regular there: at every fixed \(k\), the original scalar density has exponential decay in both real rapidities, while the energy insertions grow only logarithmically. The finite differences in (4) also cancel the coincident integration pole. These properties justify continuing the combined expression through removable internal divisors; they do not require interchanging an unbounded perturbative sum with an integral.

On the diagonal, the alphabet becomes \(u,1-u,1-2u\). Generic diagonal points lie off the last divisor. The physical integral is regular at \(u=1/2\), so its removable limit there is obtained by the corresponding regularized MPL limit. No elliptic integration is introduced by this specialization.

## Localized pair evolution

The factor of two in the localized propagation must be retained. Put \(A=e^{2\sigma}\). The operator with eigenvalue \(2\gamma_s(r)/4\) on \(e^{4ir\sigma}\) is

\[
\boxed{\mathcal J_sP(A)=4\int_0^1\frac{z\,dz}{1-z^2}
\left[P(A)-\frac{z^{2s-2}}2\{P(A/z)+P(Az)\}\right].}
\tag{8}
\]

It follows from (3) by replacing the coordinate there by \(2\sigma\), multiplying its eigenvalue by two, and setting \(z=e^{-t/2}\). For \(s=1,3/2\), the exponent \(2s-2\) is respectively zero or one, so every kernel is rational.

The gluon and finite-part fermion seeds are

\[
P_F(A)=-\frac{2A\log A}{A^2-1},\qquad
P_{\psi,\rm FP}(A)=-\frac{2(A^2+1)\log A}{A^2-1}.
\tag{9}
\]

The physical fermion prescription adds \(2\log A=4\sigma\). Equation (8) with \(s=1\) annihilates both constants and \(\log A\) exactly, so this contact term cannot affect any \(k\ge1\) moment. The localized contributions are \(\mathcal J_{3/2}^kP_F\) and \(\mathcal J_1^kP_{\psi,\rm FP}\).

Both seeds are rational-prefactor HPLs in \(\{A,1-A,1+A\}\). If an input belongs to that algebra, the \(P(Az)\) term in (8) has integration poles only at \(0,\pm1,\pm1/A\); the \(P(A/z)\) term has only \(0,\pm1,\pm A\). They are separate summands, so no mixed resultant between \(A\) and \(1/A\) is needed. Endpoint values and pair differences return only \(A,1-A,1+A\), up to nonzero constants. Thus the same partial-fraction induction proves HPL closure and length at most \(k+1\) for both localized pairs.

The diagonal scalar alphabet maps into this same three-letter alphabet under \(u=1/(1+A)\). Hence the **complete** leading-twist highest-logarithm coefficient has an MPL representation at every loop within the Born FFOPE formula. This argument does not prove the cancellation of the possible \(1-2u\) letter in the complete answer; the stronger antipodal coefficient prediction uses only \(u,1-u\).

## Intertwiner

The [proved BFKL word generator](bfkl-lla-symbol-generator.md) supplies \(\operatorname{rev}\mathcal S_{k+1}\mathcal I[E^k]\) at all \(k\). In the conventions of (1), the leading-log antipodal target is

\[
\boxed{2u(1-u)\,\mathcal S_{k+1}\mathcal B_k
=\operatorname{rev}\mathcal S_{k+1}\mathcal I[E^k],
\qquad k\ge1.}
\tag{10}
\]

The factorials and coupling powers in (2) are essential for this normalization. Equation (10) is now proved for every \(k\ge1\) by [physical word evolution and pinch-corrected sewing](leading-log-sewing.md), using the independent Born and BFKL representations. The earlier two- and three-loop checks fix useful benchmarks but are not the basis of that all-order proof.

The two-coordinate nature of (6) explains a specific difficulty in translating the physical evolution directly into a one-variable word rule. Diagonal restriction does not commute with a closed operator on arbitrary diagonal data. For instance, a smooth decaying test function \((\sigma_1-\sigma_2)^2e^{-a(\sigma_1^2+\sigma_2^2)}\) vanishes on the diagonal, while \((\mathcal H_{1/2}^{(1)}+\mathcal H_{1/2}^{(2)})\) applied to it has a nonzero diagonal value. A proof of (10) must exploit the special physical seed and its orbit, or keep a two-variable lift until the end. Replacing that orbit by arbitrary one-variable leading data loses necessary information.

The [fixed relative-pole cancellation](born-lla-transform.md) combines the three physical species into one scalar contour class for every moment. The [moving-pole analysis](moving-pole-energy.md) shows why a simple residue-to-eigenvalue substitution still fails: energy insertions bring derivatives and higher Laurent coefficients. The successful sewing proof instead retains the unit propagator and matches the endpoint polynomial with the exact physical pinch counterterm. It uses the special Born seed, without asserting a closed evolution for arbitrary diagonal data. Lower logarithms, higher collinear powers, and the full two-variable duality remain outside these results.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/ope-rational-kernel.py
```

[ope-rational-kernel.py](ope-rational-kernel.py) checks the compact scalar kernel Jacobians and the exact seed and pair-shift endpoint/resultant factors; [ope-rational-kernel.json](ope-rational-kernel.json) stores the certificate. The all-order closure conclusion follows by the displayed induction using those factors. It is not inferred from a finite number of physical loop checks. Linearity permits the two pair-shift summands to be integrated separately; cross-resultants between their distinct pole sets are unnecessary artifacts of combining the two integration problems.

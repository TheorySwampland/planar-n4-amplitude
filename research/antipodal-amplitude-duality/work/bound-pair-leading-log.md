# Bound-pair leading-log closure

The conjugate charge-two gluon bound-state pair has the Born density

\[
\boxed{\rho_2(r)=\frac{\pi^2r^2}{2\sinh^2(\pi r)},\qquad
P_2(A)=\int_{\mathbb R}\frac{dr}{2\pi}\rho_2(r)A^{2ir}
=\frac{A^2[(A^2+1)\log A-(A^2-1)]}{(A^2-1)^3}.}
\tag{1}
\]

Here \(A=e^{2\sigma}\), and \(P_2(1)=1/12\) by continuity. Every finite one-loop-energy moment is an HPL with rational prefactors in the alphabet \(\{A,1-A,1+A\}\). This is a conditional physical sector result: the bound-state FF transition used below is explicitly a conjecture in the Born FFOPE paper. It supplies only one of the twist-four channels, not the complete twist-four coefficient or an antipodal matching theorem.

## Physical input

The independent bound-state measure, energy, and pentagon input comes from Appendix A.3 of [Basso–Sever–Vieira, arXiv:1407.1736v1](https://arxiv.org/abs/1407.1736v1), pinned in [the local source](source/arxiv-1407.1736v1/GluonPaper.tex). For a positive integer charge \(a\),

\[
\begin{aligned}
E_a(r)&=a+g^2\gamma_{1+a/2}(r)+O(g^4),\\
p_a(r)&=2r+O(g^2),\\
\frac{\mu_a(r)}{g^2}&=
\frac{(-1)^a\Gamma(a/2+ir)\Gamma(a/2-ir)}{(a^2/4+r^2)\Gamma(a)}+O(g^2),\\
P_{a|-b}(r|s)&=
\frac{\Gamma(1+(a+b)/2+ir-is)}{\Gamma(1+a/2+ir)\Gamma(1+b/2-is)}+O(g^2),
\end{aligned}
\tag{2}
\]

where

\[
\gamma_s(r)=2[\psi(s+ir)+\psi(s-ir)-2\psi(1)].
\]

The same source's factorized creation formula gives the inverse pentagon factor for pair creation. At equal rapidities this is

\[
P_{a,-a}(0|r,r)=\frac{\Gamma(1+a/2+ir)\Gamma(1+a/2-ir)}{\Gamma(1+a)}+O(g^2).
\tag{3}
\]

The discussion in [Sever–Tumanov–Wilhelm, arXiv:2105.13367v2](https://arxiv.org/abs/2105.13367v2) proposes

\[
F_{F_a\bar F_a}(r,s)=\frac{2\pi}{\mu_a(r)}\delta(r-s).
\tag{4}
\]

For \(a=1\), (4) is the directly computed Born gluon transition. For \(a>1\), the cited paper calls its extension a conjecture and checks the aggregate twist-four prediction against perturbative data. The different helicities are distinguishable, so the pair has symmetry factor one, in the same convention as its \(a=1\) case. Combining (2)–(4) collapses the two rapidities and gives

\[
\begin{aligned}
\rho_a(r)
&=\left[g^{-2}\mu_a(r)P_{a,-a}(0|r,r)\right]_{g=0}\\
&=\boxed{\frac{(-1)^a[\Gamma(a/2+ir)\Gamma(a/2-ir)]^2}{\Gamma(a)\Gamma(a+1)}}.
\end{aligned}
\tag{5}
\]

The factor \(r^2+a^2/4\) cancels using the Gamma recurrence. At \(a=1\), (5) gives exactly \(-\pi^2\operatorname{sech}^2(\pi r)\), the independently normalized first-twist gluon density. At \(a=2\), it gives (1). Thus this state starts at \(g^2T^4\), despite being a pair of charge-two bound states. Its tree-level total energy is four, its momentum is \(4r\), and its one-loop total energy is \(2\gamma_2(r)\).

The subsequent [finite-coupling FFOPE paper, arXiv:2112.10569v2](https://arxiv.org/abs/2112.10569v2), section 3.1, retains (4) by assuming support only on the square limit and checks its axioms. Its section 4.2, “Fusion”, also derives the charge-two localized integrand by taking the bound-state residue of the factorized four-gluon transition. This supplies an additional physical-bootstrap argument for (4); it does not constitute a direct Born wave-function calculation for \(a=2\). The closure proof below needs only (2)–(5).

## Fourier seed

Let \(D=A\partial_A\). Multiplication by \(r^2\) in the localized Fourier integral is \(-D^2/4\). The already prescribed finite-part fermion seed is

\[
P_{\psi,\mathrm{FP}}(A)=-\frac{2(A^2+1)\log A}{A^2-1},\qquad
\rho_\psi(r)=2\pi^2\operatorname{csch}^2(\pi r).
\]

Since \(\rho_2=r^2\rho_\psi/4\),

\[
P_2=-\frac1{16}D^2P_{\psi,\mathrm{FP}},
\tag{6}
\]

which gives (1). The fermion contour contact proportional to \(\log A\) is annihilated by \(D^2\); the charge-two density itself is regular at \(r=0\), so (1) has no finite-part ambiguity. Equivalently, with \(t=\log A\),

\[
P_2(A)=\frac14\operatorname{csch}^2t\,(t\coth t-1).
\tag{7}
\]

## Coordinate evolution

Define the normalized moments

\[
\mathcal B_{a,k}(A)=\int_{\mathbb R}\frac{dr}{2\pi}\rho_a(r)A^{2ir}
\left(\frac{2\gamma_{1+a/2}(r)}4\right)^k.
\tag{8}
\]

The localized evolution from [ope-leading-log-closure.md](ope-leading-log-closure.md) gives the rational integral operator

\[
\boxed{\mathcal J_{1+a/2}P(A)=
4\int_0^1\frac{z\,dz}{1-z^2}
\left[P(A)-\frac{z^a}{2}\{P(A/z)+P(Az)\}\right],}
\tag{9}
\]

with eigenvalue \(\gamma_{1+a/2}(r)/2\) on \(A^{2ir}\). In particular,

\[
\mathcal B_{2,k}=\mathcal J_2^kP_2.
\tag{10}
\]

The coefficient in \(\mathcal W_3\) supplied by this state alone is

\[
\left.\mathcal W_3^{(k+1)}\right|_{F_2\bar F_2,\,T^4\tau^k}
=T^4\frac{(-4\tau)^k}{k!}\mathcal B_{2,k}(A).
\tag{11}
\]

Corrections to the measure, pentagon, terminal transition, and momentum cannot affect this highest power of \(\tau\) at fixed loop order. Equation (11) is stated in the physical OPE coordinates \((T,\sigma)\); converting the complete answer to a fixed-cross-ratio collinear jet also mixes lower-twist terms through the coordinate change.

For a fixed integer \(a\), the factor \(z^a\) in (9) is polynomial and changes no finite pole. Acting on rational-prefactor HPLs, the \(P(Az)\) term has \(z\)-poles at \(0,\pm1,\pm1/A\); the \(P(A/z)\) term has \(0,\pm1,\pm A\). They are integrated separately. Endpoint factors and pairwise pole differences generate only \(A,1-A,1+A\), up to constants. Partial fractions and integration by parts for higher rational poles therefore prove inductively that (10) stays in that HPL algebra and has iterated length at most \(k+1\).

The combined integrand cancels the \(z=1\) divergence. Any separate endpoint terms retain the shared regularization. The original rapidity integral is absolutely convergent for each finite \(k\), since the density decays exponentially and the energy grows logarithmically. This provides a regular physical continuation through the apparent \(A=1\) pole.

## Fixed-charge extension

This closure extends to each fixed positive integer bound-state charge, conditional on the same FF transition conjecture. The Gamma recurrence expresses its seed as a finite differential operator on the known length-one seeds. Define \(R=-D^2/4\), and let

\[
P_F(A)=-\frac{2A\log A}{A^2-1}.
\]

For \(a=2m+1\), \(m\ge0\), and \(a=2m\), \(m\ge1\), respectively,

\[
\begin{aligned}
P_{2m+1}(A)
&=\frac{\displaystyle\prod_{j=0}^{m-1}[R+(j+1/2)^2]^2}{\Gamma(2m+1)\Gamma(2m+2)}P_F(A),\\
P_{2m}(A)
&=\frac{\displaystyle R\prod_{j=1}^{m-1}[R+j^2]^2}{2\Gamma(2m)\Gamma(2m+1)}P_{\psi,\mathrm{FP}}(A).
\end{aligned}
\tag{12}
\]

No differential operator in (12) increases iterated length or introduces a new finite singularity. Thus \(\mathcal B_{a,k}=\mathcal J_{1+a/2}^kP_a\) is HPL of length at most \(k+1\) for every fixed \(a,k\). This is not a proof about the infinite sum over \(a\), nor does it include small-fermion effective excitation pairs or general multiparticle states at the same twist.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/bound-pair-leading-log.py
```

The script records the exact seed differential identity and regular limit, checks the Gamma density reduction against the charge-one normalization, and compares the charge-two Fourier seed and first energy moment against direct real-rapidity quadrature. [The JSON certificate](bound-pair-leading-log.json) records the results. Source hashes and extraction scope are stored in [provenance.json](source/arxiv-1407.1736v1/provenance.json).

# One-gluon correlated soft kernel

The leading-twist one-gluon hexagon OPE sector has a particularly simple correlated soft limit: at any fixed perturbative order its coefficient of \(T^2\) is determined by the single nearest rapidity pole and is a polynomial in \(\tau,\sigma\). A local residue formula gives this sector without an infinite residue sum. The highest ordinary collinear logarithm can be evaluated at every loop explicitly.

This is a result for one OPE sector. The fixed-longitudinal remainder estimate in the usual OPE cannot by itself exclude higher-twist contributions in the correlated limit. Nor does this residue implement the antipode: it acts on the ordinary amplitude function, before symbol reversal. These distinctions matter when comparing it with the form-factor terminal kernel.

## Input and normalization

Use \(g^2=\lambda/(4\pi)^2\), and the OPE-normalized logarithm \(r=\log\mathcal W\). The leading-twist formula and its BDS subtraction are [Papathanasiou, arXiv:1310.5735v2, equations (14)–(23)](https://arxiv.org/html/1310.5735v2#S2.SS2):

\[
r_{\rm gl}=2\cos\phi\,e^{-\hat\tau}
\int_{\mathbb R}\frac{dq}{2\pi}\,
\mu(q,g)e^{-\gamma(q,g)\hat\tau+ip(q,g)\hat\sigma},
\qquad R=r-r^{\rm BDS},
\]

\[
\mu(q,g)=-\frac{\pi g^2}{(q^2+1/4)\cosh\pi q}+O(g^4),
\qquad p(q,g)=2q+O(g^2),
\]

\[
\gamma(q,g)=g^2\gamma_1(q)+O(g^4),\qquad
\gamma_1(q)=2\left[\psi(3/2+iq)+\psi(3/2-iq)-2\psi(1)\right].
\tag{1}
\]

The last expression follows by expanding the paper's dispersion integral. The BDS term in this sector is

\[
r^{\rm BDS}_{\rm gl}
=-\frac{\Gamma_{\rm cusp}}2\cos\phi\,e^{-\hat\tau}
\left[e^{-\hat\sigma}\log(1+e^{2\hat\sigma})
+e^{\hat\sigma}\log(1+e^{-2\hat\sigma})\right],
\quad
\Gamma_{\rm cusp}=4g^2-\frac{4\pi^2}{3}g^4+O(g^6).
\tag{2}
\]

These are not formulas for the BDS-like coefficient used in the main proposition. The latter has the separately fixed one-loop kinematic conversion. In particular the order-\(g^2\) answer below is entirely BDS in the remainder normalization.

The paper's cross-ratio order is \((u_1,u_2,u_3)=(\hat v,\hat w,\hat u)\) relative to the original duality letter. Its \(e^{-\hat\tau},e^{\hat\sigma},e^{i\phi}\) are the same \(\hat T,\hat S,\hat F\). Therefore use

\[
\hat\tau=\tau+\sigma,\qquad
\hat\sigma=\tau-\sigma,\qquad \phi=0,
\qquad T=e^{-\tau},\quad S=e^\sigma.
\tag{3}
\]

## Nearest-pole reduction

At a fixed loop order the integrand is a finite sum of rational functions and polygamma functions with poles only at \(q=i(k+1/2)\), as proved for this sector in [the same paper, §3.1, equations (37)–(38)](https://arxiv.org/html/1310.5735v2#S3.SS1). The Fourier contour closes upward when \(\hat\sigma>0\). In the correlated limit \(T\to0\) at fixed \(S>0\), the pole indexed by \(k\ge0\) contributes the exponential factor

\[
e^{-\hat\tau-(2k+1)\hat\sigma}
=T^{2k+2}S^{2k}.
\tag{4}
\]

Each pole has finite order at each perturbative order. Its residue is a polynomial in \(\hat\tau,\hat\sigma\), with kinematics-independent coefficients from the weak-coupling dispersion and measure. Consequently only \(q=i/2\) contributes to \(T^2\) in this sector, and

\[
\left.r_{\rm gl}\right|_{T^2}
=2iT^2\operatorname*{Res}_{z=0}
\left\{\mu(i/2+z,g)
e^{-\gamma(i/2+z,g)\hat\tau
+i[p(i/2+z,g)-i]\hat\sigma}\right\}.
\tag{5}
\]

Equation (5) is understood coefficientwise in formal perturbation theory. It does not interchange a finite-coupling Zhukowski-cut limit with the weak-coupling expansion. At fixed order the coefficients of the remaining residue series grow at most polynomially in \(k\), with harmonic sums and logarithms, so its extra powers of \(T^2\) separate the nearest-pole contribution locally for fixed \(S\).

For the one-loop measure, putting \(q=i/2+z\) gives

\[
\frac{\mu(q,g)}{g^2}=\frac1{z^2}+\frac{i}{z}+O(1).
\]

Thus

\[
\left.r_{\rm gl}^{(1)}\right|_{T^2}
=-2T^2(2\hat\sigma+1)
=-2T^2[2(\tau-\sigma)+1].
\tag{6}
\]

It equals (2) at order \(g^2\), as required by the absence of a one-loop remainder.

## Highest collinear logarithm

At loop \(L\), the coefficient of \(\hat\tau^{L-1}\) comes only from the tree-level measure and \(L-1\) insertions of \(-g^2\gamma_1\hat\tau\). Digamma recurrence gives

\[
\gamma_1(i/2)=2,\qquad \gamma_1'(i/2)=2i.
\]

The residue of the measure times \(\gamma_1^{L-1}e^{2iz\hat\sigma}\) is therefore

\[
i\,2^{L-1}(2\hat\sigma+L).
\]

Including the propagation and Taylor coefficient yields the exact sector result

\[
\boxed{
\left.r_{\rm gl}^{(L)}\right|_{T^2,\,\text{highest }\hat\tau}
=-\frac{2^L(-\hat\tau)^{L-1}}{(L-1)!}
(2\hat\sigma+L)T^2.
}
\tag{7}
\]

For \(L\ge2\), the BDS subtraction has no \(\hat\tau^{L-1}\) term, so the same expression holds for this part of the remainder. Equation (7) selects the highest power of the ordinary collinear variable \(\hat\tau\); it is not claimed to select the highest power of \(\tau\) after (3), since lower-\(\hat\tau\) terms can contain higher powers of \(\hat\sigma\).

## Two-loop finite term

The supplied `anc/MHV_full.m` gives \(I=\sum g^{2L}\sum_n\hat\tau^n h_{n,L}(\hat\sigma)\) for the integral in the first equation. Put \(x=e^{-2\hat\sigma}\). At leading \(\sqrt x\), only depth-one HPLs in terms multiplied by \(1/\sqrt x\) survive: \(H_m(-x)=-x+O(x^2)\), whereas positive-index depth at least two starts at \(O(x^2)\). This extracts

\[
\begin{aligned}
h_{0,1}&=e^{-\hat\sigma}[-2\hat\sigma-1]+O(e^{-3\hat\sigma}\operatorname{poly}\hat\sigma),\\
h_{0,2}&=e^{-\hat\sigma}[6+4\hat\sigma+(2\pi^2/3)\hat\sigma]+O(e^{-3\hat\sigma}\operatorname{poly}\hat\sigma),\\
h_{1,2}&=4e^{-\hat\sigma}(1+\hat\sigma)+O(e^{-3\hat\sigma}\operatorname{poly}\hat\sigma).
\end{aligned}
\]

After the subtraction (2), the complete two-loop coefficient of \(T^2\) in the one-gluon sector is

\[
\left.R_{\rm gl}^{(2)}\right|_{T^2}
=T^2\left[8(\tau^2-\sigma^2)+16\tau+12-\frac{2\pi^2}{3}\right].
\tag{8}
\]

The \(\pi^2\) term is retained here because (8) is a function-level asymptotic coefficient. Positive-weight constants must be treated according to the full maximal-symbol convention when returning to the main proposition.

## Mechanism scope

Equation (5) implies that applying only a local contour substitution to this one-gluon integral cannot generate a nonpolynomial dependence such as \(\log(1+e^{-2\sigma})\) at order \(T^2\). A comparison with such form-factor coefficients must involve an additional operation: the antipode before taking this limit, a different sector, or a transform that is not local at the nearest pole. This is a restriction on the proposed local-residue mechanism, not a contradiction with the duality or with a terminal-transition formula.

The omitted ordinary OPE terms are \(O(e^{-2\hat\tau})\) at fixed \(\hat\sigma\). Since \(\hat\sigma\) also tends to infinity, that estimate does not establish their correlated order. A sufficient exclusion criterion would bound the total-momentum Fourier densities of every higher-twist sector in a positive analytic strip, uniformly enough to sum the twist tower. A twist-\(m\) coefficient with decay \(e^{-a\hat\sigma}\), \(a>0\), contributes \(T^{m+a}S^{a-m}\) up to logarithms; then \(m\ge2\) cannot affect \(T^2\). Such a uniform physical bound has not been proved here. The nearest-pole reduction establishes the one-gluon contribution exactly without making it the definition of the whole amplitude.

The subsequent [full two-loop expansion](physical-collinear-jet.md) derives (8) from the complete independent GSVV amplitude, so no additional net first-power contribution is missing at that order. It also demonstrates that reversal and scalar power truncation do not commute for the physical observables. The relevant amplitude-side object is the [Regge boundary first-entry tail](antipodal-regge-boundary.md), which survives when the Euclidean scalar leading symbol vanishes. These results sharpen the mechanism without asserting all-loop higher-twist suppression.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/amplitude-soft-kernel.py
```

The script parses the relevant published ancillary expressions as data, proves the local measure and digamma identities, and checks (6)–(8) exactly. [amplitude-soft-kernel.json](amplitude-soft-kernel.json) records the formulas and SHA-256 hashes. The versioned source archive, source TeX, and used ancillary file are retained in [source/arxiv-1310.5735v2](source/arxiv-1310.5735v2). No complete-amplitude or form-factor loop calculation is repeated.

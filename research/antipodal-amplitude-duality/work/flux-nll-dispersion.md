# Flux-tube NLL dispersion input

This note supplies the one-loop momentum and two-loop energy needed for the first-power next-to-leading-logarithmic form-factor OPE. It uses the independently known GKP flux-tube spectrum, without making a choice of form-factor terminal transition or CDD factor. It does not establish the completeness of the first-power NLL state sum.

## Source and normalization

The primary source is B. Basso, [Exciting the GKP string at any coupling, arXiv:1010.5237v2](https://arxiv.org/html/1010.5237v2), §4.1–4.2, especially equations (4.16), (4.19), (4.21), (4.22), and (4.24). The downloaded TeX source is [gkpRev.tex](source/arxiv-1010.5237v2/gkpRev.tex), with labels `GLOa`, `WCH`, `WCGF`, `WCLF`, and `WCSF`. The coupling is exactly the convention used here:

\[
g^2=\frac{\lambda}{16\pi^2}.
\]

Write the one-particle dispersion at fixed Bethe rapidity \(r\) as

\[
E_s(r)=1+g^2\gamma_{0,s}(r)+g^4\gamma_{1,s}(r)+O(g^6),
\qquad
p_s(r)=2r+g^2p_{1,s}(r)+O(g^4).
\]

Here \(s=\tfrac12,1,\tfrac32\) labels the scalar, large fermion, and gluon, respectively. It is the argument shift in the energy digamma function; the momentum does not use the same shift for all species.

## Explicit insertion

Let \(\psi_m(z)=\partial_z^{m+1}\log\Gamma(z)\), with \(\psi_0=\psi\). Then

\[
\boxed{\gamma_{0,s}(r)
=2\bigl[\psi(s+ir)+\psi(s-ir)-2\psi(1)\bigr]}
\]

and the two-loop correction is universal in \(s\):

\[
\boxed{\gamma_{1,s}(r)
=-\frac{\pi^2}{3}\gamma_{0,s}(r)
-\psi_2(s+ir)-\psi_2(s-ir)-12\zeta_3.}
\tag{1}
\]

The momentum correction is

| Species | \(p_{1,s}(r)\) |
| --- | --- |
| Scalar | \(-2\pi\tanh(\pi r)\) |
| Large fermion | \(-2\pi\coth(\pi r)\) |
| Gluon | \(-2\pi\tanh(\pi r)\) |

Before using reflection, the large-fermion expression is

\[
p_{1,1}(r)=2i\bigl[\psi(1+ir)-\psi(1-ir)\bigr]-\frac2r.
\tag{2}
\]

The term \(-2/r\) comes from the central Zhukowski cut and must be retained. Equation (2) is the fixed-Bethe-rapidity expansion, on the large sheet. The full finite-coupling fermion momentum is regular as a function of the physical Zhukowski variable; the expansion in \(g^2\) at fixed \(r\) is not uniform near \(r=0\).

Differentiating the one-loop energy twice gives a compact equivalent form:

\[
\boxed{\gamma_{1,s}
=\frac12\partial_r^2\gamma_{0,s}
-\frac{\pi^2}{3}\gamma_{0,s}-12\zeta_3.}
\tag{3}
\]

For an unlocalized scalar pair, define

\[
H_{0,\phi}(r,q)=\frac{\gamma_{0,1/2}(r)+\gamma_{0,1/2}(q)}4,
\qquad
H_{1,\phi}(r,q)=\frac{\gamma_{1,1/2}(r)+\gamma_{1,1/2}(q)}4.
\]

For a localized fermion or gluon pair,

\[
H_{0,a}(r)=\frac{\gamma_{0,s_a}(r)}2,
\qquad H_{1,a}(r)=\frac{\gamma_{1,s_a}(r)}2.
\]

Therefore

\[
H_{1,a}=\frac12\Delta_aH_{0,a}
-\frac{\pi^2}{3}H_{0,a}-6\zeta_3,
\quad
\Delta_\phi=\partial_r^2+\partial_q^2,
\quad
\Delta_\psi=\Delta_F=\partial_r^2.
\tag{4}
\]

The total pair momentum corrections are

\[
P_{1,\phi}(r,q)=-2\pi[\tanh(\pi r)+\tanh(\pi q)],
\quad
P_{1,\psi}(r)=-4\pi\coth(\pi r),
\quad
P_{1,F}(r)=-4\pi\tanh(\pi r).
\tag{5}
\]

## Derivation and undamped integral

The BES vacuum coefficients in source equation (4.16) give

\[
\gamma^{\varnothing}_1=2g\left(1-\frac{\pi^2g^2}{3}\right)+O(g^5),
\qquad
\gamma^{\varnothing}_2=4\zeta_3g^4+O(g^6).
\]

Using the Neumann series of equation (3.39), with even Bessel functions in \(\gamma_+\), one obtains at fixed integration variable \(t\)

\[
\gamma_-^{\varnothing}(2gt)
=4g^2t-g^4\left(\frac{4\pi^2t}{3}+2t^3\right)+O(g^6),
\qquad
\gamma_+^{\varnothing}(2gt)=O(g^6).
\]

The last pointwise estimate does **not** allow the undamped integral of \(\gamma_+\) to be discarded. Exactly integrating its Bessel series first gives

\[
\int_0^\infty\frac{dt}{t}\gamma_+^{\varnothing}(2gt)
=2\sum_{n\ge1}\gamma^{\varnothing}_{2n}
=8\zeta_3g^4+O(g^6),
\]

because \(\int_0^\infty J_{2n}(x)\,dx/x=1/(2n)\). Each species' energy contains minus this undamped contribution, either explicitly or after splitting \((1-e^{-t})^{-1}=1+(e^t-1)^{-1}\).

The damped \(\gamma_-\) contribution is evaluated with

\[
\int_0^\infty dt\,
\frac{e^{-st}\cos(rt)-e^{-t}}{1-e^{-t}}
=-\operatorname{Re}\psi(s+ir)+\psi(1),
\]

\[
\int_0^\infty dt\,t^2
\frac{e^{-st}\cos(rt)-e^{-t}}{1-e^{-t}}
=-\operatorname{Re}\psi_2(s+ir)+\psi_2(1).
\]

It yields \(-\frac{\pi^2}{3}\gamma_{0,s}-2\operatorname{Re}\psi_2(s+ir)-4\zeta_3\). Adding the undamped term yields (1), including \(-12\zeta_3\). This explains the otherwise easy-to-miss constant.

For the momentum, the damped sine integral gives the digamma difference. The scalar and gluon both have shift \(\tfrac12\); the large fermion has shift \(1\), together with the extra undamped term \(-2/r\). Digamma reflection then gives the table above.

## Born-density derivative

Using the existing Born densities from [born-lla-transform.md](born-lla-transform.md), define

\[
D_\phi=\partial_r+\partial_q,
\qquad D_\psi=D_F=\partial_r.
\]

There is an exact identity on each rapidity contour away from its singularity:

\[
\boxed{P_{1,a}\rho_{0,a}=2D_a\rho_{0,a}.}
\tag{6}
\]

For the scalar, the rational factor in \(\rho_{0,\phi}\) depends only on \(r-q\), so its derivative cancels in \(D_\phi\). For the localized pair densities, differentiation of \(\operatorname{csch}^2(\pi r)\) or \(\operatorname{sech}^2(\pi r)\) proves (6) immediately.

All three phases satisfy

\[
D_a e^{iP_{0,a}\sigma}=4i\sigma e^{iP_{0,a}\sigma}.
\]

Consequently, with the same contour and any required endpoint/contact term, integration by parts rewrites the momentum insertion as

\[
\int\rho_{0,a}e^{iP_{0,a}\sigma}
i\sigma P_{1,a}H_{0,a}^k
=8\sigma^2\mathcal B_{k,a}
-2ik\sigma\int\rho_{0,a}e^{iP_{0,a}\sigma}
H_{0,a}^{k-1}D_aH_{0,a}.
\tag{7}
\]

The integration measure in this formula is the same as in \(\mathcal B_{k,a}\): \(dr/(2\pi)\) for a localized pair and \(dr\,dq/(2\pi)^2\) for the scalar. Equation (7) is a reduction of the momentum term, not a proof that a finite-part contour has no contact term.

## NLL moment and zero mode

For existing Born channels the dispersion part fits the normalized NLL coefficient

\[
[v\,g^{2k+4}(\log v)^k]\mathcal W
=\frac{2^k}{k!}\bigl[C_k+kD_{k-1}\bigr],
\]

where

\[
C_k=\sum_a\int e^{iP_{0,a}\sigma}
\bigl(\rho_{1,a}+i\sigma P_{1,a}\rho_{0,a}\bigr)H_{0,a}^k,
\qquad
D_{k-1}=\sum_a\int e^{iP_{0,a}\sigma}
\rho_{0,a}H_{1,a}H_{0,a}^{k-1}.
\]

Additional channels beginning at \(g^4\), if present, enter \(C_k\) with their leading density and one-loop energy. They are not determined by this note.

At the large-fermion zero mode,

\[
\gamma_{0,1}(r)=4\zeta_3r^2+O(r^4),
\qquad
\gamma_{1,1}(0)=-8\zeta_3,
\qquad
p_{1,1}(r)=-\frac2r+O(r).
\]

Thus the argument that positive energy moments erase the Born fermion contact cannot be carried over unchanged. The energy insertion \(\rho_{0,\psi}H_{1,\psi}H_{0,\psi}^{k-1}\) retains a double pole at \(k=1\); the momentum insertion retains a cubic pole at \(k=0\) and a simple pole at \(k=1\). The three-loop NLL moment already requires the physical fermion prescription. For \(k\ge2\), these two particular insertion terms have no local pole, although a separately derived density correction may have its own singularity.

For completeness, the small-fermion expansion at fixed Bethe rapidity, source equation (4.24), is

\[
E_{\rm small}(r)=1+O(g^6),
\qquad p_{\rm small}(r)=\frac{2g^2}{r}+O(g^4).
\]

Small-fermion attachments can therefore change effective twist-two state counting even though their one-loop and two-loop anomalous energies vanish at fixed rapidity. Their transition and contour data must be supplied separately.

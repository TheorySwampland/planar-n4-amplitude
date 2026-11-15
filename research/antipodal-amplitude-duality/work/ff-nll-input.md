# First-power FF NLL insertion

The complete next-to-leading-logarithmic insertion for the three Born pair channels has an explicit rapidity-space form. It requires only the one-loop correction to the source density, one-loop momentum, and two-loop energy. It does **not** require choosing the higher-order completion of the scalar CDD factor. Its physical completeness nevertheless remains conditional on the proposed delta-function fermion and gluon terminal transitions, including their interpretation on the fermion rapidity surface. The separate [twist-two state note](ff-twist2-state.md) records that issue.

## Source

The primary formulae used here are:

* [1306.2058v2](https://arxiv.org/abs/1306.2058v2), scalar pentagon and measure expansions, source labels `Ppert`, `alpha`, and `measure-NLO` in [DataPaperv2.tex](source/arxiv-1306.2058v2/DataPaperv2.tex).
* [1402.3307v1](https://arxiv.org/abs/1402.3307v1), creation amplitudes and finite-coupling source prefactors, source labels `scalarCase`, `fermionCase`, `FandExponent`, `muSummary`, and `FCPs` in [2pt.tex](source/arxiv-1402.3307v1/2pt.tex).
* [2105.13367v2](https://arxiv.org/abs/2105.13367v2), the directly calculated Born FF transitions and their normalization, source labels `FFBorn`, `W3-2pt`, and `creation-amplitudes` in [paperII.tex](source/arxiv-2105.13367v2/paperII.tex).
* [2112.10569v2](https://arxiv.org/abs/2112.10569v2), equations (8), (25), and (26), giving the proposed localized terminals, scalar terminal in terms of its CDD factor, and the perturbatively fitted first coefficient of that factor. See [paperIII.tex](source/arxiv-2112.10569v2/paperIII.tex).
* [1010.5237v2](https://arxiv.org/abs/1010.5237v2), the dispersion input derived in [flux-nll-dispersion.md](flux-nll-dispersion.md).

The source-measure expansions below are algebraic consequences of these inputs. Their simplifications are checked exactly by [ff-nll-input.py](ff-nll-input.py), with output [ff-nll-input.json](ff-nll-input.json). This algebra check is not an independent verification of a terminal-transition conjecture.

The complete two-loop coefficient, including momentum and the physical fermion contour, was subsequently compared with the independently known FF first jet at four values of \(\sigma\). Agreement is better than \(4.3\times10^{-13}\); the reproducible check is [ff-nll-two-loop.py](ff-nll-two-loop.py), with [numerical output](ff-nll-two-loop.json). The all-NLL MPL closure and combined low-moment contact cancellation are proved in [ff-nll-closure.md](ff-nll-closure.md).

## Normalization

Write \(q=g^2=\lambda/(16\pi^2)\). At first collinear power \(v\), \(\log v=-2\tau+O(v)\), and define

\[
A_s(r)=\psi(s+ir)+\psi(s-ir)-2\psi(1),\qquad
t_r=\tanh(\pi r),\qquad c_r=\coth(\pi r).
\]

All surviving integrations carry \(dr/(2\pi)\). The normalized Born densities are

\[
\rho_{0,\phi}(r,s)=\frac{-12\pi^2}{\cosh(\pi r)\cosh(\pi s)[(r-s)^2+1][(r-s)^2+4]},
\]

\[
\rho_{0,\psi}(r)=2\pi^2\operatorname{csch}^2(\pi r),\qquad
\rho_{0,F}(r)=-\pi^2\operatorname{sech}^2(\pi r).
\]

The scalar phase is \(P_{0,\phi}=2(r+s)\), and the localized phases are \(P_{0,\psi}=P_{0,F}=4r\). Set

\[
H_{0,\phi}=\tfrac12[A_{1/2}(r)+A_{1/2}(s)],\qquad
H_{0,\psi}=A_1(r),\qquad H_{0,F}=A_{3/2}(r).
\]

Thus the anomalous pair energy is \(4qH_0+4q^2H_1+O(q^3)\), while the density is \(q\rho_0[1+qb+O(q^2)]\). The full normalized insertion is

\[
\boxed{\begin{aligned}
b_\phi(r,s)&=-H_{0,\phi}^2+\pi^2\left[\frac74(t_r^2+t_s^2)-\frac12t_rt_s-\frac43\right],\\
b_\psi(r)&=-H_{0,\psi}^2+3\pi^2c_r^2-\frac{4\pi^2}3,\\
b_F(r)&=-H_{0,F}^2+3\pi^2t_r^2-\frac{4\pi^2}3.
\end{aligned}}
\tag{1}
\]

The total momentum and energy corrections are

\[
P_{1,\phi}=-2\pi(t_r+t_s),\qquad
P_{1,\psi}=-4\pi c_r,\qquad P_{1,F}=-4\pi t_r,
\tag{2}
\]

\[
H_{1,a}=\frac12\Delta_aH_{0,a}-\frac{\pi^2}3H_{0,a}-6\zeta_3,
\quad \Delta_\phi=\partial_r^2+\partial_s^2,
\quad \Delta_\psi=\Delta_F=\partial_r^2.
\tag{3}
\]

These formulae retain transcendental constants. At maximal iterated length, constant multiples of shorter functions must be removed only after the rapidity integrations: a factor such as \(\pi^2\tanh^2(\pi r)\) is not a constant and cannot be dropped beforehand.

## Scalar derivation

Let \(h_\pm(r)=\psi(\tfrac12\pm ir)-\psi(1)\). The scalar direct pentagon is \(P=P_0(1+q\alpha+O(q^2))\), where

\[
\begin{aligned}
\alpha(r,s)={}&\psi_1(\tfrac12+ir)+\psi_1(\tfrac12-is)-\frac{\pi^2}3\\
&+h_+(r)h_+(s)+h_-(r)h_-(s)
+h_-(r)h_+(s)-h_+(r)h_-(s).
\end{aligned}
\tag{4}
\]

The measure correction \(\mu_\phi=\mu_{0,\phi}(1+qm_\phi+O(q^2))\) is

\[
m_\phi(r)=\frac{4\pi^2}3-2\pi^2\operatorname{sech}^2(\pi r)-2h_+(r)h_-(r)
=-\frac{2\pi^2}3+\frac{3\pi^2}2t_r^2-\frac12A_{1/2}(r)^2.
\tag{5}
\]

The creation pentagon is \(1/[q(r-s+i)(r-s+2i)P(r|s)]\), so its relative correction is \(-\alpha(r,s)\). The rational factor has no coupling correction. Watson's relation implies that the relative scalar S-matrix correction is \(\alpha(r,s)-\alpha(s,r)\). Equation (25) of 2112.10569 therefore gives the terminal correction

\[
f_{1,\phi}(r,s)=\frac{\alpha(r,s)-\alpha(s,r)}2
-\frac{m_\phi(r)+m_\phi(s)}2+G_1(r,s),
\tag{6}
\]

where

\[
G_1(r,s)=\frac{\pi^2}2(t_r-t_s)^2.
\tag{7}
\]

Multiplying the two measures, creation pentagon, and terminal gives

\[
b_\phi=\frac{m_\phi(r)+m_\phi(s)}2
-\frac{\alpha(r,s)+\alpha(s,r)}2+G_1.
\tag{8}
\]

Digamma reflection, \(h_+-h_-=i\pi t\), reduces (8) to (1). In particular, the scalar phase cancels before integration. This cancellation makes the scalar density correction symmetric under \(r\leftrightarrow s\), as required.

Equation (7) was obtained in 2112.10569 by fitting a bounded-weight polygamma ansatz to the independently computed two-loop FF. It does not depend on higher-loop bootstrap data or on the all-coupling octagon-kernel completion. It is consequently suitable as an independent two-loop constraint within that ansatz class, but should not be represented as a direct one-loop calculation of the unintegrated transition or a uniqueness result in a larger function space.

## Localized pair derivation

Assume the proposed terminal \(F_{a\bar a}(r,s)=d_a2\pi\delta(r-s)/\mu_a(r)\), with the degeneracies already incorporated in \(\rho_0\). Its relative correction is \(-m_a\); it cancels one of the two measure corrections. The remaining density is proportional to \(\mu_a(r)/P_{a\bar a}(r|r)\), so \(b_a=m_a-\beta_a\), where \(\beta\) is the direct conjugate pentagon correction.

The source prefactors in appendix C of 1402.3307 give an especially short derivation. Define

\[
T_s(r)=\psi_1(s+ir)+\psi_1(s-ir),\qquad
Q_2(r)=(r+i/2)^{-2}+(r-i/2)^{-2},\qquad d=r^2+\tfrac14.
\]

At order \(q\), only the first BES source component enters the quadratic source term: \(\kappa_1/g=A_s/2\) up to a convention sign irrelevant at equal rapidities, and \(\widetilde\kappa_1/g=\pi\chi/2\), with \(\chi=c_r\) for the fermion and \(\chi=t_r\) for the gluon. The elementary Bessel integral contributes \(T_s-2\zeta_2\) to the pentagon exponent. Therefore

\[
m_a=R_{\mu,a}+2\zeta_2-T_{s_a}-\frac{A_{s_a}^2}2+\frac{\pi^2\chi_a^2}2,
\]

\[
\beta_a=R_{P,a}+T_{s_a}-2\zeta_2+\frac{A_{s_a}^2}2-\frac{\pi^2\chi_a^2}2,
\tag{9}
\]

with the rational Zhukowski corrections

| Pair | \(R_\mu\) | \(R_P\) |
| --- | --- | --- |
| Large fermion | \(5/(2r^2)\) | \(1/(2r^2)\) |
| Gluon | \(\frac52Q_2+1/d\) | \(\frac12Q_2+1/d\) |

For example, the large-fermion direct prefactor contains \(\sqrt{x^2(x^2-q)}\), whose reciprocal contributes \(5/(2r^2)\) after \(x(r)=r-q/r+O(q^2)\). Its conjugate prefactor is \(\sqrt{x^2/(x^2-q)}\), contributing \(1/(2r^2)\). For the gluon, the four factors \(x^\epsilon x^\eta-q\) give the second row.

Subtract (9) and use

\[
T_1=r^{-2}-\pi^2\operatorname{csch}^2(\pi r),\qquad
T_{3/2}=\pi^2\operatorname{sech}^2(\pi r)+Q_2.
\]

This yields the localized formulae in (1). The rational gluon contribution cancels exactly: the prefactor difference contributes \(2Q_2\), and the trigamma shift contributes \(-2Q_2\). The plus sign in \(T_{3/2}=T_{1/2}+Q_2\) follows from \((\tfrac12\pm ir)^{-2}=-(r\mp i/2)^{-2}\); omitting this \(i^2\) sign would leave a spurious \(4Q_2\) term.

## All-NLL moment

For \(k\ge0\), set

\[
C_k=\sum_{a=\phi,\psi,F}\int\rho_{0,a}e^{iP_{0,a}\sigma}
\bigl(b_a+i\sigma P_{1,a}\bigr)H_{0,a}^k,
\]

\[
D_{k-1}=\sum_{a=\phi,\psi,F}\int\rho_{0,a}e^{iP_{0,a}\sigma}
H_{1,a}H_{0,a}^{k-1}.
\tag{10}
\]

The term \(kD_{k-1}\) is defined to vanish at \(k=0\). Expanding \(q\rho_0(1+qb)e^{i(P_0+qP_1)\sigma}\exp[2\log v(qH_0+q^2H_1)]\) gives

\[
\boxed{[v\,g^{2k+4}(\log v)^k]\mathcal W_3
=\frac{2^k}{k!}\bigl(C_k+kD_{k-1}\bigr).}
\tag{11}
\]

Equivalently its moment EGF is

\[
\mathcal N(t,\sigma)=\sum_a\int\rho_{0,a}e^{iP_{0,a}\sigma}
\left(b_a+i\sigma P_{1,a}+tH_{1,a}\right)e^{tH_{0,a}}.
\tag{12}
\]

This is a concrete all-NLL insertion, using a fixed finite set of rapidity functions. Any genuine extra channel whose density begins at \(g^4\) must be added to (12) as \(\int\rho_{1,\mathrm{new}}e^{iP_{0,\mathrm{new}}\sigma+tH_{0,\mathrm{new}}}\). It cannot be reconstructed merely by adjusting a three-pair measure.

For the connected FF remainder, the conversion \(\log\mathcal W_3=(\Gamma_{\rm cusp}/4)\mathcal W_3^{(1)}+R_3\) changes the two-loop constant term by \(-\pi^2\mathcal W_3^{(1)}/3\) on the OPE side. It has lower iterated length. At \(k\ge1\), the cusp subtraction has no power \((\log v)^k\) in the first-power jet. Thus the target maximal-length comparison is

\[
u(1-u)\,\mathcal S_{k+3}(C_k+kD_{k-1})
=\operatorname{rev}\mathcal S_{k+3}\mathcal I\left[\Phi_1E^k+kE_1E^{k-1}\right].
\tag{13}
\]

The prefactor here is \(u(1-u)\), rather than the leading-log \(2u(1-u)\), because the BFKL relative correction is expanded in \(a=2g^2\). At \(k=0\), the independent two-loop anchor is \(\mathcal S_3C_0=8\mathcal S_3[\operatorname{Li}_3u+\operatorname{Li}_3(1-u)]/[u(1-u)]\). This note supplies the insertion for testing (13); it does not claim to have proved (13).

## Useful reduction and contour

For either localized Born density,

\[
3\pi^2\chi_a^2-\frac{4\pi^2}3
=\frac{\rho_{0,a}''}{2\rho_{0,a}}-\frac{\pi^2}3.
\tag{14}
\]

Also \(P_{1,a}\rho_{0,a}=2D_a\rho_{0,a}\), with \(D_\phi=\partial_r+\partial_s\) and \(D_\psi=D_F=\partial_r\). These identities convert the thermal and momentum terms into Fourier derivatives or integration by parts and connect (12) to the existing Born evolution.

A useful alternative is to use the one-particle momentum as coordinate: \(r_{\rm new}=r+qp_{1,a}(r)/2\). For a localized pair, the relative density and energy insertions then become

\[
\widetilde b_\psi=-H_{0,\psi}^2-\frac{\pi^2}3,\qquad
\widetilde b_F=-H_{0,F}^2-\frac{\pi^2}3,
\]

\[
\widetilde H_{1,a}=H_{1,a}-\frac{p_{1,a}}2\partial_rH_{0,a}.
\tag{15}
\]

For scalars, writing \(\delta=r-s\) and \(R(\delta)=[(\delta^2+1)(\delta^2+4)]^{-1}\), the same coordinate change gives

\[
\widetilde b_\phi=-H_{0,\phi}^2+\frac{2\pi^2}3
-\frac{\pi^2}4(t_r+t_s)^2
+\pi(t_r-t_s)\partial_\delta\log R(\delta).
\tag{16}
\]

Equations (14)–(16) hold away from singularities. The coordinate change is nonuniform around the shrinking fermion cut and does not remove the physical prescription issue. In the original fixed-rapidity insertion, \(b_\psi\sim3/r^2\), so \(\rho_{0,\psi}b_\psi H_{0,\psi}^k\) has a fourth-order pole at \(k=0\), a second-order pole at \(k=1\), and no pole for \(k\ge2\). The momentum and energy terms have the low-moment singularities recorded in [flux-nll-dispersion.md](flux-nll-dispersion.md). A naive real-line finite part need not equal the expansion of the finite-coupling physical contour. In particular, no claim of low-moment contact cancellation follows merely from the leading-log calculation.

The direct combined Laurent calculation is now available in [ff-nll-closure.md](ff-nll-closure.md): the \(k=0\) cubic-logarithm contacts cancel, leaving only \(-8\zeta_2\sigma\); the full \(k=1\) residue vanishes; and \(k\ge2\) is regular. Thus these conditional physical contacts do not affect the maximal-length NLL target.

## Physical scope

The known GKP dispersion and pentagon data make (1)–(12) explicit. The Born terminals were directly calculated. The NLO scalar CDD coefficient is constrained by an independent two-loop observable within a stated ansatz; the all-coupling scalar CDD ansatz supplies no additional information at this accuracy. The fermion/gluon delta terminals and the exclusion of mixed-sheet twist-two effective states remain linked assumptions of the proposed finite-coupling FF transition. A direct one-loop terminal computation, or an independent uniqueness theorem with sheet and growth conditions, would upgrade this conditional insertion into independently established complete physical NLL input.

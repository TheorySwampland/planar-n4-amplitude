# Triangle projection

Date: 2026-11-15. The two algebraic leading-singularity kernels required by the collinear source have been calculated. This is a prefactor calculation, not a three-loop form-factor evaluation or an all-loop proof.

## Result

With \(w=1-u-v\), \(s=1-u\), \(z=\tau/(1+\tau)\), and

\[
\Delta(z)=\sqrt{\lambda(zv,(1-z)w,1)}>0,
\qquad r=(1+\tau)\Delta(z),
\]

the projected kernels, after removing the common dotted insertion vector, are

\[
\boxed{
K_{S_1}(\tau)=-\frac1{\tau ws},\qquad
K_{S_2}(\tau)=\frac{\tau(1-v)-u-v}{\tau vwr}.
}
\]

They multiply the two scalar triangle coefficient functions \(f_{s,1}^{(L)}\) and \(f_{s,2}^{(L)}\) directly. No extra factor \(-2\) should be supplied when using the two-loop WXF coefficient functions. In the periodic paper's one-loop convention, that factor is already part of \(f_{s,i}^{(1)}=-2F^{3\mathrm m}\).

## Normalization

The [NMHV supplement](source/arxiv-2605.28955v2/supplement.tex), equation labelled `eq:supp-R1234`, defines \(S_1=R_{12,34}\) by the mean of two cut solutions, multiplied by \(\sqrt{u_1u_3}/r_2\). This is the same expression for the reduced-triangle coefficient \(c^{3\mathrm m}\) in Bianchi–Brandhuber–Panerai–Travaglini, [arXiv:1812.10468v2, section 4.2.2](https://arxiv.org/html/1812.10468v2#S4.SS2.SSS2), equations labelled `c3mnew` and `c3msol` in its source. The latter is the spinor expression used in [arXiv:2610.30633v1, equation (B.9)](https://arxiv.org/html/2610.30633v1#A2.SS1).

Thus \(S_1=c_1^{3\mathrm m}\), and \(S_2=c_2^{3\mathrm m}\), on a common square-root branch and supertwistor convention. The bare leading singularities have no coupling normalization. Matching perturbative coefficient functions still requires the coupling and prefactor conventions used by the data. The separate rational-boundary sign issue recorded in the parent source note is not resolved by this triangle identification.

## Derivation

The exact regulated twistors and fermions are those in `qbar-collinear-prefactor.wl`. For a region vertex \(i\), reconstruct the matrices from

\[
X_i(\lambda_{i-1},\lambda_i)=(\mu_{i-1},\mu_i),\qquad
\Theta_i(\lambda_{i-1},\lambda_i)=(\chi_{i-1},\chi_i).
\]

For channel \(i=1,2\), set \(K_h=hI-(X_{i+4}-X_{i+2})\). A null spinor is \(\lambda_h=(-K_{h,12},K_{h,11})\) on \(\det K_h=0\). If

\[
(\Theta_{i+2}-\Theta_{i+4})\lambda_h=A(h)\alpha+B(h)\beta,
\]

three \(\beta\) integrations and the remaining fermionic pullback \(\beta^1=\alpha^1\) turn the degree-four numerator into \(B(h)^3[A(h)+B(h)]\alpha^1\). The resulting rational function of \(h\) is summed over both roots of \(\det K_h=0\) before taking the transverse residue.

This sum is performed in the quadratic quotient ring. Reduce the numerator and invert the denominator modulo \(q(h)=h^2-Th+U\), obtaining \(c_0+c_1h\). Its two-root sum is \(2c_0+Tc_1\). This avoids introducing a square root inside every spinor bracket and keeps the cut-solution cancellation exact.

The calculation gives the following residues before restoring the inverse discriminant:

\[
\lim_{\epsilon\to0}\epsilon^2\operatorname{Tr}_h C_1(h)
=-\frac1{\tau w},\qquad
\lim_{\epsilon\to0}\epsilon^2\operatorname{Tr}_h C_2(h)
=\frac{\tau(1-v)-u-v}{\tau(1+\tau)vw}.
\]

The discriminants tend to \(s\) and \(r/(1+\tau)\), respectively, yielding the boxed kernels. Both complete two-root coefficients have at most an \(\epsilon^{-2}\) pole. A stronger transverse pole does not survive the summed prefactor.

The same kernels follow from the periodic paper's displayed projected integrand, equation (B.31): its degenerate-triangle term is \(+2\operatorname{Li}_2(s)/(wsz(1-z))\), while its nondegenerate-triangle term carries \(-2[(1+u)z-(1-w)]/[vwz(1-z)\Delta]\). Dividing out the one-loop scalar coefficient \(-2F^{3\mathrm m}\) and converting \(dz=d\tau/(1+\tau)^2\) gives exactly the boxed expressions. This comparison fixes the scalar-kernel convention; it does not repeat the complete two-loop remainder check.

## Endpoint

The bare endpoint residues are

\[
\begin{array}{c|cc}
&\tau\to0&\tau\to\infty\\\hline
\tau K_{S_1}&-1/(ws)&-1/(ws)\\
\tau K_{S_2}&-1/(vw)&+1/(vw).
\end{array}
\]

These must be combined with the rational-sector kernels and scalar coefficient endpoint expansions before deciding convergence. For the nonlinear BDS conversion, finiteness of the summed prefactors shows that \((R_4-R_3)\) gives no extra fixed-\(\tau\) residue if it tends to zero there. It does not prove that the term may be removed before the longitudinal integration; endpoint-uniformity remains a separate issue.

## Reproduction

```text
WolframKernel -script research/antipodal-amplitude-duality/work/qbar-triangle.wl
```

The script runs in about eight seconds in the current environment and prints the two residues, the kernels, and `Difference from published collinear integrand: {0, 0}`. It writes `qbar-triangle-result.wl`, including the exact finite-\(\epsilon\) two-root traces, for subsequent endpoint analysis. It does not modify any source data or any other agent's working files.

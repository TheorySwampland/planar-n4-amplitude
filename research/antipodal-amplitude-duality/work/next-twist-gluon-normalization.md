# Gluon attachment normalization

The Born \(Ff\bar f\bar F\) channel, with \(f\) a small-sheet fermion, has the fully normalized localized density and Fourier seed

\[
\boxed{\rho_{Ff}^{(0)}(r)=2(r-i/2)^2\rho_F(r),\qquad
D_F(A)=-\frac12(A\partial_A+1)^2P_F(A)
=\frac{4A[(A^2+1)\log A-(A^2-1)]}{(A^2-1)^3}.}
\tag{1}
\]

Here \(\rho_F=-\pi^2\operatorname{sech}^2\pi r\), \(P_F=-2A\log A/(A^2-1)\), and \(A=e^{2\sigma}\). In particular, \(D_F(1)=1/3\). This is derived from the physical creation factor, small-sheet measure, matrix contraction, and closed contour. No aggregate one-loop form-factor coefficient is used to determine its normalization. It is conditional on the same factorized terminal transition used in the finite-coupling FFOPE representation.

## Collapsed creation factor

Use the ordered state

\[
F(r),\quad f^A(t_1),\quad\bar f_B(t_2),\quad\bar F(s).
\]

The finite-coupling FF transition in section 4.2 of [arXiv:2112.10569v2](https://arxiv.org/abs/2112.10569v2) factorizes into the gluon and fermion terminal transitions. Their delta functions identify \(s=r\) and \(t_1=t_2=t\). Appendix E gives the creation matrix factor

\[
\Pi_{0|f\bar f}(t_1,t_2)=\frac{i}{t_1-t_2+2i},
\]

which is \(1/2\) after localization. The singlet contraction gives \(\delta_A^A=4\), and the four distinguishable species have symmetry factor one. Gluons do not change this matrix factor.

Work in the original fermion convention of [arXiv:1402.3307v1](https://arxiv.org/abs/1402.3307v1), also used by the FFOPE terminal formulas:

\[
\mu_f(t)=-1+O(g^2),\qquad
P_{f|\bar f}(t|t)=1+O(g^2),\qquad
F_{f^A\bar f_B}(t_1,t_2)
=\delta^A_B\frac{2\pi}{\mu_f(t_1)}\delta(t_1-t_2).
\tag{2}
\]

The small-small prefactors and measure are given in appendix C of that source. The pure fermion creation phase is \(i/(t_1-t_2+2i)\), as in appendix E of the later FFOPE paper and the ancillary notebook of its Born predecessor. The missing \(i\) in the Born paper's displayed creation formula is already documented in [born-lla-transform.md](born-lla-transform.md); using that misprint would make this channel incorrectly imaginary.

Dividing the full four-particle integrand by the parent gluon-pair density, the small-pair part is therefore

\[
4\times\frac12\times\frac{\mu_f(t)}{P_{f|\bar f}(t|t)}\,
\frac1{P_{F|f}(r|t)P_{F|\bar f}(r|t)P_{f|\bar F}(t|r)P_{\bar f|\bar F}(t|r)}.
\tag{3}
\]

The inverse pentagon factors follow from the usual factorized creation convention. In particular, section 3.4 of [Belitsky, arXiv:1410.2534v2](https://arxiv.org/abs/1410.2534v2) explicitly gives gluon–fermion creation as \(1/P_{g|\Psi}\), and uses the original one-particle measures of arXiv:1402.3307.

## Mixed-block convention

The convenient all-species formulas of appendix A.2 of [arXiv:1508.02987v2](https://arxiv.org/abs/1508.02987v2) use a different fermion normalization. Their measure \(\mu_f\sim i g^{1/4}/\sqrt t\) must not be substituted into (3) while retaining the old terminal transition. Nevertheless, their complete four-mixed-pentagon block can be used, because its convention factors cancel exactly.

At Born order let \(K=(r^2+1/4)^{1/4}\) and \(\delta=r-t\). The four new-convention factors are

\[
\begin{aligned}
P_{F|f}(r|t)&=-\frac{\sqrt g(\delta+i/2)}{tK},&
P_{F|\bar f}(r|t)&=\frac K{\sqrt g},\\
P_{f|\bar F}(t|r)&=\frac K{\sqrt g},&
P_{\bar f|\bar F}(t|r)&=-\frac{\sqrt g(\delta-i/2)}{tK}.
\end{aligned}
\tag{4}
\]

Reflection and the conjugation identity in that source fix the displayed pairing and eliminate branch ambiguity in the product. Its value is

\[
\prod_{\mathrm{mixed}}P=\frac{(r-t)^2+1/4}{t^2}.
\tag{5}
\]

To verify that (5) is also the original-convention block, use the explicit comparison with Belitsky in appendix A.1 of arXiv:1508.02987:

\[
\left(\frac{P_{F|f}^{\rm new}}{P_{F|f}^{\rm old}}\right)^2
=-\frac{\sqrt{x^+x^-}}g,\qquad
\left(\frac{P_{F|\bar f}^{\rm new}}{P_{F|\bar f}^{\rm old}}\right)^2
=-\frac g{\sqrt{x^+x^-}}.
\tag{6}
\]

These factors are independent of the fermion sheet, so analytic continuation to the small sheet does not change them. The four mixed transitions group into reflected pairs. Their total ratio is the product of the two squared ratios in (6), namely one. No choice of an individual square root changes that result. Thus the neutral four-mixed block is the same in the two conventions, while the single fermion measure and the fermion–antifermion block are not.

Combining (2), (3), and (5), the exact normalized Born attachment integral is

\[
\boxed{\rho_{Ff}^{(0)}(r)
=\rho_F(r)\oint_{\mathcal C_{\rm small}}\frac{dt}{2\pi}
\left[-\frac{2t^2}{(r-t)^2+1/4}\right].}
\tag{7}
\]

The factor \(-2\) is fixed separately by the flavor trace, matrix part, and old small-fermion measure. It is not part of a normalization-stripped residue ansatz.

## Closed contour and infinity

Section 7 of arXiv:1402.3307v1, around the equation labeled `Wpsipsi`, explicitly specifies \(\mathcal C_{\rm small}\) as a **counterclockwise half-moon contour in the lower half-plane**. Its top segment runs from positive to negative rapidity just below the small-sheet cut; the lower semicircle returns from negative to positive rapidity. The finite-coupling cut is excluded before the weak-coupling limit is taken. This is a closed contour, not a real-line integral awaiting an independently chosen closure.

For real \(r\), its Born integrand encloses just \(t_0=r-i/2\). Consequently

\[
\oint_{\mathcal C_{\rm small}}\frac{dt}{2\pi}
\frac{t^2}{(r-t)^2+1/4}
=i\operatorname*{Res}_{t=r-i/2}\frac{t^2}{(r-t)^2+1/4}
=-(r-i/2)^2.
\tag{8}
\]

There is no free infinity contact to append to (8). At large \(t\), the rational integrand equals \(1+2r/t+O(t^{-2})\), so the arc cannot be discarded: the line and arc individually have nonvanishing, even divergent, large-radius terms. For any finite radius containing the lower pole, their sum is exactly (8). Integrating a polynomial around this closed contour gives zero. The physical infinity prescription therefore fixes the cancellation rather than adding an independent finite part. The small-sheet analytic continuation, not an arbitrary straight-line regularization, is essential to this conclusion.

## Fourier seed and evolution

Equation (8) gives the first equality in (1). Since multiplication by \(r\) corresponds to \(D/(2i)\), with \(D=A\partial_A\),

\[
2(r-i/2)^2\longleftrightarrow-\tfrac12(D+1)^2,
\]

which proves the rational-logarithmic seed in (1). A second exact relation is

\[
\boxed{D_F(A)=\frac4A P_2(A),}
\tag{9}
\]

where \(P_2\) is the independently normalized charge-two bound-pair seed from [bound-pair-leading-log.md](bound-pair-leading-log.md). One can verify (9) by shifting the rapidity in the seed integral: the factor \((r-i/2)^2\) cancels the crossed gluon double pole, and the shifted density becomes \(4\rho_2\). Equation (9) is only a relation of zeroth moments. The two channels have different one-loop energies and cannot be merged at positive energy moment.

The small pair carries no one-loop anomalous energy or Born momentum, so the highest-log contribution is

\[
\mathcal C_{Ff,k}(A)=\mathcal J_{3/2}^{\,k}D_F(A),\qquad
\left.\mathcal W_3^{(k+1)}\right|_{Ff\bar f\bar F,T^4\tau^k}
=T^4\frac{(-4\tau)^k}{k!}\mathcal C_{Ff,k}(A).
\tag{10}
\]

The contour fixes the asymmetry of the seed under \(A\mapsto1/A\); it is consistent with the asymmetry of the chosen OPE tessellation. No parity averaging of (8) is permitted.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/next-twist-gluon-normalization.py
```

The script certifies the mixed-block cancellation, residue, differential seed, and bound-pair seed relation. It also compares finite-radius closed-contour quadrature with the residue and checks the final Fourier seed directly. Source hashes are recorded in the JSON certificate; the newly pinned Belitsky source has its own provenance record.

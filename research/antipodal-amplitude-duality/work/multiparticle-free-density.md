# Four-scalar Born density

The first genuine four-scalar FFOPE sector has a normalized, Gamma-free Born density. After the three Watson-related structures and the \(1/4!\) symmetry factor are included, one integral representative is

\[
\boxed{
\rho_{4,\mathrm{eff}}(\boldsymbol u)
=\frac{18\pi^6 N(\boldsymbol u)\,d_{13}d_{24}
\sinh(\pi d_{13})\sinh(\pi d_{24})}
{\displaystyle\prod_{i=1}^4\cosh^2(\pi u_i)
\prod_{ij\in\mathcal E}(d_{ij}^2+1)(d_{ij}^2+4)},
\quad
\mathcal E=\{12,23,34,14\},\quad d_{ij}=u_i-u_j.
}
\tag{1}
\]

Its contribution is

\[
\mathcal W_{3,\phi^4}
=g^8e^{-4\tau}\int_{\mathbb R^4}
\prod_{i=1}^4\frac{du_i}{2\pi}\,
e^{2i\sigma\sum_i u_i}\rho_{4,\mathrm{eff}}(\boldsymbol u)
+O(g^{10}e^{-4\tau}).
\tag{2}
\]

The contour is the inherited perturbative scalar contour. The rational denominator in (1) has only the four edges of a cycle, rather than all six pair differences. The crossed differences \(d_{13},d_{24}\) occur in the numerator and thermal factors. This result supplies an actual multiparticle seed for further coordinate analysis; it does not itself prove its MPL representation or any all-twist resummation.

## Primary input

The four-scalar FF ansatz, its matrix part, and the fully contracted creation matrix part are given in section 4.1 and appendix E of [arXiv:2112.10569v2](https://arxiv.org/abs/2112.10569v2). The local source is [paperIII.tex](source/arxiv-2112.10569v2/paperIII.tex), with labels fourscalars2, 4scalarM, W4scalar, and the contraction following the paragraph “For four scalars”.

The coupling normalization of a general creation pentagon follows from [arXiv:1508.02987v2](https://arxiv.org/abs/1508.02987v2), equations labelled Pfactorization and the comparison following Psf in [Second-paper-v4.tex](source/arxiv-1508.02987v2/Second-paper-v4.tex). The scalar pentagon and Born measure in the older normalization are those of [arXiv:1306.2058v2](https://arxiv.org/abs/1306.2058v2).

These are inputs of the published factorized multiparticle representation. The derivation below does not turn that representation into an independently established physical transition.

## Creation normalization

Let \(P_{ij}\) denote the scalar one-particle pentagon in the normalization used by the form-factor paper:

\[
P_{ij}^{(0)}
=\frac{\Gamma(id_{ij})}
{g^2\Gamma(\tfrac12+iu_i)\Gamma(\tfrac12-iu_j)}.
\tag{3}
\]

The all-helicity pentagon convention uses \(P_{\rm new}=gP_{\rm old}\). The pole relation \(i\,\mathrm{Res}\,P=1/\mu\) consequently gives \(\mu_{\rm new}=\mu_{\rm old}/g\). Scalar rapidity states differ by a factor \(\sqrt g\), so converting a vacuum-to-\(N\)-scalar creation amplitude back to the old state normalization supplies \(g^{-N/2}\), in addition to the \(g^{-N(N-1)/2}\) from the inverse two-body pentagons. Its coupling prefactor is therefore

\[
g^{-N^2/2}\prod_{i<j}P_{ij}^{-1}.
\tag{4}
\]

Equation (4) concerns coupling normalization; the accompanying rational matrix part retains its specified ordering and phase convention. The two-particle matrix part in appendix E has a different displayed sign from the complete two-particle creation amplitude in the older source. This phase convention should not be changed by transplanting that matrix part alone. For the four-scalar matrix part used below, the convention is fixed directly by its displayed three tensor coefficients and their contraction.

At \(N=4\), the creation dynamical factor is \(g^{-8}\prod_{i<j}P_{ij}^{-1}\), which begins at \(g^4\). The four measures begin at \(g^8\), while the four-scalar terminal starts at \(g^{-4}\). Thus the complete sector begins at \(g^8\), as in (2). Using \(1/(g^2P)\) separately for all six pairs would give the wrong coupling order.

## Matrix contraction

The creation tensor is

\[
\Theta=\theta_1\delta_{12}\delta_{34}
+\theta_2\delta_{13}\delta_{24}
+\theta_3\delta_{14}\delta_{23}.
\]

The unpermuted terminal tensor is

\[
\Pi=\pi_1\delta_{14}\delta_{23}
+\pi_2\delta_{13}\delta_{24}
+\pi_3\delta_{12}\delta_{34},
\]

with \(\theta_i,\pi_i\) exactly as specified in the primary source. For six scalar flavours, the Gram matrix of the three pairings has diagonal entries \(36\) and off-diagonal entries \(6\). Direct contraction gives

\[
\boxed{\Theta\cdot\Pi
=\frac{9N(\boldsymbol u)}
{\displaystyle\prod_{i<j}(d_{ij}+i)(d_{ij}+2i)}.}
\tag{5}
\]

The polynomial, with cyclic indices modulo four, is

\[
\begin{aligned}
N=\sum_{j=1}^4\bigl(
&2u_j^2u_{j+1}^2-7u_j^2u_{j+1}u_{j+2}
+3u_ju_{j+1}^2u_{j+2}-7u_ju_{j+1}u_{j+2}^2\\
&+\tfrac72u_j^2u_{j+2}^2+4u_j^2
+\tfrac{11}{2}u_ju_{j+1}u_{j+2}u_{j+3}
+14u_ju_{j+1}-18u_ju_{j+2}+16
\bigr).
\end{aligned}
\tag{6}
\]

It is translation invariant and has the dihedral symmetry of the four-cycle. A shorter relative-coordinate expression uses
\[
x=d_{13},\qquad y=d_{24},\qquad
z=\tfrac12(u_1+u_3-u_2-u_4):
\]
\[
\boxed{
16N=7x^4+18x^2y^2+7y^4
-56z^2(x^2+y^2)+176(x^2+y^2)
+112z^4-448z^2+1024.
}
\tag{7}
\]

The script derives (5) from the individual \(\theta_i,\pi_i\), rather than merely importing the contracted polynomial. Translation invariance allows the exact calculation to use \(u_4=0\) without losing a variable difference.

## Gamma cancellation

At Born order the two-scalar FF transition satisfies

\[
F_{ij}^{(0)}
=-\frac{4P_{ij}^{(0)}}{(d_{ij}-i)(d_{ij}-2i)}.
\tag{8}
\]

The first four-scalar dynamical structure is

\[
F_4=\frac{F_{12}F_{23}F_{34}F_{14}}{F_{31}F_{42}}.
\]

Multiplying it by the creation dynamical factor cancels four pentagons and gives

\[
g^{-8}\!\prod_{i<j}P_{ij}^{-1}\,F_4
=\frac{16g^{-8}}{P_{13}P_{31}P_{24}P_{42}}
\frac{(d_{31}-i)(d_{31}-2i)(d_{42}-i)(d_{42}-2i)}
{\prod_{ij\in\mathcal E}(d_{ij}-i)(d_{ij}-2i)}.
\tag{9}
\]

The Gamma reflection identities give

\[
\frac1{P_{ij}^{(0)}P_{ji}^{(0)}}
=\frac{\pi g^4\,d_{ij}\sinh(\pi d_{ij})}
{\cosh(\pi u_i)\cosh(\pi u_j)}.
\tag{10}
\]

The numerator factors in (9) are precisely
\((d_{13}+i)(d_{13}+2i)(d_{24}+i)(d_{24}+2i)\). They cancel the two diagonal factors in (5). On each remaining cycle edge, the plus and minus factors multiply to \((d_{ij}^2+1)(d_{ij}^2+4)\).

Finally insert the four measures \(\mu_\phi^{(0)}(u_i)=\pi g^2/\cosh(\pi u_i)\). Before the symmetry factor and the other two terminal structures, the overall coefficient is \(144\pi^6g^8\) multiplying the fraction in (1) without its \(18\pi^6\). Appendix E shows that the other two Watson-related structures give the same integrated contribution after their dynamical factors are included. Their factor of three and \(1/4!\) multiply \(144\) by \(1/8\), producing the coefficient \(18\) in (1).

This is an integral representative. A manifestly permutation-invariant representative can instead be obtained by averaging (1) over the three inequivalent four-cycles. No pointwise identification of two differently routed Watson structures is needed.

## Thermal form

Put \(t_i=\tanh(\pi u_i)\). The identity
\[
\sinh(\pi d_{ij})=\cosh(\pi u_i)\cosh(\pi u_j)(t_i-t_j)
\]
rewrites the normalized density as

\[
\boxed{
\rho_{4,\mathrm{eff}}
=18\pi^4\left[\prod_{i=1}^4\operatorname{sech}(\pi u_i)\right]
\frac{N\,d_{13}d_{24}
[\pi t_1-\pi t_3][\pi t_2-\pi t_4]}
{\prod_{ij\in\mathcal E}(d_{ij}^2+1)(d_{ij}^2+4)}.
}
\tag{11}
\]

Thus all special functions beyond elementary hyperbolic factors have disappeared. The numerator is a polynomial in relative rapidities multiplied by two thermal differences. The remaining relative denominators have the integer rates one and two on a genuine cycle. This supplies a precise coordinate-integral problem; replacing the cycle by independent one-particle kernels would discard its coupled relative dependence.

## Lowest-pole normalization

For \(\sigma<0\), close all four contours below and write \(u_i=-i/2+\delta_i\). At the nearest pole,
\[
N=64+O(\delta),\qquad
\prod_{\mathcal E}(d_{ij}^2+1)(d_{ij}^2+4)=256+O(\delta^2).
\]
The leading singular part of (1) is
\[
\frac{18}{4}\,
\frac{(\delta_1-\delta_3)^2(\delta_2-\delta_4)^2}
{\delta_1^2\delta_2^2\delta_3^2\delta_4^2}.
\]
Its fourfold residue is \(18\), since the relevant numerator coefficient is \((-2)(-2)=4\). The Fourier factor at this pole is \(e^{4\sigma}\); no extra \(\sigma\) power can appear because the numerator already has exactly the degree required for the four residues. Each lower contour with measure \(du/(2\pi)\) contributes \(-i\), and \((-i)^4=1\). Consequently
\[
\mathcal W_{3,\phi^4}=g^8e^{-4\tau}
\left[18e^{4\sigma}+O(e^{6\sigma}\,\mathrm{poly}(\sigma))\right]+O(g^{10}),
\]
matching the independent explicit expansion in the source. The coefficient \(18\) was not used to choose the creation normalization.

## Coupling-count consequence

For \(N=2n\) scalars, the alternating numerator/denominator terminal structure has a net \(N/2\) two-particle FF factors, hence coupling \(g^{-N}\). Combining it with the creation power \(g^{N(N-2)/2}\) and \(N\) measures gives
\[
g^{N(N-2)/2}\,g^{2N}\,g^{-N}=g^{N^2/2}=g^{2n^2}.
\]
Thus a generic \(2n\)-scalar sector first contributes at loop \(n^2\), within that factorized representation. This is only a coupling count; matrix parts beyond four scalars and their normalization are not constructed here.

## Reproduction

Run the script with uv run research/antipodal-amplitude-duality/work/multiparticle-free-density.py from the repository root.

[multiparticle-free-density.json](multiparticle-free-density.json) retains the full numerator, exact tensor contraction, rational cancellation, normalization, and nearest-pole certificate. The calculation does not infer higher-dimensional MPL closure from the absence of Gamma functions.

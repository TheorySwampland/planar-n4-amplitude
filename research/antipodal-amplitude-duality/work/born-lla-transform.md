# Born OPE moment and relative-pole cancellation

The three Born form-factor species can be combined into one scalar relative-rapidity cycle at every power of the one-loop Hamiltonian. The fermion and gluon terms are precisely minus the residues of the scalar density at its two fixed relative poles, with matching energies. This gives a useful all-moment identity for the proposed leading-logarithm comparison with BFKL.

The identity does not yet intertwine the full form-factor moments with BFKL moments. Moving thermal poles remain, and their energy singularities make a statewise residue identification insufficient. In particular, the Gamma function in the bare scalar terminal transition cannot be used to generate a conformal-spin tower by itself: it cancels against the pentagon creation amplitude before the actual OPE is integrated.

## Normalized Born density

Use the Born ingredients and highest-log moment formula of [Sever–Tumanov–Wilhelm, arXiv:2105.13367v2, equations (54), (56)–(58), and (62)](https://arxiv.org/html/2105.13367v2#S4). Rapidity variables are \(r,s\); the coupling is \(g^2=\lambda/(16\pi^2)\). The six real scalar flavors and their symmetry factor \(1/2\) are included below.

There is a phase inconsistency in the displayed fermion creation formula: the versioned TeX prints \(1/(r-s+2i)\), while its ancillary notebook uses \(i/(r-s+2i)\). The latter agrees with the matrix part in [FFOPE III, equation (115)](https://arxiv.org/html/2112.10569v2#A5.SS1). The formulas below use the ancillary convention. The source discrepancy is retained explicitly rather than silently choosing a phase.

The scalar Gamma ratios cancel exactly:

\[
P_{\phi\bar\phi}(0|r,s)F_{\phi\bar\phi}(r,s)
=-\frac{24}{g^2[(r-s)^2+1][(r-s)^2+4]}.
\tag{1}
\]

After including the measures and stripping \(g^2\), the scalar density for \(dr\,ds/(2\pi)^2\) is

\[
\rho_\phi(r,s)=
-\frac{12\pi^2}{\cosh\pi r\cosh\pi s\,[(r-s)^2+1][(r-s)^2+4]}.
\tag{2}
\]

The delta functions localize the two other species at equal rapidities. Their densities for \(dq/(2\pi)\) are

\[
\rho_\psi(q)=2\pi^2\operatorname{csch}^2(\pi q),
\qquad
\rho_F(q)=-\pi^2\operatorname{sech}^2(\pi q).
\tag{3}
\]

For the fermion zeroth moment the physical contour passes above the origin. Its Fourier integral equals the Hadamard finite part \(-4\sigma\coth(2\sigma)\) plus the contact term \(+4\sigma\). This follows directly from \((q+i0)^{-2}=\operatorname{Pf}(q^{-2})+i\pi\delta'(q)\). The prescription will disappear from all positive Hamiltonian moments below.

## Moment

Set

\[
q=\frac{r+s}{2},\qquad d=r-s,\qquad
E_a(r)=2[\psi(a+ir)+\psi(a-ir)-2\psi(1)].
\]

The Fourier factor is \(e^{4iq\sigma}\), the Jacobian has absolute value one, and (2) becomes

\[
\rho_\phi(q,d)=
-\frac{24\pi^2}{(d^2+1)(d^2+4)[\cosh(2\pi q)+\cosh(\pi d)]}.
\tag{4}
\]

Write

\[
H(q,d)=E_{1/2}(q+d/2)+E_{1/2}(q-d/2),
\qquad H_\psi(q)=2E_1(q),\quad H_F(q)=2E_{3/2}(q).
\]

Define the normalized moment

\[
\begin{aligned}
B_k(\sigma)={}&\int\frac{dq\,dd}{(2\pi)^2}
e^{4iq\sigma}\rho_\phi(q,d)\left(\frac{H(q,d)}4\right)^k\\
&+\int\frac{dq}{2\pi}e^{4iq\sigma}
\left[\rho_\psi(q)\left(\frac{H_\psi(q)}4\right)^k
+\rho_F(q)\left(\frac{H_F(q)}4\right)^k\right].
\end{aligned}
\tag{5}
\]

The Born OPE formula gives the coefficient of \(g^{2(k+1)}\tau^k e^{-2\tau}\) as \((-4)^kB_k/k!\). Since \(v\sim e^{-2\tau}\), the corresponding ordinary \((\log v)^k\) coefficient is \(2^kB_k/k!\). At \(k\ge1\), the fixed OPE-to-remainder conversion does not change this highest collinear logarithm.

Near zero momentum,

\[
H_\psi(q)=8\zeta_3q^2+O(q^4).
\]

Thus \(\rho_\psi H_\psi^k\) is regular at \(q=0\) for every \(k\ge1\). The contact term in the fermion zeroth moment does not affect the leading-log comparison beginning at two loops. This parallels the cancellation of the zero-spin BFKL \(1/\nu^2\) pole after one or more insertions of its leading eigenvalue.

## Fixed relative pole

The two fixed poles of (4) in the upper half-plane give

\[
i\operatorname{Res}_{d=i}\rho_\phi(q,d)=-\rho_\psi(q),
\qquad
i\operatorname{Res}_{d=2i}\rho_\phi(q,d)=-\rho_F(q).
\tag{6}
\]

Their energies agree with the localized species. More generally, for every integer \(j\ge0\),

\[
H(q,ij)=2E_{(j+1)/2}(q).
\tag{7}
\]

To prove (7), set \(a=(j+1)/2\). The two lower digamma arguments are \(a-j\pm iq\). Shifting them to \(a\pm iq\) produces the rational sum

\[
\sum_{n=1}^j\left[\frac1{a-n+iq}+\frac1{a-n-iq}\right].
\]

Terms \(n\) and \(j+1-n\) cancel because their real shifts are opposite. The possible central term has zero real shift and also vanishes. This proves (7) as a meromorphic identity, including the two cases \(H(q,i)=H_\psi(q)\), \(H(q,2i)=H_F(q)\).

Since \(H\) is analytic at these fixed poles for generic \(q\), equations (6)–(7) imply for **every** integer \(k\ge0\),

\[
i\operatorname{Res}_{d=i}\rho_\phi H^k=-\rho_\psi H_\psi^k,
\qquad
i\operatorname{Res}_{d=2i}\rho_\phi H^k=-\rho_F H_F^k.
\tag{8}
\]

This is stronger than cancellation in a finite list of loop coefficients.

Let \(\gamma_i,\gamma_{2i}\) be small counterclockwise circles around the fixed poles, excluding every other pole, and define the relative cycle \(\mathcal C(q)=\mathbb R-\gamma_i-\gamma_{2i}\). For generic real \(q\), (5) can therefore be written as the single-species expression

\[
B_k(\sigma)=\int\frac{dq}{2\pi}e^{4iq\sigma}
\int_{\mathcal C(q)}\frac{dd}{2\pi}
\rho_\phi(q,d)\left(\frac{H(q,d)}4\right)^k.
\tag{9}
\]

The coincident point \(q=0,d=i\) is understood with the inherited fermion prescription; its contribution is regular for the positive moments of interest. Equation (9) is a residue-cycle identity. It is not permission to shift the whole relative contour straight upward: additional moving poles lie at \(d=\pm2q+i(2n+1)\).

## Relation to the BFKL energy

For nonnegative integer conformal spin \(m\), use

\[
E_B(m,q)=\psi(1+m/2+iq)+\psi(1+m/2-iq)-2\psi(1)
-\frac{m}{2(q^2+m^2/4)}.
\]

Equation (7) gives

\[
\frac14H(q,i(m+1))
=E_B(m,q)+\frac{m}{2(q^2+m^2/4)}.
\tag{10}
\]

For \(m=0\), the correction is zero and \(H_\psi/4=E_B(0,q)\). For \(m\ge1\), averaging adjacent relative shifts exactly removes the correction:

\[
\boxed{E_B(m,q)=\frac{H(q,i(m+1))+H(q,i(m-1))}{8}.}
\tag{11}
\]

The recurrence \(\psi(z+1)-\psi(z)=1/z\) proves (11). It does not prove the needed relation between arbitrary powers: the power of the average includes mixed terms between the two shifted energies. The form-factor cycle (9) has to generate these terms through a genuine integral transform, rather than a statewise replacement of one energy by another.

The [moving-pole analysis](moving-pole-energy.md) makes the next obstruction explicit. At each moving pole the scalar Hamiltonian itself has a simple pole, so residues of \(\rho_\phi H^k\) depend on higher Taylor coefficients of \(H\) and \(\rho_\phi\), not just a finite regular-part eigenvalue raised to the \(k\)-th power. Those derivative terms must be incorporated in an intertwiner.

## Target still missing

Let \(u=1/(1+e^{2\sigma})\), \(b=1-u\), and let \(\mathcal I[E_B^k]\) be the real-line Fourier–Mellin moment with the conventions of [bfkl-real-line-kernel.md](bfkl-real-line-kernel.md). The proposed leading-log sector of the antipodal relation reduces, with the boundary-cut and restriction assumptions stated in the main exploration, to

\[
2ub\,\mathcal S_{k+1}(B_k)
=\operatorname{rev}\,\mathcal S_{k+1}(\mathcal I[E_B^k]),
\qquad k\ge1.
\tag{12}
\]

Here the symbol extracts the highest iterated length of the moment coefficient; rational prefactors remain outside it. The moment densities, relative cycle, and energy relations above are independent physical inputs for attempting (12). They do not establish (12) at every \(k\), and they do not address subleading logarithms or the full two-variable all-loop proposition.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/born-lla-transform.py
```

The script proves the Gamma cancellation, exact density residues, general recurrence-pair cancellation, and the two fixed-pole energy identities. [born-lla-transform.json](born-lla-transform.json) stores the formulas and source hashes. The versioned primary TeX, ancillary notebook, and OPE predictions are retained in [source/arxiv-2105.13367v2](source/arxiv-2105.13367v2); they are read as data, not executed. The downloaded TeX remains unchanged, including its displayed fermion-phase discrepancy.

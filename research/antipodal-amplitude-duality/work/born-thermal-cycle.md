# Ordered thermal cycle for Born moments

The complete positive Born moments admit an exact ordered double-thermal-residue representation. It retains every density and energy derivative, including the resonant relative-pole bands. The only additional term is the lowest gluon residue, whose iterated length is at most one and hence does not affect the maximal length \(k+1\) for \(k\ge1\).

This gives a concrete harmonic-sum representation of the physical moments. It does not replace the separate leading-log sewing proof by a statewise BFKL eigenvalue identification. The independent [pinch counterterm](born-pinch-counterterm.md) resolves the endpoint term of that sewing.

## Exact residue sum

Use the normalized physical densities and moments \(B_k\) in [born-lla-transform.md](born-lla-transform.md), with the physical fermion contour above zero. For \(\sigma>0\), put \(A=e^{2\sigma}>1\), \(\ell=\log A\), and

\[
P(d)=(d^2+1)(d^2+4).
\]

At the upper scalar thermal poles introduce

\[
r=i(m+\tfrac12)-ia,\qquad
s=i(n+\tfrac12)-ic,\qquad m,n\ge0.
\]

The normalized one-body energy has the exact local series

\[
f_N(a):=\frac14E_{1/2}(i(N+\tfrac12)-ia)
=-\frac1{2a}+\sum_{j=1}^{N}\frac1{j-a}
-\sum_{r\ge1}\zeta_{2r+1}a^{2r}.
\tag{1}
\]

It is meromorphic in \(a\), with the displayed series convergent near zero. The complete moment is

\[
\begin{aligned}
B_k(\sigma)={}&-12\sum_{m,n\ge0}(-1)^{m+n}A^{-m-n-1}
\operatorname{Res}_{c=0}\operatorname{Res}_{a=0}
\frac{\pi^2e^{(a+c)\ell}[f_m(a)+f_n(c)]^k}
{P(i(m-n-a+c))\sin\pi a\sin\pi c}\\
&-A^{-1}(2\ell+k).
\end{aligned}
\tag{2}
\]

The \(a\) residue is taken first, so its local chamber is \(|a|\ll|c|\). In particular, the bands \(|m-n|=1,2\) are not omitted or evaluated by substituting zero in the rational denominator. They are ordered higher residues. The last line is the entire lowest gluon pole, with the normalization of the physical moment.

Equation (2) also reproduces the zeroth moment on \(\sigma>0\) when its specified fermion contact is retained. The application to the antipodal leading-log sector is \(k\ge1\).

## Sequential contour derivation

First close the \(r\) contour upward, with \(s\) real. Besides the thermal poles \(r=i(m+1/2)\), there are two fixed relative poles \(r=s+i\) and \(r=s+2i\). The exact density residues and energy identities give their contributions as minus the fermion and gluon spectral integrands, respectively, but on mean-rapidity lines

\[
q=s+i/2,\qquad q=s+i.
\]

The fermion line can be returned to its physical contour just above the origin without crossing a pole: its next thermal/energy pole is at \(q=i\). For \(k\ge1\), its integrand is regular at zero. This cancels the physical fermion contribution exactly.

Returning the gluon line from \(\mathbb R+i\) to \(\mathbb R\) crosses exactly \(q=i/2\). Its density and energy near \(q=i/2+z\) are

\[
\rho_F=z^{-2}+O(1),\qquad
\frac{H_F}{4}=1+iz+O(z^2).
\]

Therefore the contour difference is

\[
i\operatorname{Res}_{q=i/2}
e^{4iq\sigma}\rho_F\left(\frac{H_F}{4}\right)^k
=-A^{-1}(2\ell+k),
\tag{3}
\]

which is the last line of (2). No derivative of the regular energy has been dropped in obtaining (3).

The remaining terms are the \(r\)-thermal residues. Close their \(s\) contours upward. Every remaining pole is at \(s=i(n+1/2)\): the relative denominators now collide with those thermal poles on the exceptional bands. Taking the residues in their original order gives precisely the nested chamber in (2).

The signs and normalization can be followed directly. Each Fourier closure supplies \(i\); each change from a rapidity to \(a\) or \(c\) supplies \(-i\) in the residue Jacobian. These cancel in pairs. The two hyperbolic factors become \((-1)^m\sin\pi a\) and \((-1)^n\sin\pi c\), leaving the displayed \(-12(-1)^{m+n}\) coefficient.

At fixed \(k\), the contour manipulations are justified for \(\sigma>0\) by closing on horizontal lines whose imaginary parts are integers, away from the half-integer thermal poles. The Fourier factor supplies exponential damping, the hyperbolic measure decays in the horizontal direction, and the digamma energies grow only logarithmically away from their poles. After the residues are taken, all local coefficients are finite polynomials in harmonic numbers and \(\ell\), with rational functions of the integer difference \(m-n\); the exceptional bands are handled as higher residues rather than small denominators. Their growth is at most polynomial-logarithmic for fixed \(k\), whereas \(A^{-m-n-1}\) decays geometrically. This gives absolute convergence of the resulting double series on every compact subset of \(A>1\).

For positive moments, rapidity reflection gives the \(\sigma<0\) answer from \(\sigma>0\), and the original absolutely convergent rapidity integrals supply the regular limit at \(\sigma=0\). These statements are coefficientwise; they do not assert uniform convergence of an unbounded moment-generating series.

## Resonant band and moving pole

The [local harmonic-kernel calculation](moving-pole-harmonic-kernel.md) supplies two useful explanations of the chamber prescription.

At a generic mixed-sign collision, the two moving relative-pole residues coalesce inside the same relative contour. Their sum is analytic in the outer rapidity. Thus the apparent outer pole of one moving family is not a physical BFKL state by itself. Closing both physical rapidities instead gives the same-sign lattice in (2).

At \(m-n=j\in\{1,2\}\), the rational kernel has

\[
\frac1{P(i(j-a+c))}=\frac{q_j}{c-a}+\text{analytic},
\qquad q_1=-\frac16,\quad q_2=\frac1{12}.
\]

For meromorphic \(F\), the difference between the two nested chambers is

\[
\operatorname{Res}_{c}\operatorname{Res}_{a}\frac{F(a,c)}{c-a}
-\operatorname{Res}_{a}\operatorname{Res}_{c}\frac{F(a,c)}{c-a}
=\operatorname{Res}_{t}F(t,t).
\tag{4}
\]

With the complete thermal density and energy, the right side reproduces the localized fermion or gluon residue at every moment. The lowest gluon mode missing from the positive thermal band is exactly (3). Hence replacing the exceptional bands by a symmetric or ordinary product residue would change the physical cycle.

## Generating residue without lost derivatives

For a single moving pole write the normalized pair energy and density as

\[
e(\epsilon)=\frac{i}{\epsilon}+h(\epsilon),\qquad
\rho(\epsilon)=\frac{\widehat\rho(\epsilon)}\epsilon,
\]

with \(h,\widehat\rho\) analytic at zero. Set \(\varphi(\epsilon)=i+\epsilon h(\epsilon)\). The ordinary formal generating series of local moments is

\[
\sum_{k\ge0}t^k\operatorname{Res}(\rho e^k)
=\frac{\widehat\rho(\epsilon_t)}{1-t\varphi'(\epsilon_t)},
\qquad \epsilon_t=t\varphi(\epsilon_t).
\tag{5}
\]

Indeed, summing the resolvent gives \(\widehat\rho(\epsilon)/(\epsilon-t\varphi(\epsilon))\), whose nearby pole is \(\epsilon_t\). Equation (5) is formal Lagrange inversion, including its residue Jacobian. Replacing it by a power of the finite energy part would discard that Jacobian and the pole displacement.

The exponential series equivalently has the exact coefficient rule

\[
\operatorname{Res}\bigl(\rho e^{te}\bigr)
=\left.\sum_{j\ge0}\frac{(it)^j}{(j!)^2}
\partial_\epsilon^j\bigl[\widehat\rho(\epsilon)e^{t h(\epsilon)}\bigr]
\right|_{\epsilon=0}.
\tag{6}
\]

This Bessel differential operator retains all density derivatives and all analytic energy coefficients. At each power of \(t\), only finitely many terms contribute. Its more explicit harmonic-number, Bell-polynomial, and universal-zeta forms are recorded in the local harmonic-kernel note. They can be applied directly inside (2), with its ordered exceptional-band prescription.

## Check and use

[born-thermal-cycle.py](born-thermal-cycle.py) implements the ordered residue rule, retaining the density \(\zeta_2\) terms that can appear on the exceptional bands. It checks the first six powers of \(A^{-1}\) against the independently fixed zeroth Born seed and first Hamiltonian moment. The resonant zeta terms cancel in the complete coefficients. This is a normalization and chamber check of the new transform, not another independent amplitude-duality test. The proof of (2) is the sequential contour argument above, not an extrapolation from those finite coefficients.

```sh
uv run research/antipodal-amplitude-duality/work/born-thermal-cycle.py
```

The coefficient records and conventions are in [born-thermal-cycle.json](born-thermal-cycle.json). This representation is useful for harmonic-sum or word-recursion comparisons beyond the local moving-pole approximation. A direct statewise replacement by a BFKL eigenvalue remains unjustified; the completed leading-log sewing instead uses the one-body evolution, the full rational sewing, and the pinch counterterm.

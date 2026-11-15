# Harmonic kernel of the moving pole

The moving-pole calculation has a rational harmonic-number form after resolving the joint thermal lattice. All local energy and density derivatives can be retained in two one-variable residue generators. Their zeta dependence is a universal differential dressing, and their rational part starts from a Bessel block. Generic mixed-sign thermal collisions cancel between the two moving-pole families. On the exceptional same-sign bands, changing the iterated-residue chamber gives exactly the localized fermion or gluon moment.

These are all-moment local identities. They do not yet establish a globally summed Born-to-BFKL transform or justify replacing the physical relative cycle by an arbitrary residue chamber. The definitions of the Born density, energy, and cycle are those in [born-lla-transform.md](born-lla-transform.md); the preceding local expansion is [moving-pole-energy.md](moving-pole-energy.md).

## One-variable energy

At the moving relative pole \(d=2q+i(2n+1)+\epsilon\), put

\[
w=2iq=-p+\eta,\qquad z=\frac{i\epsilon}{2},
\qquad a=z,\quad b=\eta+z,
\]

where \(n,p\) are nonnegative integers. The two scalar rapidities approach opposite thermal half-planes. Define

\[
f_N(a)=\psi(N+1-a)-\psi(1)-\frac\pi2\cot(\pi a),
\qquad N\ge0.
\]

Reflection of the two digamma pairs gives exactly

\[
\frac H4=f_n(a)+f_{n+p}(b).
\tag{1}
\]

The complete expansion is especially simple:

\[
\boxed{
f_N(a)=-\frac1{2a}+\sum_{j=1}^N\frac1{j-a}
-\sum_{r\ge1}\zeta_{2r+1}a^{2r}.}
\tag{2}
\]

Indeed, digamma recurrence supplies the finite rational sum. At \(N=0\), the Taylor series of \(\psi(1-a)-\psi(1)\) cancels every even zeta in \(-\pi\cot(\pi a)/2\), leaving precisely the last series in (2). This is a convergent local identity for \(|a|<1\), or a formal Laurent identity. The coefficient of \(a^j\) in its rational analytic part is \(H_N^{(j+1)}\), so no infinite harmonic sum is hidden in one fixed mode.

The normalized thermal density has the factor

\[
\frac{\pi^2}{\sin\pi a\sin\pi b},
\]

while its remaining rational denominator is \(P(i(M-a-b))\), with

\[
P(d)=(d^2+1)(d^2+4),\qquad M=2n+p+1.
\]

The Fourier factor is \(A^{-p}e^{(b-a)\ell}\), where \(A=e^{2\sigma}\) and \(\ell=\log A\). Overall mode signs and contour orientation remain those inherited from the original two-form; the identities below concern its local residue kernel.

## Residue generator

Define the exact formal exponential-moment generator

\[
\mathfrak F_N(t,s)=\operatorname{Res}_{a=0}
\frac{\pi}{\sin\pi a}\exp[sa+t f_N(a)].
\tag{3}
\]

Every coefficient of \(t\) requires only finitely many Laurent coefficients. Define also its rational harmonic part

\[
\mathfrak F_N^0(t,s)=\operatorname{Res}_{a=0}
\frac1a\exp\left[sa+t\left(-\frac1{2a}+\sum_{j=1}^N\frac1{j-a}\right)\right].
\tag{4}
\]

Let \(Y_j\) be the complete exponential Bell polynomial, normalized by
\(\exp(\sum_{r\ge1}g_r a^r/r!)=\sum_jY_j(g_1,\ldots,g_j)a^j/j!\). Then

\[
\boxed{
\mathfrak F_N^0(t,s)=e^{tH_N}
\sum_{j\ge0}\frac{(-t/2)^j}{(j!)^2}
Y_j\bigl(s+tH_N^{(2)},2!tH_N^{(3)},\ldots,j!tH_N^{(j+1)}\bigr).}
\tag{5}
\]

For example,

\[
\mathfrak F_N^0=1+t(H_N-s/2)
+t^2\left(\frac{H_N^2-H_N^{(2)}}2-\frac{sH_N}2+\frac{s^2}{16}\right)+O(t^3).
\]

At \(N=0\), (5) becomes the formal Bessel series

\[
\mathfrak F_0^0(t,s)=J_0(\sqrt{2ts})
=\sum_{j\ge0}\frac{(-ts/2)^j}{(j!)^2}.
\tag{6}
\]

The full generator is not obtained by simply retaining the finite part of the energy. Its exact zeta dressing is

\[
\boxed{
\mathfrak F_N=
\frac{\pi\partial_s}{\sin(\pi\partial_s)}
\exp\left[-t\sum_{r\ge1}\zeta_{2r+1}\partial_s^{2r}\right]
\mathfrak F_N^0.}
\tag{7}
\]

Multiplication by \(a^j\) inside the residue equals \(\partial_s^j\). Equations (2) and \(\pi a/\sin\pi a=1+\zeta_2a^2+7\zeta_4a^4/4+\cdots\) therefore prove (7). At fixed \(t^k\), the undressed coefficient is a polynomial in \(s\) of degree at most \(k\), so only finitely many derivatives contribute. For instance, the full order-\(t^2\) coefficient adds \(\zeta_2/8\) to the expression above. At order \(t^3\), the dressing adds \(\zeta_2(H_N/8-s/48)-\zeta_3/8\).

Assigning weight \(j\) to \(H_N^{(j)}\), weight one to \(s\), and the usual weights to zetas makes the coefficient of \(t^k\) homogeneous of formal weight \(k\). This isolates positive-weight constants locally. It does not by itself prove that discarding them commutes with the infinite mode sums or the physical contour prescription; a global maximal-symbol projection must respect the corresponding filtration.

For \(M>2\), the rational density derivatives can also be kept in a compact form:

\[
\frac1{P(i(M-a-b))}
=\frac1{12}\int_0^1x^{M-3-a-b}(1-x)^3(1+x)\,dx.
\tag{8}
\]

This follows by partial fractions into the four poles \(M-a-b=\pm1,\pm2\). The generic mixed-sign joint residue generator consequently factors as

\[
\frac1{12}\int_0^1x^{M-3}(1-x)^3(1+x)
\mathfrak F_n(t,-\ell-\log x)
\mathfrak F_{n+p}(t,\ell-\log x)\,dx.
\tag{9}
\]

Unlike a substitution \(H\mapsto h_0\), (9) retains every rational-density derivative through the beta kernel and every thermal/energy derivative through (3). Its first coefficient is proportional to \(H_n+H_{n+p}+\log x\); the two Fourier derivatives cancel. Thus this one generic mixed-sign chamber cannot alone explain the full moment's tangential logarithms.

## Mixed-sign cancellation

The apparent outer pole \(q=ip/2\) in the plus-family residue with index \(n\) coincides with the minus-family residue of index \(n+p\). Their relative poles meet at

\[
d=i(2n+p+1).
\]

When this point is not a pole of \(P(d)\), choose a fixed small relative contour enclosing both moving poles and no others. For every fixed moment order, the integrand is meromorphic inside that contour and holomorphic in \(q\) on the contour itself. Its contour integral is therefore holomorphic through the collision. The sum of the two moving-pole residues has no principal part in the outer variable.

This proves an all-moment cancellation of the generic mixed-sign thermal collisions. It explains why the even-spin, doubled-frequency expression of a single moving residue is not by itself a physical spectral obstruction. A global conversion still has to account for the fixed-pole collisions and the contours at infinity; the cancellation does not assign those prescriptions.

The surviving same-sign thermal points can be labeled by two nonnegative integers \(n,h\), with scalar rapidities

\[
r=i(n+1/2)-ia,\qquad s'=i(h+1/2)-ic.
\]

Their local data are

\[
H/4=f_n(a)+f_h(c),\qquad
e^{2i(r+s')\sigma}=A^{-n-h-1}e^{(a+c)\ell},
\]

\[
\rho_\phi=-12(-1)^{n+h}
\frac{\pi^2}{P(i(n-h-a+c))\sin\pi a\sin\pi c}.
\tag{10}
\]

For \(|n-h|\ne1,2\), the rational factor is regular at \(a=c=0\). Equation (10) is a finite harmonic-number residue kernel for each Fourier coefficient. At the exceptional bands, its chamber dependence is essential.

## Exceptional band

For \(n=h+j\), \(j=1,2\),

\[
\frac1{P(i(j-a+c))}=\frac{q_j}{c-a}+\text{analytic},
\qquad q_1=-\frac16,\quad q_2=\frac1{12}.
\tag{11}
\]

For any meromorphic local \(F(a,c)\) with poles only on the coordinate axes, the exact chamber commutator is

\[
\boxed{
\operatorname{Res}_c\operatorname{Res}_a\frac{F(a,c)}{c-a}
-\operatorname{Res}_a\operatorname{Res}_c\frac{F(a,c)}{c-a}
=\operatorname{Res}_{z=0}F(z,z).}
\tag{12}
\]

The first term expands \(|a|<|c|\), the second \(|c|<|a|\). For a Laurent monomial \(a^rc^s\), their difference is one exactly when \(r+s=-1\), and zero otherwise; this proves (12) coefficientwise. It remains valid at every fixed exponential-moment order.

Substituting the thermal and energy factors of (10), the chamber difference is a one-variable residue with energy \(f_{h+j}(z)+f_h(z)\). At

\[
q=i\left(h+\frac{j+1}{2}\right)-iz,
\]

digamma reflection and recurrence give

\[
f_{h+j}(z)+f_h(z)=\frac12E_{(j+1)/2}(q).
\tag{13}
\]

Multiplication by the physical mode factor in (10) gives respectively

\[
-12(-1)^j q_j\frac{\pi^2}{\sin^2\pi z}
=\begin{cases}
-2\pi^2\csc^2\pi z=\rho_\psi(q),&j=1,\\
-\pi^2\csc^2\pi z=\rho_F(q),&j=2.
\end{cases}
\tag{14}
\]

The Fourier factors also agree. Hence the localized species' higher thermal poles are exactly the all-moment differences between the exceptional-band residue chambers, including every derivative. This is not a replacement by powers of a regular-part eigenvalue.

The physical relative cycle subtracts the positive fixed poles \(d=i,2i\); it therefore selects a specific chamber change. The negative bands have the opposite oriented commutator. A symmetric sum of both signs would erase the correction, so the chamber prescription must remain tied to the actual cycle rather than chosen after summation.

The \(j=2\) band covers gluon poles starting at \(q=3i/2\). The missing lowest pole \(q=i/2\) can be treated exactly. With \(q=i/2+\delta\),

\[
\rho_F=\delta^{-2}+O(1),\qquad H_F/4=1+i\delta+O(\delta^2).
\]

Therefore for every \(k\ge0\),

\[
i\operatorname{Res}_{q=i/2}
e^{4iq\sigma}\rho_F(H_F/4)^k
=-A^{-1}(2\log A+k).
\tag{15}
\]

Its iterated length is at most one, so it does not affect the length-\(k+1\) leading-log comparison for \(k\ge1\). The fermion zero mode is regular after a positive energy insertion, as already established in the Born moment calculation.

## Check and scope

[moving-pole-harmonic-kernel.py](moving-pole-harmonic-kernel.py) verifies the rational/Bell generator and universal dressing through four formal orders with symbolic harmonic numbers, the exact beta identity, chamber coefficient rule, species-density factors, and lowest gluon pole. The all-order identities follow from the displayed residue, reflection, and coefficient arguments; finite checks exercise their implementation. [moving-pole-harmonic-kernel.json](moving-pole-harmonic-kernel.json) retains the formulas and local coefficient polynomials.

```sh
uv run research/antipodal-amplitude-duality/work/moving-pole-harmonic-kernel.py
```

The resulting harmonic kernel and chamber rule are inputs for a global contour or harmonic-sum intertwiner. Summing the full physical cycle, controlling exceptional collisions uniformly, and identifying the maximal-symbol result with the proved BFKL word series remain additional steps. No all-loop antipodal equality is asserted here.

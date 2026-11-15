# Moving-pole energy in the Born source

The moving poles of the Born scalar source do not give a plain power of one adjoint-BFKL eigenvalue. Their local energy has a simple pole, and higher moments therefore involve derivatives of both the density and energy. There is nevertheless an exact weighted integration-by-parts identity that removes the reflection cotangent from the first moment. This supplies a concrete local operator for a possible contour intertwiner, without asserting that the full physical contours have been identified.

## Definition

Use the scalar density and one-loop pair energy from the Born form-factor construction in [arXiv:2105.13367v2, equations (54), (56)–(58), and (62)](https://arxiv.org/html/2105.13367v2#S4). After cancellation of the pentagon and terminal gamma factors, set

\[
r=q+\frac d2,\qquad s=q-\frac d2,\qquad
P(d)=(d^2+1)(d^2+4),
\]

\[
\rho(q,d)=-\frac{24\pi^2}{P(d)[\cosh(2\pi q)+\cosh(\pi d)]},
\]

\[
H(q,d)=E_{1/2}(r)+E_{1/2}(s),\qquad
E_s(r)=2[\psi(s+ir)+\psi(s-ir)-2\psi(1)].
\]

The overall \(g^2\) and the Fourier factor \(e^{4iq\sigma}\) are stripped. Work at generic \(q\ne0\) away from intersections with \(d=\pm i,\pm2i\). The two upper-half-plane families are \(d=\pm2q+i(2k+1)\), \(k\ge0\). The minus family follows from the plus family by \(q\mapsto-q\).

## Laurent expansion

Choose

\[
d_0=2q+i(2k+1),\qquad d=d_0+\epsilon,\qquad z=\frac{i\epsilon}{2}.
\]

Then the four digamma arguments are \(-k+2iq+z\), \(k+1-2iq-z\), \(k+1-z\), and \(-k+z\). Therefore

\[
H(q,d_0+\epsilon)=\frac{4i}{\epsilon}+h_0+\sum_{j\ge1}h_j\epsilon^j,
\tag{1}
\]

with

\[
h_0=2[\psi(-k+2iq)+\psi(k+1-2iq)+2\psi(k+1)-4\psi(1)].
\tag{2}
\]

Writing \(H_k^{(p)}=\sum_{a=1}^ka^{-p}\), the complete analytic coefficients are

\[
h_j=2\left(\frac i2\right)^j
\left\{
\frac{\psi^{(j)}(-k+2iq)+(-1)^j\psi^{(j)}(k+1-2iq)}{j!}
+2H_k^{(j+1)}+[(-1)^{j+1}-1]\zeta_{j+1}
\right\}.
\tag{3}
\]

For example,

\[
h_1=i[\psi^{(1)}(-k+2iq)-\psi^{(1)}(k+1-2iq)+2H_k^{(2)}].
\]

Equation (3) follows by adding the series of \(\psi(-k+z)\) and \(\psi(k+1-z)\); the pole is \(-1/z\), their constant term is \(2\psi(k+1)\), and their coefficient of \(z^j\) is \(2H_k^{(j+1)}+[(-1)^{j+1}-1]\zeta_{j+1}\). Thus this is an all-order local expansion, not a fit to a few residues.

The density residue is

\[
R:=\operatorname{Res}_{d=d_0}\rho
=\frac{24\pi}{P(d_0)\sinh(2\pi q)}.
\tag{4}
\]

If \(\rho=R/\epsilon+r_0+r_1\epsilon+\cdots\), put \(A=P'(d_0)/P(d_0)\). Its next coefficient is

\[
r_0=-R\left(A+\frac\pi2\coth(2\pi q)\right).
\tag{5}
\]

## Relation to a BFKL eigenvalue

Use the usual leading adjoint eigenvalue

\[
\mathcal E(n,\nu)=
\psi(1+n/2+i\nu)+\psi(1+n/2-i\nu)-2\psi(1)
-\frac{n}{2(\nu^2+n^2/4)},\qquad n\ge0,
\]

with the rational term set to zero at \(n=0\). Digamma recurrence gives the exact rewriting

\[
h_0=2\mathcal E(2k,2q)+4H_k
+\frac{2k}{4q^2+k^2}
-2\sum_{j=-k}^{k}\frac1{j+2iq}.
\tag{6}
\]

The extra rational term in (6) is zero at \(k=0\). This does expose the BFKL digamma structure, but with **even spin and doubled rapidity**, accompanied by finite shifts. Meanwhile the original Fourier weight is \(e^{4iq\sigma}=z_{m R}^{2iq}\) when the real Regge coordinate is \(z_{m R}=e^{2\sigma}\). Its Mellin frequency is \(q\), not \(2q\). Thus (6) is not a statewise identification of a moving scalar pole with a physical BFKL mode at the same Fourier frequency.

The full weighted residue is more relevant than \(h_0\) alone, because (1) contains a pole. It can simplify further, as follows.

## Weighted integration by parts

Use \(\psi(z)+\psi(1-z)=2\psi(1-z)-\pi\cot(\pi z)\). The identity

\[
H=V-4i\,\partial_\epsilon\log\rho
\tag{7}
\]

holds exactly near the pole, where

\[
V=4\left[
\psi(k+1-2iq-i\epsilon/2)+\psi(k+1-i\epsilon/2)
-2\psi(1)-i\frac{P'(d_0+\epsilon)}{P(d_0+\epsilon)}
\right].
\tag{8}
\]

To verify (7), note that the remaining trigonometric term is

\[
-2\pi[\cot(2\pi iq+\pi z)+\cot(\pi z)].
\]

The cotangent sum is \(2i\sinh(2\pi q+\pi\epsilon)/[\cosh(2\pi q)-\cosh(2\pi q+\pi\epsilon)]\), exactly the logarithmic derivative of the hyperbolic part of \(\rho\) with the factor in (7).

The residue of a total derivative vanishes. Consequently, for any meromorphic local test function \(f\),

\[
\boxed{
\operatorname{Res}(\rho Hf)
=\operatorname{Res}\left[\rho(Vf+4i\partial_\epsilon f)\right].
}
\tag{9}
\]

In particular,

\[
\frac{\operatorname{Res}(\rho H)}{R}
=4\left[\psi(k+1-2iq)+\psi(k+1)-2\psi(1)
-i\frac{P'(d_0)}{P(d_0)}\right].
\tag{10}
\]

The \(\coth(2\pi q)\) term in the bare energy finite part cancels against the density derivative. This is a useful simplification for a contour-based leading-log transform.

Equation (9) must not be iterated by treating \(H\) as the differential operator \(V+4i\partial_\epsilon\) on the constant function. Already at the second moment,

\[
\operatorname{Res}(\rho H^2)
=\operatorname{Res}\left[\rho(VH+4iH')\right],
\]

and \(H'\) is not \(V'\). Additional derivative terms remain. This is the local correction a genuine intertwining calculation must account for.

## All-moment coefficient rule

Let \(\widehat\rho=\epsilon\rho\) and \(\widehat H=H-4i/\epsilon\), both analytic at zero. For any integer \(\ell\ge0\),

\[
\boxed{
\operatorname{Res}(\rho H^\ell)
=[\epsilon^\ell]\widehat\rho(\epsilon)
[4i+\epsilon\widehat H(\epsilon)]^\ell.
}
\tag{11}
\]

For the first two nontrivial moments this yields

\[
\operatorname{Res}(\rho H)=Rh_0+4ir_0,
\]

\[
\operatorname{Res}(\rho H^2)
=R(h_0^2+8ih_1)+8ir_0h_0-16r_1.
\]

Thus a residue at each loop can be obtained from finitely many explicit Laurent coefficients, but there is no justified replacement by \(R h_0^\ell\). These derivative terms can contribute at the same transcendental order; no maximal-symbol argument discarding them has been supplied.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/moving-pole-energy.py
```

The script verifies the elementary hyperbolic identity, the universal coefficient-extraction rule through the first moments, and the recurrence form at generic high-precision sample points. [moving-pole-energy.json](moving-pole-energy.json) records the formulas and scope. The general statements follow from the displayed reflection, recurrence, and residue identities; finite samples are not used as their proof. The transformation of the complete physical contour into the BFKL Fourier–Mellin contour remains open.

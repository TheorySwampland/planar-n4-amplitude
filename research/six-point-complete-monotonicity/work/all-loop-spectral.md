# Normalized spectral route

Research date: 2026-11-15. Unitarity does not by itself make the proposed mixed spectral density positive. The exact BDS-like cut contains a compulsory subtraction and relative phase; generic cuts are off-diagonal overlaps; and the relevant boundary cut cannot be a nondegenerate forward six-particle norm configuration. There is also an exact closure obstruction: powers of the physical one-loop CM coefficient generate a negative four-loop mixed density. These statements constrain an all-loop spectral proof but do not refute positivity of the actual four-loop density or the amplitude conjecture. The new derivations await independent review.

## Density and cut orientation

Use the original loop-signed functions

\[
f_L=(-1)^L\mathcal E^{(L)},\qquad
\mathcal E(-z)=1+\sum_{L\ge1}z^Lf_L,
\qquad \log\mathcal E(-z)=\sum_{L\ge1}z^Lh_L.
\]

The finite normalization is always

\[
\mathcal E(a)=\exp[R_6(a)-\kappa(a)Y],\qquad
\kappa=\gamma_K/8,
\]

with the specified conventional remainder and no additional coupling-dependent factor.

For a fixed transverse pair, write

\[
J^{(L)}_{ij}(t)=[x^iy^j]f_L(1-x,1-y,1-t).
\]

The [four-loop reduction](four-loop-bulk/coefficient-density.md) proves a once-subtracted dispersion relation and

\[
c^{(4)}_{ijk}=\int_0^1r^{k-1}\mathcal W^{(4)}_{ij}(r)\,dr,
\quad
\mathcal W^{(4)}_{ij}(r)=\frac{\operatorname{Disc}_tJ^{(4)}_{ij}(1/r)}{2\pi i}.
\tag{1}
\]

The same notation can be used at other fixed loops if their analyticity and subtraction hypotheses have been established; they are not assumed as an all-loop theorem here. Since $w=1-t$, the upper lip in $t$ corresponds to the lower lip in $w$. Define

\[
\rho(z;u,v,r)=\frac{
\mathcal E(u,v,1-1/r-i0;-z)
-\mathcal E(u,v,1-1/r+i0;-z)}{2\pi i}.
\]

Whenever the projected analytic continuation is regular in $u,v$ near one,

\[
\boxed{
\mathcal W^{(L)}_{ij}(r)
=\left.\frac{(-1)^{i+j}}{i!j!}
\partial_u^i\partial_v^j[z^L]\rho(z;u,v,r)\right|_{u=v=1}.
}
\tag{2}
\]

Thus the proposed sign concerns signed transverse derivatives of a particular analytically continued, normalized discontinuity. It is stronger than a sign of an unprojected physical-channel absorptive part.

## Exact normalized cut

At fixed infrared regulator, let $\mathcal M_\epsilon$ be the amplitude divided by its tree amplitude and choose its conventional BDS reference $\mathcal M_{\mathrm{BDS},\epsilon}$ so that the finite logarithmic difference is exactly $R_6$. Put

\[
\mathcal B_\epsilon=\mathcal M_{\mathrm{BDS},\epsilon}e^{\kappa Y},
\qquad \mathcal E_\epsilon=\mathcal M_\epsilon/\mathcal B_\epsilon.
\]

For either fixed continuation path, denote its two boundary values by $+$ and $-$. Elementary division gives the exact identity

\[
\boxed{
\operatorname{Disc}\mathcal E_\epsilon
=\frac{
\operatorname{Disc}\mathcal M_\epsilon
-\mathcal E_\epsilon^-\operatorname{Disc}\mathcal B_\epsilon}
{\mathcal B_\epsilon^+}.
}
\tag{3}
\]

Only the combined expression is taken to the finite regulator limit. A positive interpretation of the first cut term, even if available, would leave the second term and the phase of $\mathcal B_\epsilon^+$ uncontrolled. Removing the subtraction changes the target.

There is a regulator-free version in terms of the finite logarithm. Let

\[
H^\pm=\log\mathcal E^\pm(-z),\qquad
B=\frac{H^++H^-}{2},\qquad
D=\frac{H^+-H^-}{2\pi i}.
\]

Real analyticity makes $B,D$ real on the chosen real cut. The formal identities are

\[
\boxed{
\overline{\mathcal E}=e^B\cos(\pi D),\qquad
\rho=e^B\frac{\sin(\pi D)}\pi.
}
\tag{4}
\]

Here $B=\overline{R_6(-z)}-\kappa(-z)\overline Y$ and $D=\rho_{R_6(-z)}-\kappa(-z)\rho_Y$. Equivalently,

\[
\boxed{
\rho_{\mathcal E}
=e^{-\kappa\overline Y}
\left[
\cos(\pi\kappa\rho_Y)\rho_{e^{R_6}}
-\frac{\sin(\pi\kappa\rho_Y)}\pi\overline{e^{R_6}}
\right].
}
\tag{5}
\]

Although $Y$ is a sum of univariate functions, it cannot be discarded after mixed transverse projection of the amplitude: the exponential and phase factors in (5) multiply the remainder before differentiation. This differs from a mixed derivative of the logarithm, where the explicit $Y$ term is annihilated linearly.

## Coupled loop recursion

Expand $B=\sum_{r\ge1}z^rb_r$, $D=\sum_{r\ge1}z^rd_r$, $\overline{\mathcal E}=\sum_{L\ge0}z^Lc_L$, and $\rho=\sum_{L\ge1}z^L\rho_L$, with $c_0=1$ and $\rho_0=0$. Differentiating (4) gives the exact recursion

\[
\boxed{
L\rho_L=\sum_{r=1}^Lr\bigl(b_r\rho_{L-r}+d_rc_{L-r}\bigr),
}
\]

\[
\boxed{
Lc_L=\sum_{r=1}^Lr\bigl(b_rc_{L-r}-\pi^2d_r\rho_{L-r}\bigr).
}
\tag{6}
\]

The negative feedback term is compulsory. For example,

\[
\rho_1=d_1,\qquad \rho_2=d_2+b_1d_1,
\]

\[
\rho_3=d_3+b_1d_2+b_2d_1+\frac12b_1^2d_1
-\frac{\pi^2}{6}d_1^3.
\tag{7}
\]

These are full-amplitude relations, not a proposal to require CM of the connected coefficients. Even nonnegative $b_r,d_r$ would not make (6) a positive induction. [cut-algebra.py](all-loop-spectral/cut-algebra.py) verifies the finite algebra through fourth order and retains it in [cut-algebra.json](all-loop-spectral/cut-algebra.json).

## Forward-norm obstruction

The exact unitary relation for $S=I+iT$ is $T-T^\dagger=iT^\dagger T$. Its diagonal matrix element is a sum of absolute squares. An off-diagonal element is an overlap of two different cut-state vectors, whose sign is not fixed. Even a forward norm at finite coupling does not fix the sign of each perturbative interference coefficient. The primary on-shell cut formula and these distinctions are recorded in [unitarity.md](all-loop-spectral/unitarity.md).

The unitary scattering statement concerns physical coupling. The formal replacement $a=-z$ merely organizes the requested loop signs; it supplies no unitary theory at negative coupling from which positivity of the signed series could be inferred.

There is also a direct kinematic obstruction to identifying the present cut with a generic forward six-leg norm. A nondegenerate forward $3\to3$ configuration with every cyclic two- and three-particle invariant nonzero must pair opposite cyclic legs:

\[
p_4=-p_1,\qquad p_5=-p_2,\qquad p_6=-p_3.
\]

An adjacent opposite pair would set a cyclic two-particle invariant to zero; a pair separated by one leg would make a consecutive three-particle sum null. For the remaining opposite pairing, set

\[
A=(p_1+p_2)^2,\quad B=(p_2+p_3)^2,\quad
C=(p_1+p_3)^2,\quad T=A+B+C.
\]

The physical cross-ratio definitions give

\[
u=\frac{A^2}{T(2A-T)},\quad
v=\frac{B^2}{T(2B-T)},\quad
w=\frac{C^2}{(2A-T)(2B-T)},
\]

and exactly

\[
1-u-v-w=\frac{2ABC}{T(2A-T)(2B-T)},
\qquad \boxed{\Delta=0.}
\tag{8}
\]

In contrast, the spectral line has $u=v=1$, $w<0$, and $\Delta=(1-w)^2>0$. It is therefore not a nondegenerate forward-norm point. Degenerate forward limits or another physical-channel lift would need a separate regulator, continuation-path, and normalization argument. The ratio formula (3) and the transverse derivatives (2) would still remain.

## Explicit failure of density closure

Let $g(x)=\operatorname{Li}_2(1-x)+\tfrac12\log^2x$, so the exact physical one-loop coefficient is $f_1=[g(u)+g(v)+g(w)]/2$. Consider only the auxiliary formal function

\[
\mathcal E_{\mathrm{toy}}(-z)=e^{zf_1}.
\]

Every coefficient $f_1^L/L!$ is CM on the positive cube by the [one-loop theorem](one-loop.md) and product closure. This toy shares the physical first loop but is not the full amplitude.

Put $x=1-u$, $y=1-v$, $t=1-w$, and

\[
a(t)=\frac12g(1-t)
=\frac12\sum_{n\ge1}\frac{H_n}{n}t^n.
\]

Since $a(0)=0$ and $a'(0)=1/2$, transverse projection gives exactly

\[
[xy]\mathcal E_{\mathrm{toy}}(-z)
=\frac{z^2}{4}e^{za(t)},\qquad
\boxed{J_{11,\mathrm{toy}}^{(4)}(t)=\frac{a(t)^2}{8}.}
\tag{9}
\]

The first two positive-index coefficients are consequently

\[
c_{111,\mathrm{toy}}^{(4)}=0,\qquad
c_{112,\mathrm{toy}}^{(4)}=\frac1{32}.
\]

Any nonnegative moment density in (1) would imply $c_{111}\ge c_{112}$. Here the first Hausdorff difference is instead

\[
\boxed{c_{111,\mathrm{toy}}^{(4)}-c_{112,\mathrm{toy}}^{(4)}=-\frac1{32}.}
\tag{10}
\]

The negative density can also be exhibited at one exact cut point. With the upper-$t$ convention,

\[
a(2+i0)=-\frac{\pi^2}{8}+\frac{i\pi\log2}{2}.
\]

Thus at $r=1/2$,

\[
\boxed{
\mathcal W_{11,\mathrm{toy}}^{(4)}(1/2)
=\frac{\operatorname{Disc}_t a(2)^2}{16\pi i}
=-\frac{\pi^2\log2}{64}<0.
}
\tag{11}
\]

This is the same mixed transverse sector and the same dispersion normalization as (1), not a scalar-coupling moment analogy. The actual one-loop univariate density itself is positive, $\rho_t a(1/r)=-\tfrac12\log(1-r)$; its square produces the failure. Therefore the nonnegative-density condition is not closed under the product or exponential operations that preserve CM.

For the cut convention, $g(1-t)=H_{01}(t)+H_{11}(t)$, with densities $-\log r$ and $\log[r/(1-r)]$, respectively. Their sum proves the displayed one-loop density directly. At $t=2+i0$, the dilogarithm reflection identity gives $H_{01}=\pi^2/4+i\pi\log2$, while $H_{11}=-\pi^2/2$, yielding (11) without numerical evaluation.

For the actual four-loop amplitude, the Bell decomposition is

\[
f_4=h_4+h_1h_3+\frac12h_2^2+\frac12h_1^2h_2+\frac1{24}h_1^4.
\]

The last term is exactly the toy contribution above. Consequently a nonnegative actual $\mathcal W^{(4)}_{11}(1/2)$ would require the other four terms to contribute at least $\pi^2\log2/64$ there. This is a concrete compensation requirement for the full normalized density. It does not assert that the actual density fails it.

## Remaining spectral condition

The established four-loop dispersion formula reduces its bulk coefficient problem to the complete combined density. A proof that this density is nonnegative for all transverse pairs would be sufficient, but neither generic unitarity nor CM of separate perturbative factors supplies that proof. A physical cut argument must identify the exact continuation path and orientation, retain the BDS-like subtraction, and control the transverse derivatives after the loopwise interference terms have been combined.

The current exact tests suggest two concrete requirements for any such construction: it must explain the positive full density as more than an off-diagonal unitarity overlap, and at four loops it must absorb the explicit negative one-loop-power contribution (11). A lower bound for the complete normalized cut, or a sign-preserving recurrence for its combined transverse coefficients, would address these requirements. A positive norm for an unnormalized forward amplitude would not.

No all-loop spectral positivity theorem, positive cut norm for the target, or amplitude counterexample is established. The result is an exact normalized cut identity, its coupled loop recursion, a nondegenerate forward-kinematic obstruction, and an explicit failure of the proposed density cone under CM-preserving operations.

The bounded cut-algebra check was run once with `uv run --with sympy python research/six-point-complete-monotonicity/work/all-loop-spectral/cut-algebra.py`. The separate [forward-kinematic check](all-loop-spectral/forward-gram.py) and the retained primary-source provenance are linked in the unitarity note. No amplitude coefficient, transport, or density scan was recomputed for these results.

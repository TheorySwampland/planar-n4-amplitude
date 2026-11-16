# Two-particle descendant block

The ordinary hexagon hypergeometric block is valid for any irreducible global \(SL(2)_\tau\) exchange **with the hexagon boundary action**; its derivation does not depend on that representation being realized by one particle. The published Born FFOPE statement that states organize into \(SL(2)_\tau\) multiplets does not, by itself, establish this boundary action for the wrapped terminal. Therefore the different scalar and fermion attachment coefficients cannot alone distinguish new-primary admixture from a different wrapped-terminal descendant overlap.

The precise missing data are the wrapped terminal's descendant matrix elements in a basis of total \(SL(2)_\tau\) irreducible representations, retaining relative rapidity and multiplicity labels. The familiar one-effective-particle hexagon resummation does not supply those data.

## Primary derivation of the hexagon block

Section 5.2, “Conformal blocks”, of [Gaiotto–Maldacena–Sever–Vieira, arXiv:1102.0062v1](https://arxiv.org/abs/1102.0062v1) first computes the action of \(SL(2)_\tau\) on the *hexagon geometry*, including a compensating conformal transformation returning its top and bottom twistors to the selected frame. In its asymmetric \((t,s)\) frame, the resulting Casimir equation is

\[
\left[e^{-2t}\partial_s^2
+2(1-e^{-2t}\partial_s)\partial_t
+(1+e^{-2t})\partial_t^2-h(h-2)\right]F(s,t)=0,
\tag{1}
\]

where the exchanged lowest weight is \(j=h/2\). Substitute

\[
F=e^{2ims}T^h\sum_{n\ge0}c_nT^{2n},\qquad T=e^{-t},\quad c_0=1.
\]

At level \(n\ge1\), equation (1) gives

\[
4n(h+n-1)c_n+(h+2n-2+2im)^2c_{n-1}=0.
\]

Thus

\[
\boxed{c_n=\frac{(-1)^n(h/2+im)_n^2}{n!(h)_n},\qquad
F=e^{2ims}T^h\,{}_2F_1(h/2+im,h/2+im;h;-T^2).}
\tag{2}
\]

The equal numerator parameters in (2) are specific to this asymmetric frame. The same source also writes the block in its symmetric frame as \(\cosh^{-h}\tau\,{}_2F_1(h/2-im,h/2+im;h;\cosh^{-2}\tau)\). These expressions must not be compared while silently identifying their different \(\tau,\sigma\) coordinates.

The Casimir argument depends on the global representation and the action on external geometry, not the particle number used to realize the representation. It can therefore be used for a two-particle *global primary* if its boundary action is the one in (1). It cannot be inferred merely from the fact that two constituent anomalous energies add.

## What representation theory fixes

Let \(|0;\alpha\rangle\) be a lowest-weight state, with \(L_0|0;\alpha\rangle=(h/2)|0;\alpha\rangle\), and put \(|n;\alpha\rangle=L_+^n|0;\alpha\rangle\). The label \(\alpha\) includes every multiplicity and spectral label left after fixing the total momentum \(2m\). The descendant norm is

\[
\langle n;\alpha|n;\alpha\rangle=n!(h)_n\langle0;\alpha|0;\alpha\rangle.
\tag{3}
\]

For a creation pentagon \(|P\rangle\) and wrapped terminal \(\langle F|\), define

\[
p_n(m,\alpha)=\langle n;\alpha|P\rangle,
\qquad f_n(m,\alpha)=\langle F|n;\alpha\rangle.
\]

The exact representation-theoretic exchange sum is then

\[
\boxed{T^h e^{2im\sigma}
\sum_{n\ge0}\frac{T^{2n}f_n(m,\alpha)p_n(m,\alpha)}{n!(h)_n}.}
\tag{4}
\]

Overall state norms have been absorbed into the leading coefficient. Representation theory fixes the denominator in (4). The hexagon boundary Ward identities fix the numerator product to \((-1)^n(h/2+im)_n^2 f_0p_0\). The FFOPE singlet, Watson, reflection, crossing, and square-limit axioms do not explicitly state that descendant Ward identity.

In particular, [arXiv:2105.13367v2](https://arxiv.org/abs/2105.13367v2), section 2, establishes the extra Born \(SL(2)_\tau\) symmetry of the flux-tube vacuum and the organization into primaries and descendants. Its terminal is nevertheless the distinct periodic propagator boundary computed in section 3. [ArXiv:2009.11297v2](https://arxiv.org/abs/2009.11297v2) makes explicit that conformal transformations act also on the periodicity map, \(P\mapsto KPK^{-1}\). To reproduce the derivation of (1) for this boundary, one must determine the action on the final wrapped-polygon geometry and its periodicity map, or derive the equivalent relations among \(f_n\).

Plain translation invariance of a free periodic propagator does not immediately settle this issue. The OPE Cartan fixes both opposite square edges, so its raising generator is conjugated relative to a coordinate translation in a frame where the periodicity is a translation. The field normalization and compensating transformation have to be retained. In particular, one cannot conclude that every global descendant has zero terminal overlap merely by differentiating \(C(x_1+q-x_2)\) with a simultaneous coordinate translation.

## Global versus individual descendant

Even if the wrapped boundary were shown to obey (1), summing one block for each twist-two pair would still not exhaust the two-effective-particle sector. Before flavor/statistics projection, the tensor product of two lowest-weight representations decomposes as

\[
D^+_{j_1}\otimes D^+_{j_2}
=\bigoplus_{\ell\ge0}D^+_{j_1+j_2+\ell}.
\tag{5}
\]

The multiplicity count follows directly from \(q^{j_1+j_2}/(1-q)^2=\sum_{\ell\ge0}q^{j_1+j_2+\ell}/(1-q)\), with the lowest-weight vectors selected by the total lowering operator.

For two twist-one constituents, \(j_1=j_2=1/2\); global primaries may therefore occur at every even twist \(h=2+2\ell\). Already at the next level, the total derivative \((L_+^{(1)}+L_+^{(2)})|0,0\rangle\) is a descendant, while

\[
h_2|1,0\rangle-h_1|0,1\rangle,
\qquad h_i=2j_i,
\tag{6}
\]

is annihilated by \(L_-^{(1)}+L_-^{(2)}\) and is a new total primary. Which such combinations survive the physical singlet/statistics projection and couple to each boundary is a matrix-element question.

The small-fermion language contains further effective primaries obtained by acting with one chirality of supersymmetry generators, in addition to the \(D_+\)-type paired descendants. Section 2 of [Córdova, arXiv:1606.00423v1](https://arxiv.org/abs/1606.00423v1) explicitly separates these two directions in its effective-particle table. Its resummation treats one large excitation and its attached string. With two large excitations, the small fermions can attach to either constituent and must be projected onto the global representations in (5), together with the additional effective-primary channels. A constituent descendant label is therefore not a global descendant label.

## Exact twist-four diagnostic

For \(h=2\), the first descendant coefficient of the imported hexagon block is

\[
c_1^{\rm hex}=-\frac12-im+\frac12m^2.
\tag{7}
\]

The normalized attachment ratios from [next-twist-normalization.md](next-twist-normalization.md), with \(m=r+s\) and \(d=r-s\), are

\[
R_F=c_1^{\rm hex},\qquad
R_\psi=-\frac12-im+\frac5{16}m^2,
\qquad
R_\phi=-\frac12-im+\frac{5m^2}{2(d^2+9)}.
\tag{8}
\]

The scalar sign retains the calibration qualification of that note. Subtracting (7) gives

\[
\boxed{\Delta_F=0,\qquad
\Delta_\psi=-\frac3{16}m^2,\qquad
\Delta_\phi=-\frac{m^2(d^2+4)}{2(d^2+9)}.}
\tag{9}
\]

If the wrapped terminal obeys the hexagon block Ward identity, (9) is exactly the normalized leading overlap of additional twist-four global-primary components, after subtracting the twist-two descendant. Equivalently, a conditional block decomposition begins as

\[
\mathcal K_a(T;m,d)=
T^2{}_2F_1(1+im,1+im;2;-T^2)
+\Delta_a(m,d)T^4{}_2F_1(2+im,2+im;4;-T^2)+O(T^6).
\tag{10}
\]

Equation (10) is a diagnostic under the stated boundary assumption, not a derivation of the full tower. Without that assumption, (9) can also reflect a different \(f_1/f_0\) in (4), or a combination of both effects. The gluon equality at the first descendant level neither proves the boundary Ward identity nor excludes new primaries at later levels.

## Required spectral lift

The scalar excess depends on \(d\), so a function of the total momentum \(m\) alone cannot encode the channel. More generally the necessary uniform kernel is a family indexed by total primary and attachment multiplicity,

\[
\mathcal K_{\alpha}(T;m,d),
\]

before the relative-rapidity integration. At Born level the one-loop energies of the attached small fermions vanish, so a fixed large-particle channel still evolves with the same large-particle Hamiltonian. This does not remove the dependence of its terminal and creation coefficients on \(d\) or the global-primary projection.

The full one-loop form factor only determines the \(d\)-integrated seed at each twist. It cannot recover the needed lift for higher energy moments. A deformation of an unintegrated density by \(\partial_d f(m,d)\), with decaying \(f\), leaves its zeroth \(d\)-integral unchanged, but generically changes the integral after multiplication by \(\gamma(r)+\gamma(s)\). Thus fitting all powers of \(T\) in the known one-loop answer would not independently reconstruct the required all-moment kernel.

The concrete remaining task is therefore to evaluate the arbitrary-small-fermion creation-matrix/terminal contraction with two large rapidities, or to obtain its global-Casimir projection and wrapped-boundary descendant Ward identity. The ordinary hexagon hypergeometric function supplies a conditional component of that answer, not a substitute for it.

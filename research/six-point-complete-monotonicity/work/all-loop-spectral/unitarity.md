# Cut overlap and forward kinematics

Research date: 2026-11-15. Ordinary unitarity does not turn the mixed cross-ratio density into a positive norm. Its off-diagonal cut is an overlap of different scattering states, and a direct nondegenerate forward six-point lift of the density's base line is impossible: forward kinematics has $\Delta=0$, while $(u,v,w)=(1,1,w<0)$ has $\Delta>0$. These are obstructions to a proposed optical-theorem proof, not to the amplitude's CM conjecture. The new kinematic derivation awaits independent review.

## Exact operator identity

Assume a unitary infrared-regulated scattering problem with a positive physical intermediate-state space. Write its scattering operator as $S=I+iT$, with wave packets used if necessary to avoid squared momentum-conservation distributions. This supplies the strongest setting for a norm argument before any regulator removal or finite subtraction. Unitarity gives

\[
\boxed{T-T^\dagger=iT^\dagger T.}
\tag{1}
\]

For incoming and outgoing states $i,f$, insertion of the complete physical intermediate-state space gives

\[
\boxed{
T_{fi}-T_{if}^*
=i\sum_n\int d\Pi_n\,T_{nf}^*T_{ni}.
}
\tag{2}
\]

The right side is the Gram kernel $Q=T^\dagger T$. Its diagonal is positive:

\[
2\operatorname{Im}T_{ii}
=Q_{ii}=\sum_n\int d\Pi_n\,|T_{ni}|^2\ge0.
\]

For $f\ne i$, the exact consequence is the Cauchy–Schwarz bound $|Q_{fi}|^2\le Q_{ff}Q_{ii}$, not a sign of $Q_{fi}$. In general the left side of (2) is not even $2i\operatorname{Im}T_{fi}$ without an additional reciprocity identification of the two matrix elements.

This distinction persists in a completely explicit unitary system. Let

\[
P=\frac12\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\qquad
S=I+(e^{i\theta}-1)P.
\]

Since $P^2=P=P^\dagger$, this $S$ is unitary. Nevertheless

\[
Q=2(1-\cos\theta)P,
\qquad Q_{12}=-(1-\cos\theta)<0
\]

when $\theta\notin2\pi\mathbb Z$. Thus no general inference from unitarity to a positive off-diagonal cut is valid.

Even the positive diagonal does not impose the required perturbative coefficient signs. Setting $\theta(a)=a+ca^2$ gives

\[
Q_{11}(a)=\frac12a^2+ca^3+
\left(\frac12c^2-\frac1{24}\right)a^4+O(a^5).
\]

The sign of its cubic coefficient is arbitrary while exact unitarity is unchanged. This is an algebraic counterexample to coefficientwise positivity from full unitarity alone; it is not a proposed Yang–Mills amplitude.

## Color-ordered sewing

The primary color-ordered sewing formula is a product of two distinct tree amplitudes, schematically

\[
i\sum_{\text{states}}\int d^D\mathrm{LIPS}(-\ell_1,\ell_2)\,
A^{\rm tree}(-\ell_1,m_1,\ldots,m_2,\ell_2)
A^{\rm tree}(-\ell_2,m_2+1,\ldots,m_1-1,\ell_1).
\tag{3}
\]

[Bern–Dixon–Dunbar–Kosower, hep-ph/9409265v1, equation (5.4)](https://arxiv.org/pdf/hep-ph/9409265v1) displays this formula for a chiral-multiplet contribution; the relevant supersymmetric multiplet determines the state sum. Their section 6 applies the same sewing to $\mathcal N=4$ six-gluon amplitudes and equation (6.1) records the MHV tree-factor decomposition. The distinction between a sewing product and a norm is independent of the multiplet.

In all-outgoing analytic conventions, crossing is already encoded in the reversed cut momenta and helicities in (3); it should not be replaced by an absolute square by inspection. Extracting a planar color coefficient and dividing by a tree amplitude also do not select a diagonal matrix element of $T^\dagger T$. A helicity-independent scalar loop ratio is useful for computation but is not thereby an inclusive positive observable.

At higher orders, physical cuts contain interference terms between different loop orders and, for more intermediate particles, different multiplicities. The norm property of the full sum therefore does not supply a coefficientwise induction for the loop-signed BDS-like amplitude. Infrared subtraction and the complex boundary values of its reference factor are additional operations, handled in the parent spectral note rather than suppressed in (3).

## Nondegenerate forward six-point geometry

Use all-outgoing massless momenta $p_1,\ldots,p_6$. Exact forward $3\to3$ scattering pairs each outgoing momentum with the negative of the corresponding incoming momentum. Assume every cyclic two-particle and three-particle invariant used in the cross ratios is nonzero.

An opposite pair at cyclic distance one makes $(p_i+p_{i+1})^2=0$. An opposite pair at distance two makes $(p_i+p_{i+1}+p_{i+2})^2=p_{i+1}^2=0$. Therefore neither is allowed under the nondegeneracy assumption. Every pair must have cyclic distance three, which forces

\[
\boxed{p_4=-p_1,\qquad p_5=-p_2,\qquad p_6=-p_3.}
\tag{4}
\]

This argument is independent of the energy-sign assignment. It covers every labeling of a nondegenerate forward configuration in a fixed planar cyclic order. Coincident momenta and other singular forward limits are outside its hypotheses.

Set

\[
A=(p_1+p_2)^2,\quad B=(p_2+p_3)^2,\quad
C=(p_1+p_3)^2,\quad T=A+B+C.
\]

The cyclic adjacent invariants are $A,B,-C,A,B,-C$. The three independent consecutive three-particle invariants are $T,2B-T,2A-T$. In exactly the task's cross-ratio convention this gives

\[
\boxed{
u=\frac{A^2}{T(2A-T)},\qquad
v=\frac{B^2}{T(2B-T)},\qquad
w=\frac{C^2}{(2A-T)(2B-T)}.
}
\tag{5}
\]

Let $D=T(2A-T)(2B-T)$, which is nonzero by assumption. Direct polynomial expansion yields

\[
D-A^2(2B-T)-B^2(2A-T)-C^2T=2ABC.
\]

Consequently

\[
1-u-v-w=\frac{2ABC}{D},\qquad
uvw=\frac{A^2B^2C^2}{D^2},
\]

and hence

\[
\boxed{\Delta=(1-u-v-w)^2-4uvw=0.}
\tag{6}
\]

In particular, $u=v=1$ in (5) implies $(A-T)^2=(B-T)^2=0$, so $A=B=T$, $C=-T$, and $w=1$ whenever the denominators are nonzero.

## Consequence for the coefficient density

The [actual fixed-pair density](../four-loop-bulk/coefficient-density.md) uses $t=1/r>1$, so its base cross-ratio line is

\[
u=v=1,\qquad w=1-1/r<0,
\qquad 0<r<1.
\]

On this line,

\[
\boxed{\Delta=(1-w)^2>0.}
\tag{7}
\]

Equations (6)–(7) exclude a direct nondegenerate forward interpretation of the density at every point of its open integration interval. The same mismatch holds in a sufficiently small real transverse neighborhood of each point. Thus the transverse derivatives generating $\mathcal W_{ij}$ do not arise by varying within an ordinary forward norm locus.

This does not exclude a carefully regulated degenerate forward limit, a different auxiliary Hilbert-space representation, or an analytically continued positive integral. Each would require a new identity controlling the limiting path, the $i0$ prescription, the BDS-like subtraction, and the independent transverse derivatives. The three cross ratios alone do not specify a Mandelstam-channel continuation; a physical cut formula would also need a Gram-compatible lift of the complete invariants and a demonstration that its discontinuity equals the specific upper-minus-lower $t$ discontinuity.

The concrete unresolved condition is therefore a positive representation of the **normalized, transversely differentiated overlap**, or a proved reorganization into such a representation. Ordinary optical-theorem positivity does not supply it, and the nondegenerate forward shortcut is kinematically excluded.

## Record

[forward-gram.py](forward-gram.py) checks the finite matching count, the cleared polynomial identity in (6), the cut discriminant (7), and the exact two-state unitary example. It was run once with `uv run --with sympy python research/six-point-complete-monotonicity/work/all-loop-spectral/forward-gram.py`; [forward-gram.json](forward-gram.json) preserves its exact results and code hash. This is a bounded symbolic check, not a physical-amplitude scan.

The original author TeX for [hep-ph/9409265v1](source/hep-ph-9409265v1-9409265.tex) was downloaded from the version-locked source endpoint on 2026-11-15. [unitarity-source.json](source/unitarity-source.json) records its original archive name, URL, byte count, and SHA-256. The author source is unedited reference material.

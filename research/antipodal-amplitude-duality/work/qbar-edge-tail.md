# Single-edge tail extraction

The two-sector form of the periodic source contains more information than an arbitrary single-edge kernel. If its cyclic sum has only the physical final entries \(d,e,f\), its \(d\)-tail is exactly

\[
G_d=B-A.
\tag{1}
\]

This is a weight-independent algebraic theorem in the stated source ansatz. The shared triangle integral cancels from (1), even before using its detailed coefficient function. At three loops the difference has 795 words and equals the independent \(d\)-tail exactly. The remaining pure-symbol gauge is zero for the computed source.

The theorem does not prove that the ansatz, the periodic equation, its endpoint prescription, or an MPL representation holds at every loop. It reduces the missing physical source-to-cut identity to a smaller, explicit integral and a separate cyclic compatibility condition.

## Algebraic theorem

Let \(W\) be a rational vector space of reduced pure symbols of any fixed weight. Its elements have constant rational coefficients; rational external prefactors are kept in \(\mathbb Q(u,v)\otimes W\). Put \(w=1-u-v\), and let \(C\) cyclically relabel \((u,v,w)\mapsto(v,w,u)\). Suppose

\[
K_0=\frac{A}{(1-u)v}+\frac{B}{(1-u)w},\qquad K_i=C^iK_0,
\qquad A,B\in W.
\tag{2}
\]

The dotted components are the established [kinematic projection](three-loop-projection.md),

\[
D_{\dot1}=v(K_0+K_2)-(u+w)K_1,\qquad
D_{\dot2}=w(K_0+K_1)-(u+v)K_2.
\tag{3}
\]

They equal a \(d,e,f\) final-entry differential,

\[
D_{\dot1}=-\frac{G_d}{u(1-u)}+\frac{G_f}{w(1-w)},\qquad
D_{\dot2}=\frac{G_d}{u(1-u)}-\frac{G_e}{v(1-v)},
\tag{4}
\]

with \(G_d,G_e,G_f\in W\), if and only if

\[
G_d=B-A,\qquad G_e=C(B-A),\qquad G_f=C^2(B-A),
\tag{5}
\]

and

\[
Q:=A+B+G_e-G_f\qquad\text{satisfies}\qquad CQ=Q.
\tag{6}
\]

These are equalities of symbol tensors with rational prefactors, not evaluations of polylogarithm functions on a special external divisor. No physical singular limit in \(u\) is taken.

For a direct proof, compare coefficients at the rational pole \(1-u=0\) in the first component. Only \(K_0\) has this pole, and its coefficient is \(A-B\). The corresponding coefficient in (4) is \(-G_d\). Cyclic versions give (5). This is formal partial-fraction coefficient extraction in \(\mathbb Q(u,v)\otimes W\); the words themselves are not specialized to \(u=1\).

Alternatively, clear the common denominator \(uvw(1-u)(1-v)(1-w)\). The exact polynomial coefficient matrix on \((A_0,B_0,A_1,B_1,A_2,B_2,G_d,G_e,G_f)\) has rank five, and its row space equals the three conditions (5) and the two independent conditions (6). [qbar-edge-tail.py](qbar-edge-tail.py) proves this row-space equality over \(\mathbb Q\).

For sufficiency, write \(Q_i=C^iQ\). After (5), the residual between (3) and (4) is exactly

\[
\begin{aligned}
\Delta D_{\dot1}&=\frac{Q_0-Q_1}{2w}+\frac{Q_2-Q_1}{2u},\\
\Delta D_{\dot2}&=\frac{Q_0-Q_2}{2v}+\frac{Q_1-Q_2}{2u}.
\end{aligned}
\tag{7}
\]

Thus (6) makes it zero. Conversely, the two distinct rational poles in (7), with constant tensor coefficients, require \(Q_0=Q_1=Q_2\).

The familiar common-edge gauge is still present. In terms of \(H_0=vwK_0\),

\[
H_0=\frac{v-w}{2(1-u)}G_d-\frac12G_e+\frac12G_f+\frac12Q.
\tag{8}
\]

A cyclic-invariant \(Q/2\) shifts all three \(H_i\) equally and drops out of the differential. The theorem fixes the gauge-invariant difference \(B-A\), not the whole raw seed \(K_0\). Allowing arbitrary kinematics-dependent tensor coefficients in \(A,B\) would invalidate the coefficient-extraction argument; their purity in (2) is essential.

Equations (5)–(6) characterize the final-entry form, not integrability by themselves. A reconstructed tensor \(G_d\otimes[d]+G_e\otimes[e]+G_f\otimes[f]\) must additionally be integrable, or must equal an independently known integrable target.

## Source-level reduction

Use the independent odd combinations \(O_1=f_{-,1}+f_{-,4}\), \(O_2=f_{-,2}-f_{-,4}\), and \(O_3=f_{-,3}+f_{-,4}\). The third even and third independent odd prefactors vanish in the chosen projection. Let \(E_i,T_i,O_i\) denote the effective coefficient functions in the full source at the desired perturbative order, including its prescribed BDS exponential where needed. With one common regulator and endpoint prescription, define

\[
\begin{aligned}
J_1&=\int E_1[-d\log\tau+2d\log(\tau+u)],\\
J_4&=\int E_4[-d\log\tau+2d\log(1+u\tau)],\\
I(X)&=\int X\,d\log\tau,\qquad
J_T=\int T_2\,d\log\frac{(x+1)(x+u)}{(vx-uw)(vx-w)}.
\end{aligned}
\]

The kinematic kernels in [qbar-source.md](qbar-source.md) and [qbar-source-assembly.md](qbar-source-assembly.md), using \(1/(vw)=1/[(1-u)v]+1/[(1-u)w]\), give

\[
\begin{aligned}
A&=J_1-I(E_2)+J_T-I(O_1)-I(O_2),\\
B&=J_4-I(E_2)-I(T_1)+J_T-I(O_2).
\end{aligned}
\tag{9}
\]

Consequently the extracted tail is

\[
\boxed{G_d=J_4-J_1-I(T_1)+I(O_1).}
\tag{10}
\]

The radical-normalized second triangle, middle even coefficient, and second odd coefficient drop out of this tail. They remain relevant to the compatibility condition (6) and to endpoint cancellation; (10) does not license dropping them from the physical regulated source.

The [relative cut construction](cut-relative-lift.md#compact-tail-correspondence) writes (10) on the rational interval \(u<t<1/u\), with \(t=(\tau+u)/(1+u\tau)\). Its left endpoint coefficient is exactly the negative of the parity-conjugate primary spurious-pole condition, including the odd function. The finite-regulator divisor calculation establishes this identification; it is not inferred from odd-symbol vanishing at two loops.

At the computed two-loop input, every odd leading symbol vanishes and \(T_1=-E_2-E_3\). Equation (10) then becomes \(G_d=J_4-J_1+I(E_2)+I(E_3)\). The derivation of (9)–(10) does not require either special simplification.

The [NMHV primary source](source/arxiv-2605.28955v2/README.md), in its leading-singularity section, explicitly conjectures that the displayed rational and triangle prefactor classes suffice at arbitrary loop order. This is a physical assumption to establish before applying (9) universally. The geometric kernel calculation itself is independent of perturbative weight.

## Amplitude-cut target

Let \(C_a^{(L)}\) be the first-entry tail of the regularly restricted amplitude remainder in the \(\hat a=\hat u/(\hat v\hat w)\) basis. The [antipodal tail criterion](differential-route.md) is \(G_d=2\operatorname{rev}C_a^{(L)}\). In the two-sector periodic-source ansatz it becomes the concrete condition

\[
2\operatorname{rev}C_a^{(L)}
=J_4^{(L)}-J_1^{(L)}-I(T_1^{(L)})+I(O_1^{(L)}),
\tag{11}
\]

plus cyclic compatibility (6), source validity, and the representation/endpoint hypotheses. This isolates the smaller physical operation that a cut or dual-form construction must identify. It does not identify that operation with an amplitude cut by definition.

The equal shifts \(E_1,E_4\mapsto E_1+X/2,E_4+X/2\), arising from a tree-proportional source correction, change (10) by

\[
\int X\,d\log\frac{1+u\tau}{\tau+u}
=\int X\,\frac{u^2-1}{(1+u\tau)(\tau+u)}\,d\tau.
\tag{12}
\]

This kernel is finite at zero and decays as \(\tau^{-2}\) at infinity. That removes the bulk endpoint logarithmic pole for this common-shift term. It does not replace the finite-regulator endpoint theorem, and higher-loop nonlinear source terms need not be common shifts.

## Three-loop specialization

The already proved full algebraic descent allows the saved physical tensors to be used directly. The new single-edge calculation gives

\[
B-A=G_d,\qquad A+B=G_f-G_e,\qquad Q=0.
\]

Every coefficient agrees with the independent pre-duality remainder tails. In particular,

\[
A=\tfrac12(-G_d-G_e+G_f),\qquad
B=\tfrac12(G_d-G_e+G_f).
\]

This is a structural refinement of the completed cyclic match, not another execution of the bulk integration. The reproducible calculation and its algebraic theorem are recorded in [qbar-edge-tail.json](qbar-edge-tail.json):

```sh
uv run research/antipodal-amplitude-duality/work/qbar-edge-tail.py
```

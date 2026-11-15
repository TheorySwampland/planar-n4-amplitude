# Supersymmetric differential route

Status: the exact finite-normalization conversion and collinear map give a concrete full-amplitude recursion, together with two explicit obstructions to a naive positivity induction. No all-loop proof or counterexample is obtained. The new deductions have not been independently reviewed.

## Source and convention

The primary source is [Caron-Huot–He, arXiv:1112.1060v2](https://arxiv.org/abs/1112.1060v2), equations (2), (3), (14), (15), (19), (20), and (69). The retained source and the explicit map derivation are recorded in [the map note](qbar-representation/map.md). The standard all-loop $\bar Q$ equation is used as a physical input; this note does not supply a new foundational derivation of it.

Use $a=g_{\rm YM}^2N_c/(8\pi^2)$ exactly as in the research problem. The coupling variable called $a$ in the source is instead

$$
\kappa(a)=\frac{\gamma_K(a)}8
=\frac a2-\frac{\zeta_2a^2}{2}+\cdots.
$$

The source writes this as $\Gamma_{\rm cusp}/4$, with $g^2=a/2$ and $\Gamma_{\rm cusp}=\gamma_K/2$. Failing to distinguish these two variables changes the higher-loop recurrence.

Write $B_{n,k}$ for the BDS-normalized N$^k$MHV superamplitude, called $R_{n,k}$ in the source. In particular, $B_{6,0}=\exp R_6$, whereas the target is

$$
\mathcal E_6=e^{-\kappa Y_6}B_{6,0}.
$$

Let $T_{7,1}=B_{7,1}^{(0)}$ denote the NMHV tree ratio. It is a Grassmann-valued sum of five-bracket R-invariants, not a positive scalar density.

## Exact finite relation

For each edge define the regulated collinear operation

$$
\mathcal I_i[H]
=\operatorname{Res}_{\epsilon=0}
\int_0^\infty(d^{2|3}\mathcal Z_7)_i\,H.
$$

Then the source equation for the MHV hexagon is

$$
\bar Q B_{6,0}
=\kappa\sum_{i=1}^6\mathcal I_i
\left[B_{7,1}-B_{6,0}T_{7,1}\right].
$$

Differentiating the specified finite normalization gives

$$
\boxed{
\bar Q\mathcal E_6
=\kappa\sum_{i=1}^6\mathcal I_i
\left[e^{-\kappa Y_6}B_{7,1}-\mathcal E_6T_{7,1}\right]
-\kappa\mathcal E_6\bar QY_6.
}
$$

This equation acts on the amplitude itself and retains its product terms. It does not require complete monotonicity of the connected logarithmic coefficients, which the three-loop analysis has already excluded.

If a heptagon BDS-like convention is chosen by $\mathcal E_{7,1}=e^{-\kappa Y_7}B_{7,1}$, the first term becomes

$$
e^{\kappa(Y_7-Y_6)}\mathcal E_{7,1}.
$$

The transition factor cannot be omitted. In particular, its collinear logarithms must be combined with those of the heptagon amplitude before the finite residue prescription is applied. Keeping $B_{7,1}$ in the boxed formula avoids any additional choice of heptagon finite normalization.

Both the subtraction inside $\mathcal I_i$ and the local term $-\kappa\mathcal E_6\bar QY_6$ are compulsory. The source's endpoint analysis explains why the two terms inside the collinear operation cancel divergences; the $\log\epsilon$ terms need only cancel after the $\tau$ integration. Splitting this prescription into separately divergent positive pieces would not preserve the identity.

## Physical loop recurrence

Define

$$
D_i^{(m)}=[a^m]
\left[e^{-\kappa Y_6}B_{7,1}-\mathcal E_6T_{7,1}\right]_i,
\qquad \kappa(a)=\sum_{r\ge1}\kappa_ra^r.
$$

For an independent cross ratio $x\in\{u,v,w\}$, choose any smooth local twistor section $Z_i(u,v,w)$. Grassmann extraction followed by contraction with $\partial_xZ_i$ projects $\bar Qf$ to $\partial_xf$ for a bosonic function. Denote this projection by $\mathcal P_x$; explicitly, for a fixed SU(4) index $A$,

$$
\mathcal P_x(\bar Qf)
=\sum_{i,b}\frac{\partial Z_i^b}{\partial x}
\frac{\partial}{\partial\chi_i^A}\bar Q_b^Af
=\partial_xf.
$$

The exact coefficient relation is therefore

$$
\boxed{
\partial_x\mathcal E_6^{(L)}
=\sum_{r=1}^L\kappa_r
\left[
\mathcal P_x\sum_i\mathcal I_i[D_i^{(L-r)}]
-(\partial_xY_6)\mathcal E_6^{(L-r)}
\right].
}
$$

The highest heptagon loop order required is $L-1$, with additional lower-loop contributions from the cusp series and finite normalization. Since $D_i^{(0)}=0$, the first order gives $\partial_x\mathcal E_6^{(1)}=-\tfrac12\partial_xY_6$, as required by the fixed convention.

Thus this is a genuine lower-loop route for the complete amplitude. It is not a closed recursion within six-point MHV functions: controlling the heptagon NMHV input, and then its higher-point supersymmetric descendants, is additional work. A proof of nonzero derivative signs would still have to fix the zeroth-order value from the prescribed physical boundary conditions.

## Positive insertion map

For insertion after particle six, the source uses

$$
\mathcal Z_7=\mathcal Z_6-\epsilon\mathcal Z_5
+C\epsilon\tau\mathcal Z_1+C'\epsilon^2\mathcal Z_2,
\qquad \epsilon,\tau>0,
$$

where

$$
C=\frac{\langle5623\rangle}{\langle6123\rangle},\qquad
C'=\frac{\langle4561\rangle}{\langle4521\rangle}.
$$

Its bosonic measure is, to leading order,

$$
(d^2Z_7)_b=C(561)_b\,\epsilon\,d\epsilon\,d\tau.
$$

The map note proves that sufficiently small positive $\epsilon$ preserves the positive ordered four-brackets for positive six-point data. Thus the obstruction below is not a failure to stay inside positive twistor geometry.

For a cyclic choice of the seven heptagon cross ratios, the leading collinear map is

$$
\boxed{
(V_1,\ldots,V_7)
=\left(w,
\frac{u(\tau+1)}{\tau+u},
\frac{\tau}{\tau+u},
0,
\frac1{\tau+1},
\frac{\tau+u}{\tau+1},
v\right).
}
$$

Here $u,v,w$ are the ordinary independent hexagon cross ratios, and $V_4=0$ denotes the regulated collinear boundary limit. The map note supplies the bracket definitions, so cyclic-label choices are unambiguous.

## Coordinate-order obstruction

This positive map does not preserve the usual cone of completely monotone scalar functions. A particularly simple test is

$$
G(V)=\frac1{V_3},
$$

which is CM in its positive coordinate. Its pullback is

$$
G(V(u,v,w;\tau))=1+\frac u\tau,
$$

with a strictly positive $u$ derivative. This is an exact counterexample to a proposed composition argument, not a counterexample to the physical heptagon or amplitude.

The offending direction can be isolated. At fixed $\tau,v,w$,

$$
\partial_uG(V(u))
=\frac{\tau(\tau+1)}{(\tau+u)^2}G_{V_2}
-\frac{\tau}{(\tau+u)^2}G_{V_3}
+\frac1{\tau+1}G_{V_6}.
$$

If all three coordinate derivatives of $G$ are nonpositive, the middle term has the opposite sign from the other two. To obtain the desired sign one would need the additional, quantitative inequality

$$
-G_{V_3}\le(\tau+1)(-G_{V_2})
+\frac{(\tau+u)^2}{\tau(\tau+1)}(-G_{V_6}),
$$

and derivative-stable analogues at higher orders, on the actual collinear subspace. Componentwise heptagon CM alone does not provide this balance.

## Signed residue obstruction

The fermionic integral and residue introduce another independent obstruction. In the five surviving R-invariant sectors, the source gives a first derivative coefficient of the form

$$
I_1=\int_0^\infty\left[
\frac{g_1(\tau)}{\tau+1}
-\frac{g_4(\tau)}{\tau(\tau+1)}
-\frac{(1-u)g_3(\tau)}{(\tau+1)(\tau+u)}
\right]d\tau.
$$

The source labels this cross ratio $u_3$; in the map displayed above it is the research variable $u$. The kernels have both signs even on $0<u<1$. For example, setting $g_1=g_3=0$ and $g_4=\tau e^{-\tau}$ gives a convergent negative integral, while setting $g_1=e^{-\tau}$ and $g_3=g_4=0$ gives a positive integral. These test inputs can be constant in all external cross ratios and hence CM in them. Positivity of the inputs therefore does not make this residue operator positive.

The second coefficient contains the auxiliary twistor ratio

$$
\nu=\frac{\langle5624\rangle\langle6123\rangle}
{\langle5623\rangle\langle6124\rangle}
=\frac{1+u-v-w\pm\sqrt\Delta}{2(1-v)}.
$$

On $P$, $u<\nu<1$ on either parity sheet, but the two roots have opposite $u$-monotonicity. This ratio is not a fourth independent variable. Its derivatives must be included when projecting the full differential to $u,v,w$.

## Positive parity pairing

There is a useful cancellation mechanism despite the opposite monotonicity of the two roots. At fixed $v,w,\tau>0$, set

$$
d=\tau+1-w,\qquad
e=\tau[(1-v)\tau+1-v-w],
$$

$$
k=(1-v)\tau^2+2(1-v)(1-w)\tau
+(1-v-w)(1-w).
$$

All three are positive on the relevant domain. The two roots obey the exact identity

$$
\boxed{\frac1{\tau+\nu_+}+\frac1{\tau+\nu_-}
=\frac1d+\frac{k}{d(du+e)}.}
$$

The right-hand side is a positive constant plus a positive Stieltjes kernel in $u$. Thus equal-weight parity pairing restores every $u$ derivative sign for this kernel, even though one of its two unpaired terms increases with $u$. The derivation from the root sum and product is in the map note.

This is a potential mechanism for the physical parity-even amplitude. Its present scope is only the equal-weight kernel at fixed $v,w,\tau$. The actual heptagon source weights need not coincide term by term under the parity exchange, and mixed derivatives also act on $d,e,k$ and the source functions. Those steps have not been established.

## Precise remaining mechanism

The useful target for this route is a cone of **subtracted, pulled-back heptagon components**, together with quantitative domination inequalities stable under external derivatives. It must control the full expression

$$
\mathcal P_x\sum_i\mathcal I_i[D_i^{(m)}]
-(\partial_xY_6)\mathcal E_6^{(m)},
$$

with the appropriate cusp convolution and loop sign. The explicit coordinate inequality above addresses one obstruction; the signed $I_1$ kernel requires compensating inequalities among the $g_i$, rather than signs of the $g_i$ separately. Integration by parts can turn several rational kernels into positive logarithmic weights, but introduces boundary terms and derivatives $-\partial_\tau g_i$ whose signs also need proof.

This formulation preserves the amplitude compensation that rescued the three-loop derivative signs after the connected logarithm failed. Pairing the parity roots before seeking such inequalities is a concrete improvement over termwise signs, as the Stieltjes identity demonstrates. No derivative-stable heptagon domination theorem has been established here. Positive twistor insertion, scalar CM of separate components, or positivity of the unprojected Grassmannian form each leaves an explicit gap demonstrated above.

# Collinear insertion map

Status: exact kinematic deductions for the $\bar Q$ route. These establish both local positive-twistor compatibility and an explicit obstruction to a general CM-preserving pullback. They do not prove or refute the amplitude conjecture.

The primary source is [Caron-Huot–He, arXiv:1112.1060v2](https://arxiv.org/abs/1112.1060v2), equations (14)–(20), (45), and (69). The retained author source is [anomaly_submit.tex](1112.1060v2/anomaly_submit.tex). The original v1 source was also retained before version alignment. Both version-locked sources were obtained from arXiv on 2026-11-15. The formulas below were derived directly from determinants by [map.py](map.py), using `uv run --with sympy <path>`.

## Positive-twistor insertion

For insertion between legs 6 and 1, the source uses

$$
Z_7=Z_6-\epsilon Z_5+C\epsilon\tau Z_1+C'\epsilon^2Z_2,
\qquad
C=\frac{\langle5623\rangle}{\langle6123\rangle},
\qquad
C'=\frac{\langle4561\rangle}{\langle4521\rangle},
$$

with $\epsilon>0$, $\tau>0$. Its bosonic measure is

$$
(d^2Z_7)_a=C(561)_a\,\epsilon\,d\epsilon\,d\tau+O(\epsilon^2).
$$

The full operation includes a three-Grassmann-variable integration and extraction of the $d\epsilon/\epsilon$ coefficient. It is therefore a tensor-valued residue operation, rather than a positive scalar measure.

The map is compatible with positive twistors. To see this explicitly, choose the positive six-point gauge

$$
Z_1=e_1,\ Z_2=e_2,\ Z_3=e_3,\ Z_4=e_4,\quad
Z_5=(-1,1,-1,1),\quad Z_6=(-1,x,-y,z),
$$

where $0<z<y<x<1$. These inequalities are equivalent to positivity of all ordered four-minors in this gauge. Then

$$
C=-\frac{1-z}{z}<0,\qquad C'=x-y>0.
$$

Minors containing $Z_7$ but not $Z_6$ tend to positive six-point minors as $\epsilon\to0$. For the other new minors,

$$
\langle ij67\rangle
=\epsilon[-\langle ij65\rangle+C\tau\langle ij61\rangle]+O(\epsilon^2),
$$

both displayed contributions are nonnegative in their ordered-minor conventions, with at least one positive, except for $\langle1567\rangle$. That exceptional minor has positive leading term $C'\epsilon^2\langle1256\rangle$. Thus fixed positive $\tau$ gives a locally positive seven-point configuration for sufficiently small positive $\epsilon$.

This establishes positive geometry of the insertion. It does not establish coordinatewise monotonicity in $u,v,w$.

## Exact cross-ratio pullback

Define the six-point ratios by

$$
u=\frac{\langle6123\rangle\langle3456\rangle}{\langle6134\rangle\langle2356\rangle},\quad
v=\frac{\langle1234\rangle\langle4561\rangle}{\langle1245\rangle\langle3461\rangle},\quad
w=\frac{\langle2345\rangle\langle5612\rangle}{\langle2356\rangle\langle4512\rangle}.
$$

In the gauge above they are

$$
u=\frac{z(1-x)}{x(1-z)},\qquad
v=\frac{x-y}{x},\qquad
w=\frac{y-z}{1-z}.
$$

For the seven-point ratios of source equation (45),

$$
v_i=u_{i+1,i+3,i+4,i},\qquad
u_{i,j,k,l}=
\frac{\langle i\,i{+}1\,j\,j{+}1\rangle
\langle k\,k{+}1\,l\,l{+}1\rangle}
{\langle i\,i{+}1\,k\,k{+}1\rangle
\langle j\,j{+}1\,l\,l{+}1\rangle},
$$

where the second line defines the general ratio (denoted $u_{i,j,k,l}$ in the source), direct substitution gives

$$
\boxed{(v_1,v_2,v_3,v_4,v_5,v_6,v_7)
\longrightarrow
\left(w,\frac{u(\tau+1)}{\tau+u},\frac{\tau}{\tau+u},0,
\frac1{\tau+1},\frac{\tau+u}{\tau+1},v\right).}
$$

Here the six-point letter $u$ is the ratio labelled $u_3$ in the source's equation (69); the conventions differ by a cyclic relabelling. The map obeys $v_2v_6=u$ and reproduces the source identities

$$
v_3=\frac{1-v_2}{1-v_2v_6},\qquad
v_5=\frac{1-v_6}{1-v_2v_6}.
$$

At fixed $\tau>0$, $v_2$ and $v_6$ increase with $u$, whereas $v_3$ decreases. This proves that the pullback does not preserve the usual cone of CM functions in independent cross ratios. The simple function $G=1/v_3$ is completely monotone as a function of the positive heptagon coordinates, but

$$
G\circ\iota_\tau=1+\frac u\tau,
\qquad\partial_u(G\circ\iota_\tau)=\frac1\tau>0.
$$

The test function is not claimed to be an amplitude. It gives an explicit obstruction to a general closure theorem based only on CM of the seven-point source and positivity of the insertion map.

## Signed residue kernel

The five surviving R-invariants in the six-point MHV equation produce the source's two one-dimensional structures

$$
I_1=\int_0^\infty\left[
\frac{g_1}{\tau+1}
-\frac{g_4}{\tau(\tau+1)}
-\frac{(1-u)g_3}{(\tau+1)(\tau+u)}\right]d\tau,
$$

$$
I_2=\int_0^\infty\left[
\frac{g_2}{\tau+\nu}
-\frac{\nu g_5}{\tau(\tau+\nu)}
+\frac{(\nu-u)g_3}{(\tau+u)(\tau+\nu)}\right]d\tau.
$$

The extra ratio is

$$
\nu=\frac{\langle5624\rangle\langle6123\rangle}
{\langle5623\rangle\langle6124\rangle}
=\frac{1+u-v-w\pm\sqrt\Delta}{2(1-v)}.
$$

Both parity-related roots satisfy $u<\nu<1$ on $P$. Thus the signs displayed in the kernel formulas hold throughout $P$; positivity of all $g_i$ would not imply positivity of $I_1$ or $I_2$. The subtraction and cyclic/Grassmann projection must enter the sign mechanism.

The parity roots also have opposite $u$ responses:

$$
\partial_u\nu_\pm
=\frac{1\mp(1-u-v-w+2vw)/\sqrt\Delta}{2(1-v)},
$$

so $\partial_u\nu_+<0$ and $\partial_u\nu_->0$ on $P$. An individual kernel $1/(\tau+\nu_+)$ therefore increases with $u$.

## A possible parity-pair mechanism

Despite the previous obstruction, the equal-weight parity pair of these kernels is CM in $u$ when $v,w,\tau$ are fixed with $v+w<1$. Define

$$
d=\tau+1-w,\qquad
e=\tau[(1-v)\tau+1-v-w],
$$

$$
k=(1-v)\tau^2+2(1-v)(1-w)\tau+(1-v-w)(1-w).
$$

All three are positive. The exact sum of the two roots gives

$$
\boxed{\frac1{\tau+\nu_+}+\frac1{\tau+\nu_-}
=\frac1d+\frac{k}{d(du+e)}.}
$$

This is a positive constant plus a positive Stieltjes kernel in $u$. It restores every pure $u$ derivative sign without controlling either parity term separately. The actual $g_i$ coefficients are not known to pair with equal weights or satisfy the needed stronger domination, and mixed $v,w$ derivatives introduce additional requirements. Nevertheless, this exact identity identifies a concrete cancellation to retain in a prospective $\bar Q$ proof.

A viable recursion must therefore act on normalized, subtracted, parity-combined source functions and the full coordinate differential. Positive twistors or positivity of individual seven-point functions alone are insufficient.

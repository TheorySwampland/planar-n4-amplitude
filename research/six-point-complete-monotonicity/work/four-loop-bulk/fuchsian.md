# Eight-pole radial representation

The full trivariate four-loop function admits an exact radial Fuchsian representation with eight poles and constant coproduct residue matrices. This gives a finite state representation without expanding millions of iterated words. The poles depend algebraically on all three endpoint deficits, so the representation is not a positive three-color HPL tensor expansion. No bulk sign theorem follows from it alone.

## Exact rationalization

Fix endpoint deficits $x,y,z$ and use

$$
u=1-tx,\qquad v=1-ty,\qquad w=1-tz.
$$

Set

$$
D_0=x^2+y^2+z^2-2xy-2xz-2yz,\qquad
q^2=D_0+4txyz,
$$

$$
L_x=x-y-z,\quad L_y=y-x-z,\quad L_z=z-x-y.
$$

Then $\Delta=t^2q^2$, and a chosen continuous square-root branch is $r=tq$. The two endpoints are $q_0=\sqrt{D_0}$ and $q_1=\sqrt{D_0+4xyz}$. For generic nonzero deficits,

$$
t=\frac{q^2-D_0}{4xyz},\qquad
u=\frac{L_x^2-q^2}{4yz},
$$

with cyclic counterparts. Direct differentiation gives

$$
d\log u=\frac{dq}{q-L_x}+\frac{dq}{q+L_x}.
\tag{1}
$$

The ordinary alphabet differential gives the parity kernel

$$
\frac{d}{dt}\log y_u
=\frac{xL_x}{(1-tx)q}.
$$

Since $dt=q\,dq/(2xyz)$, this becomes

$$
d\log y_u=-\frac{dq}{q-L_x}+\frac{dq}{q+L_x}.
\tag{2}
$$

Finally, all three complementary letters have the same radial differential:

$$
d\log(1-u)=d\log(1-v)=d\log(1-w)
=\frac{dq}{q-q_0}+\frac{dq}{q+q_0}.
\tag{3}
$$

These formulas are identities in the exact ordinary alphabet; they do not truncate any endpoint variable.

## Constant residue system

Let $M_\ell$ be the supplied constant rational coproduct matrices, with a column vector of function states satisfying $d\mathbf G=\sum_\ell M_\ell\mathbf G\,d\log\ell$. Define

$$
B=M_{1-u}+M_{1-v}+M_{1-w}.
$$

The exact system is

$$
\frac{d\mathbf G}{dq}=
\left[
\frac{B}{q-q_0}+\frac{B}{q+q_0}
+\sum_{a\in\{x,y,z\}}
\left(\frac{M_{u_a}-M_{y_a}}{q-L_a}
+\frac{M_{u_a}+M_{y_a}}{q+L_a}\right)
\right]\mathbf G.
\tag{4}
$$

The notation $u_x=u$, $u_y=v$, $u_z=w$ is used in the sum. The physical target is the exact supplied amplitude row $\mathtt{euvw}[4]/16$. Keeping the 441 lower-weight states and that one projected top state gives a 442-state system; ancestor pruning can reduce a chosen calculation further.

The physical boundary is the supplied function-level value at $(u,v,w)=(1,1,1)$, corresponding to $q=q_0$. The regular solution or its tangential-basepoint interpretation retains those constants. No individual parity-letter value at the degenerate endpoint is substituted. Coincident poles and $D_0=0$ are handled by continuation of the combined function from generic endpoint parameters.

At fixed generic $x,y,z$, equation (4) expresses every weight-eight state in hyperlogarithms on eight letters. A naive length-eight word expansion has an alphabet upper bound $8^8=16,777,216$ before relations, cancellations, and amplitude projection. No such expansion has been launched. The state system and the [coefficient recurrence](recurrence.md) are preferable finite representations for the proposed bulk proof.

## Sign geometry

For $0<x,y,z<1$,

$$
L_x^2-q_1^2=4yz(1-x)>0,
$$

and cyclically. If $D_0\ge0$, the real radial segment lies inside the six exterior poles $\pm L_a$ after choosing a consistent root orientation. In balanced deficit directions, however, $D_0<0$ and $q_0$ is imaginary. The path and reflected-pole pairs must then be combined before obtaining the real physical amplitude. Consequently the face's direct positive-kernel word bounds do not extend merely by adding a third color.

The [uniform transverse kernel grouping](radial-kernel.md) avoids this square-root geometry after projection to a fixed pair of transverse degrees. It supplies a common positive binomial polynomial for the three mixed parity kernels. Its example $[a^2b^2]K_{y_w}=18-6t$ nevertheless shows why pointwise kernel positivity is weaker than Taylor-coefficient positivity.

## Leading residue and remaining task

At the simultaneous physical origin, $y_u/u\to1$ and $1-u\to1$. The logarithmic residues are therefore

$$
A_u=M_u+M_{y_u},\qquad A_v=M_v+M_{y_v},\qquad A_w=M_w+M_{y_w}.
$$

They are the residues of the three poles approaching the endpoint in (4). The [leading-sector extraction](leading-sector.md) uses them to obtain a finite positive separable harmonic contribution from the actual amplitude. It does not discard the remaining poles. The unresolved task is a coefficient lower bound for their combined contribution, or an invariant coefficient cone for the Gram-free recurrence. Neither an arbitrary positive leading-power model nor positivity of a finite sample supplies that bound.

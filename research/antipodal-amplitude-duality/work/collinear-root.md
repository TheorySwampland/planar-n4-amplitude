# Rationalization of the collinear source root

In the strict \(p_3\parallel p_4\) limit of the four-point NMHV source, three of its four displayed algebraic roots become rational and the remaining root defines a rational conic. Its Euclidean integration endpoints also rationalize. This supplies coordinates for a longitudinal source calculation; the collinear residue and Grassmann projection must still be taken with a regulator before applying a strict-limit formula.

## Source kinematics

The source [arXiv:2605.28955v2, equations (4) and (12)](https://arxiv.org/html/2605.28955v2) uses \(u_i=s_{i,i+1}/q^2\), \(v_i=s_{i,i+1,i+2}/q^2\), and the roots

\[
r_1^2=\lambda(u_2,u_4,1),\qquad
\Sigma_1^2=\lambda(u_1u_4,u_2u_3,v_1v_3),
\]

together with their cyclic images \(r_2,\Sigma_2\) and the parity-odd invariant \(\mathrm{tr}_5\). Here \(\lambda(a,b,c)=a^2+b^2+c^2-2ab-2ac-2bc\). The following reduction is derived directly from these definitions.

Set \(p_3=zP\), \(p_4=(1-z)P\), where \(P^2=0\). For the remaining three-particle configuration define

\[
u=\frac{s_{12}}{q^2},\qquad v=\frac{s_{2P}}{q^2},\qquad
w=\frac{s_{P1}}{q^2},\qquad u+v+w=1.
\]

Then

\[
(u_1,u_2,u_3,u_4)=(u,zv,0,(1-z)w),
\]

\[
(v_1,v_2,v_3,v_4)=(u+z(1-u),v,w,1-z(1-u)).
\]

In particular,

\[
r_2^2=(1-u)^2,\qquad
\Sigma_1^2=z^2w^2,\qquad
\Sigma_2^2=(1-z)^2v^2,\qquad \mathrm{tr}_5=0.
\]

The first three equations determine squares; the signs of the chosen analytic branches must be inherited from the regulated source. For example,

\[
u_1u_4-v_1v_3
=u(1-z)w-[u+z(1-u)]w=-zw,
\]

which immediately proves the \(\Sigma_1\) identity.

## Remaining conic

Write \(y=r_1\). Its equation reduces to

\[
y^2=A z^2+Bz+C,
\quad A=(v+w)^2,
\quad B=2(uw-v),
\quad C=(1-w)^2.
\]

Its discriminant in \(z\) is

\[
B^2-4AC=-16uvw.
\]

For the open simplex this is negative. The positive root is therefore smooth and nonzero along the real interval \(0\le z\le1\), with values \(y(0)=1-w\) and \(y(1)=1-v\). The conic has the rational point \((z,y)=(0,1-w)\), which gives the rational parameter

\[
t=\frac{y-(1-w)}{z},\qquad
z=\frac{2(1-w)t-B}{A-t^2},\qquad
y=1-w+t z.
\]

These equations rationalize the field \(\mathbb Q(u,v)(z,y)\) on the conic. They do not require adjoining \(\sqrt{uvw}\).

## Euclidean contour

The parameter has endpoint values

\[
t_0=\frac{uw-v}{1-w},\qquad t_1=w-v,
\qquad t_1-t_0=\frac{2vw}{1-w}>0.
\]

The denominator of the inverse parametrization has no zero on this interval. To see this, put \(s=v+w>0\); then

\[
t_0+s=\frac{2uw}{1-w}>0,\quad
s-t_0=\frac{2v}{1-w}>0,\quad
t_1+s=2w>0,\quad s-t_1=2v>0.
\]

Thus \(-s<t_0<t_1<s\). The positive-root graph is strictly convex because

\[
y''(z)=\frac{4AC-B^2}{4y(z)^3}
=\frac{4uvw}{y(z)^3}>0.
\]

Its secant slope from \(z=0\), namely \(t\), therefore increases strictly. This proves that the physical positive-root interval is mapped bijectively to \([t_0,t_1]\), without a pole or a branch crossing.

## Coordinate with simple endpoint

For factorization it is useful to make the further rational change

\[
x=\frac{t+v+w}{v+w-t},\qquad
\frac{uw}{v}\leq x\leq\frac wv.
\]

Then the same conic and the longitudinal coordinate \(\tau=z/(1-z)\) take the form

\[
z=\frac{(vx-uw)(x+1)}{(v+w)^2x},\qquad
1-z=\frac{(w-vx)(x+u)}{(v+w)^2x},
\]

\[
y=\frac{vx^2+uw}{(v+w)x},\qquad
\tau=\frac{(vx-uw)(x+1)}{(w-vx)(x+u)}.
\]

For the root \(\mathrm{rad}=(1+\tau)y\) used by the regulated twistor calculation,

\[
\mathrm{rad}=\frac{(v+w)(vx^2+uw)}{(w-vx)(x+u)}.
\]

This coordinate was used in the [longitudinal alphabet factorization](qbar-longitudinal-alphabet.md). Its inverse has a pole only at the expected endpoint \(\tau=\infty\), with no interior pole on the Euclidean contour.

## Use in the source calculation

Any strictly specialized rational expression in these displayed roots becomes rational in \(u,v,t\), after branch choices. In particular, rational longitudinal kernels and logarithmic differentials in that field can be integrated on a rational curve. This removes the remaining square root as an immediate genus-one obstruction in this source limit.

This statement is about the kinematic field, not a proof that the integrated source has the required six-letter MPL symbol. Letters may have to be expanded to their first nonzero regulator order; some are zero over zero at the strict boundary. The source can contain extra endpoint terms and nontrivial periods, and the physical residue might depend on subleading transverse data. All-loop MPL input and the source-to-discontinuity identity remain to be established.

## Reproduction

[collinear-root.py](collinear-root.py) substitutes the displayed invariants, verifies the four root squares and discriminant, and checks the rational inverse and endpoint identities exactly with \(w=1-u-v\):

```sh
uv run --with sympy==1.14.0 python research/antipodal-amplitude-duality/work/collinear-root.py
```

The output lists zero residuals. The contour argument above supplies the real-domain information that algebraic simplification alone does not prove.

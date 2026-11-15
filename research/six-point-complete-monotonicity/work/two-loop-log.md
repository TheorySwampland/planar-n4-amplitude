# Complete monotonicity of the two-loop logarithm

## Result

Let \(h_2\) denote the coefficient of \(a^2\) in the logarithm of the specified amplitude:

\[
h_2=[a^2]\log\mathcal E
=R_6^{(2)}+\frac{\zeta_2}{2}Y
=\mathcal E^{(2)}-\frac18Y^2.
\]

Then \(h_2\) is completely monotone on the simplex \(u,v,w>0\), \(u+v+w<1\), which contains the problem's domain \(P\). Every signed derivative of positive total order is nonnegative throughout \((0,1)^3\). The value at the opposite corner is negative, \(h_2(1,1,1)=-5\zeta_4/2\).

This is a stronger two-loop sufficient condition relevant to the Bell-polynomial route to the all-loop problem. It does not replace the amplitude conjecture by a logarithm conjecture. The result uses the exact identities and scalar kernel in [the two-loop amplitude proof](two-loop.md), with no additional physical assumption. It is pending independent review, and the all-loop proposition remains unresolved.

## Exact face identity

Retain the notation

\[
f(u)=-\operatorname{Li}_2(1-1/u),\qquad
Y=f(u)+f(v)+f(w),\qquad
L(u)=\frac{-\log u}{1-u},\qquad f'(u)=-\frac{L(u)}u.
\]

The key identity is

\[
\boxed{\quad\Omega_{uv}^{(2)}(u,v,1)=f'(u)f'(v).\quad}
\]

It holds for all positive \(u,v\), with removable limits at \(u=1\) or \(v=1\). Here is a direct positive-parameter proof.

The previously established scalar kernel is

\[
\Phi_6=\int_0^\infty\!\int_0^\infty\frac{K(X,Y;w)}{D}\,dX\,dY,
\qquad D=1+uX+vY,
\]

\[
q=\frac{(1+X)(1+Y)}{XY},\qquad
K(X,Y;w)=\frac{\log(q/w)}{XY(q-w)}.
\]

At \(w=1\), \(K(X,Y;1)=\log q/(1+X+Y)\), and the double-pentagon differential equation reduces to

\[
\Omega_{uv}^{(2)}(u,v,1)=\frac1{uv}\int\frac{K(X,Y;1)}{D^2}\,dX\,dY.
\]

Set \(s=1-u\), \(t=1-v\). Start with

\[
L(u)L(v)=\int_0^1\!\int_0^1\frac{da\,db}{(1-sa)(1-tb)}.
\]

The elementary Feynman parameter identity

\[
\frac1{AB}=\int_0^1\frac{dz}{[zA+(1-z)B]^2}
\]

is valid for positive \(A,B\). Set \(p=za\), \(r=(1-z)b\). Then \(p,r>0\), \(p+r<1\), and the remaining \(z\) range is \(p<z<1-r\). Integrating the factor \([z(1-z)]^{-1}\) gives

\[
L(u)L(v)=\int_{p,r>0,\ p+r<1}
\frac{\log\!\left(\frac{(1-p)(1-r)}{pr}\right)}{(1-sp-tr)^2}\,dp\,dr.
\]

Finally use \(p=X/S\), \(r=Y/S\), \(S=1+X+Y\). The Jacobian is \(S^{-3}\), \(1-sp-tr=D/S\), and the logarithm becomes \(\log q\). Consequently

\[
L(u)L(v)=\int_0^\infty\!\int_0^\infty\frac{K(X,Y;1)}{D^2}\,dX\,dY.
\]

This proves the boxed identity. Every transformed integrand is nonnegative and the original product is finite, so Tonelli's theorem justifies the changes of integration order.

## Mixed derivative

Symmetry of \(\Phi_6\), the cyclic amplitude decomposition, and \(\Omega_w^{(2)}=-\Phi_6\) imply

\[
\mathcal E_{uv}^{(2)}
=\frac14[\Omega_{uv}^{(2)}-\Phi_{6,u}-\Phi_{6,v}].
\]

Because \((Y^2/8)_{uv}=f'(u)f'(v)/4\), the exact face identity cancels the product subtraction:

\[
\boxed{\quad h_{2,uv}(u,v,1)=-\frac14[\Phi_{6,u}(u,v,1)+\Phi_{6,v}(u,v,1)].\quad}
\]

This is CM in \((u,v)\), since \(\Phi_6\) is CM on the positive octant.

Integrating \(\Omega_{uvw}^{(2)}=-\Phi_{6,uv}\) from \(w\) to \(1\) gives

\[
\Omega_{uv}^{(2)}(u,v,w)=f'(u)f'(v)+\int_w^1\Phi_{6,uv}(u,v,\tau)\,d\tau.
\]

The product subtraction therefore cancels throughout the cube and gives a positive representation for the mixed logarithmic derivative:

\[
\boxed{
4h_{2,uv}(u,v,w)
=-\Phi_{6,u}(u,v,w)-\Phi_{6,v}(u,v,w)
+\int_w^1\Phi_{6,uv}(u,v,\tau)\,d\tau.
}
\]

The two derivative terms are CM because \(\Phi_6\) is CM. The integral is CM as well: derivatives in \(u,v\) pass under the positive integral, while a first derivative in \(w\) gives \(-\Phi_{6,uv}(u,v,w)\), whose further derivatives have the required signs. Thus \(h_{2,uv}\) is CM for positive \(u,v\) and \(0<w<1\). Cyclic symmetry proves all signed derivative inequalities supported on at least two variables throughout the cube.

In particular, all derivatives involving all three variables equal those of \(\mathcal E^{(2)}\), with

\[
h_{2,uvw}=-\frac14[\Phi_{6,uv}+\Phi_{6,uw}+\Phi_{6,vw}].
\]

## Pure derivative

On the boundary line \((u,1,1)\), \(Y=f(u)\). Write \(z=1-u\) and use the same HPL notation as the amplitude proof. Then

\[
f(1-z)=H_{01}(z)+H_{11}(z),\qquad
\frac{d}{dz}f(1-z)=\frac{H_1(z)}{z(1-z)}.
\]

The shuffle identities give

\[
\frac{d}{dz}\frac{f(1-z)^2}{8}
=\frac{H_{101}+2H_{011}+3H_{111}}{4z(1-z)}.
\]

Subtract this from the already established boundary derivative of \(\mathcal E^{(2)}\). The result is

\[
\boxed{
\frac{d}{dz}h_2(1-z,1,1)
=\frac{\frac12H_{001}+\frac14(1+z)H_{101}}{z(1-z)}
+\frac{\zeta_2H_1}{2z}.
}
\]

Every Taylor coefficient is nonnegative for \(0<z<1\). Therefore all signed pure derivatives of positive order have the required sign on this line.

For any \(n\ge1\), the mixed derivative theorem says that \((-1)^n\partial_u^nh_2\) decreases as either \(v\) or \(w\) increases. Its value at a point in the cube is bounded below by its nonnegative value at \((u,1,1)\). Cyclic symmetry proves every pure derivative inequality. Thus all positive-total-order signed derivatives of \(h_2\) are nonnegative throughout \((0,1)^3\).

## Value on the simplex

The corner expansion following from the last boxed formula is

\[
h_2(1-z,1,1)=-\frac52\zeta_4+\frac{1+\zeta_2}{2}z
+\left(\frac{11}{32}+\frac18\zeta_2\right)z^2+O(z^3).
\]

Apply finite second-order Taylor expansion along the segment from \((1,1,1)\) to \((u,v,w)\), exactly as in the amplitude proof. The third directional derivative is nonnegative and mixed quadratic terms are nonnegative. With \(t_x=1-x\), this yields

\[
h_2(u,v,w)\ge-\frac52\zeta_4+\frac{1+\zeta_2}{2}\sum_xt_x
+\left(\frac{11}{32}+\frac18\zeta_2\right)\sum_xt_x^2.
\]

On the simplex, \(\sum_xt_x>2\) and \(\sum_xt_x^2>4/3\), hence

\[
\boxed{\quad h_2(u,v,w)>\frac{35}{24}+\frac76\zeta_2-\frac52\zeta_4>0.\quad}
\]

The exact elementary bounds \(\zeta_2>3/2\) and \(\zeta_4<11/10\) make the right side greater than \(11/24\). Its actual value is approximately \(0.67162\). Complete monotonicity of \(h_2\) on the simplex follows.

## Consequence

The first two sign-adjusted logarithmic coefficients satisfy the stronger condition

\[
-[a]\log\mathcal E=Y/2\ \text{is CM},\qquad
[a^2]\log\mathcal E=h_2\ \text{is CM}
\]

on the simplex. Their Bell-polynomial combinations therefore preserve the amplitude derivative signs at these orders. Higher logarithmic coefficients require new input; no induction in loop order follows from this two-loop cancellation alone.

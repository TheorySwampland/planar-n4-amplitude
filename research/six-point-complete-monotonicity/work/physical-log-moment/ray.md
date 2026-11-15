# The fixed-rung ray is not an indexed physical ladder

Research date: 2026-11-15. The ray $\sqrt\Delta\,\mathcal J_W(0,t)$ must not be supplied as a known indexed physical-ladder generator. Its constant coefficient is the physical Catalan combination, not the indexed $\mathcal O^{(2)}_0$. More decisively, its centered quadratic coefficient fails the exact $(1,1,w)$ line condition satisfied by every weight-seven indexed odd ladder in the same orientation. This is a full-function obstruction, not a comparison of highest logarithms. It does not exclude a representation involving additional functions, cyclic orientations, or lower-weight products.

## What the author recursion fixes

The primary source is arXiv:1806.01361v2, retained as [omega.tex](../two-loop/source/1806.01361v2/omega.tex), especially labels `disc_expand`, `matrix abc`, `Omega space`, `Omega space remaining`, `limits11w`, and `IntegralsInBasis`.

The indexed functions are defined by expansion in the source spectral variable and coupling, followed by the complete coproduct recursion and boundary values. The spectral functions depend on $j=2\sqrt{s^2-g^2}$, and their differential matrix includes both $s\log(m_v/m_u)$ and $2s^2\log(m_um_v)$. Thus the source index is not defined as multiplication of an undeformed physical rung weight by the final parameter ratio.

The exact physical-to-indexed relation at two loops is

\[
\boxed{\mathcal O^{(2)}=\mathcal O^{(2)}_0-\frac14\mathcal O^{(1)}_2.}
\tag{1}
\]

Our established integral has

\[
\mathcal J_W(0,0)=H_2=-\frac{\mathcal O^{(2)}}{\sqrt\Delta}.
\]

Therefore already at degree zero,

\[
\sqrt\Delta\,\mathcal J_W(0,0)
=-\mathcal O^{(2)}_0+\frac14\mathcal O^{(1)}_2,
\tag{2}
\]

not $-\mathcal O^{(2)}_0$. Along $(1,1,w)$, the source line formula gives $-\mathcal O^{(2)}_0/\sqrt\Delta=2H_2$ and $-\mathcal O^{(1)}_2/\sqrt\Delta=4H_2$, confirming the nontrivial Catalan subtraction. It cannot be ignored when fixing the degree-zero pure-basis datum.

## The exact indexed line condition

At fixed odd weight seven, the source functions in the orientation $(u,v;w)$ are

\[
\mathcal O^{(1)}_4,\qquad\mathcal O^{(2)}_2,\qquad\mathcal O^{(3)}_0.
\]

The source boundary formula is controlled by $c_k^{(L)}=2^{k-1}\binom{k+L-1}{k}$. After division by $\sqrt\Delta=1-w$ on $0<w<1$, it gives

\[
\boxed{
-\frac{\mathcal O^{(1)}_4(1,1,w)}{\sqrt\Delta}=16H_3(1,1,w),\quad
-\frac{\mathcal O^{(2)}_2(1,1,w)}{\sqrt\Delta}=16H_3(1,1,w),\quad
-\frac{\mathcal O^{(3)}_0(1,1,w)}{\sqrt\Delta}=3H_3(1,1,w).
}
\tag{3}
\]

Thus every constant linear combination in this same-orientation indexed space has scalar line profile proportional to $H_3$. This includes every same-weight Catalan combination. The following direct calculation of the actual fixed-rung moment violates that necessary condition.

## Fixed-rung spectral density at the threshold

In the positive ordered variables,

\[
\mathcal J_W(0,t;u,v,w)=\frac1{\mathcal B(t)}
\int_{A,B>0}\frac{W(A,B)(B/A)^t}{A+B+AB}
k((1+uA)(1+vB),w)\,dA\,dB,
\]

\[
\mathcal B(t)=\Gamma(1+t)\Gamma(1-t),\qquad
k(q,w)=\frac{\log(q/w)}{q-w}.
\]

Set $u=v=1$. Then $q=(1+A)(1+B)=1+S$, where $S=A+B+AB$. Write $\varrho=q-1$ and use the exact coordinates

\[
A=\varrho x,\qquad
B=\frac{\varrho(1-x)}{1+\varrho x},\qquad0<x<1.
\]

The Jacobian is $dA\,dB=\varrho\,d\varrho\,dx/(1+\varrho x)$. Hence

\[
\mathcal J_W(0,t;1,1,w)=\int_1^\infty\nu_t(q)k(q,w)\,dq,
\]

\[
\nu_t(1+\varrho)=\frac1{\mathcal B(t)}\int_0^1
\frac{W\left(\varrho x,\frac{\varrho(1-x)}{1+\varrho x}\right)}{1+\varrho x}
\left[\frac{1-x}{x(1+\varrho x)}\right]^t dx.
\tag{4}
\]

The first rung has the controlled small-parameter expansion

\[
W\left(\varrho x,\frac{\varrho(1-x)}{1+\varrho x}\right)
=\varrho h(x)+O(\varrho^2),
\qquad h(x)=-x\log x-(1-x)\log(1-x).
\tag{5}
\]

For a direct error bound, replace $1/(a+b+ab)$ by $1/(a+b)$ in the defining rung integral. Their difference has absolute value at most $1/4$, so the integrated error is $O(\varrho^2)$. Changing $B$ from $\varrho(1-x)$ to its exact value adds another uniformly bounded $O(\varrho^2)$ contribution, using $\partial_B\int_0^A\int_0^B(a+b)^{-1}da\,db=\log(1+A/B)$. The endpoint factor $x(1-x)|\log(1-x)|$ is bounded. The expansion remains valid after integration against the Mellin weights, uniformly in a closed disk $|t|\le\delta<1$, because endpoint powers times any fixed logarithmic moment are integrable.

It follows that

\[
\nu_t(1+\varrho)=\varrho\,C(t)+O(\varrho^2),
\qquad
C(t)=\frac1{\mathcal B(t)}\int_0^1h(x)\left(\frac{1-x}{x}\right)^t dx.
\]

Two differentiated beta integrals evaluate this angular factor exactly:

\[
\boxed{
C(t)=\psi(3)-\frac12\left[(1-t)\psi(2-t)+(1+t)\psi(2+t)\right]
=\frac12+\sum_{m\ge1}[\zeta(2m+1)-\zeta(2m)]t^{2m}.
}
\tag{6}
\]

In particular, if $\nu_2=[t^2]\nu_t$,

\[
\boxed{\nu_2(1+\varrho)=(\zeta_3-\zeta_2)\varrho+O(\varrho^2),}
\tag{7}
\]

whose leading coefficient is strictly negative and nonzero. This is the density of the **centered** moment, with the full gamma normalization. It is not a claim that the resulting kinematic function or its derivatives are negative.

## Physical three-rung density has a different order

The exact physical kernel is

\[
H_3(1,1,w)=\int_{A,B>0}\frac{W_2(A,B)}{S}k(1+S,w)\,dA\,dB,
\quad
W_2(A,B)=\int_0^A\!\int_0^B\frac{W(a,b)}{a+b+ab}\,da\,db.
\]

Since $W(a,b)\le(a+b)\log2$, one has $0\le W_2(A,B)\le AB\log2$. In the coordinates of (4), its $q$ density is consequently

\[
\nu_{H_3}(1+\varrho)=O(\varrho^2).
\tag{8}
\]

Equations (7) and (8) cannot be proportional. This difference is a property of the exact integral measures and their first nonzero threshold order, with a controlled remainder; it is not a comparison at a finite numerical point.

## Injectivity and conclusion

The transformation with kernel $k$ is injective on the present signed measures. Indeed,

\[
k(q,w)=\int_0^\infty\frac{d\tau}{(q+\tau)(w+\tau)}.
\]

If two such transforms agree for all $w>0$, uniqueness of the Stieltjes transform first identifies their functions $\int\nu(q)/(q+\tau)dq$, and a second application identifies their $q$ measures. The required weighted absolute integrability follows from the convergent small-strip Mellin moments and the finite physical ladder integral. This is equivalently uniqueness of two successive Laplace transforms. Equality on the interval $0<w<1$ would already imply equality for all positive $w$ by real analyticity.

Therefore

\[
\boxed{[t^2]\mathcal J_W(0,t;1,1,w)
\text{ is not a constant multiple of }H_3(1,1,w).}
\tag{9}
\]

Together with (3), this rigorously excludes identifying the undeformed-$W$ quadratic ray with any same-orientation weight-seven indexed odd-ladder combination, including a proposed physical Catalan completion. A nonzero rescaling of the Mellin parameter or an overall normalization cannot change the threshold order and therefore cannot repair the identification.

The same argument extends immediately to every positive even Mellin degree: the coefficient $\zeta(2m+1)-\zeta(2m)$ in (6) is nonzero, so the fixed-$W$ density remains of first order in $q-1$. The physical ladder of the corresponding higher weight has a strictly higher threshold order, by the ordered-rung recursion. Odd Mellin coefficients vanish on this symmetric line and are not distinguished by this particular test.

The source indexed deformation is thus not represented by leaving the physical rung $W$ fixed and merely inserting the final ratio. Any integral realization of that indexed deformation would require additional changes or compensating terms. No explicit deformed-rung formula is asserted here. For the current pure-basis solve, only $\mathcal J_W(0,0)=H_2$ is an established old-ladder datum; the higher ray coefficients remain candidate functions determined by their own weighted source system and branch transform.

This obstruction is limited to the same-orientation indexed identification. It does not exclude a representation in the full odd hexagon basis, a larger cyclic space with lower-weight products, or relevance of the fixed-$W$ moment to the new four-loop sector. Nor does the sign of the auxiliary density in (7) refute complete monotonicity of the centered moment. Those are different questions.

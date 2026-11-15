# Dirichlet rung factor

Research date: 2026-11-15. The physical-weight Mellin candidate has an exact kinematic Mellin transform equal to the unweighted hexagon transform times a positive Dirichlet expectation of the rung weight. This selects its integral branch and makes the added two-loop structure explicit. It does not identify the candidate with the required amplitude functions. The derivation awaits independent review.

## Weighted family

In the projective section $\alpha_4=1$, use

\[
\mathcal J_W(s,t;u,v,w)=\frac2{D(s,t)}
\int d\mu_\alpha\,
\frac{\alpha_1^s\alpha_3^t\alpha_5^{-s-t}}
{F^3}\,
W(1/\alpha_3,1/\alpha_5),
\]

where $D(s,t)=\Gamma(1+s)\Gamma(1+t)\Gamma(1-s-t)$ and $W$ is the established positive first rung weight. At $s=t=0$ this is the physical scalar odd two-loop ladder in [the projective lift](../hexagon-weight.md).

Let $\widehat{\mathcal J}(a,b,c;s,t)$ be the exact gamma product in [the unweighted Mellin transform](../joint-mellin/mellin-barnes.md). Set

\[
A=a+s+t,\qquad B=b-t,\qquad C=1-a-b.
\]

Then

\[
\boxed{
\int_{u,v,w>0}u^{a-1}v^{b-1}w^{c-1}
\mathcal J_W(s,t;u,v,w)\,du\,dv\,dw
=\widehat{\mathcal J}(a,b,c;s,t)\,\mathcal R(A,B,C),
}
\]

\[
\boxed{
\mathcal R(A,B,C)=
\frac{\Gamma(A+B+C)}{\Gamma(A)\Gamma(B)\Gamma(C)}
\int_{p,q\ge0,\ p+q\le1}
p^{A-1}q^{B-1}r^{C-1}
W(r/p,r/q)\,dp\,dq,
\quad r=1-p-q.
}
\]

For positive real $A,B,C$, this is the expectation of $W(r/p,r/q)$ under a Dirichlet probability law. In particular $\mathcal R>0$.

## Derivation and convergence

Repeat the kinematic and projective integrations in the unweighted proof. The factor $W(1/\alpha_3,1/\alpha_5)$ is independent of $u,v,w,\alpha_2,\alpha_6,\alpha_1$, so it passes through those integrations unchanged. Their last unweighted Dirichlet integral is replaced by

\[
\int_{y,z>0}y^{A-1}z^{B-1}(1+y+z)^{-A-B-C}
W(1/y,1/z)\,dy\,dz.
\]

The substitution $p=y/(1+y+z)$, $q=z/(1+y+z)$ gives the displayed expectation. Dividing by the unweighted beta integral supplies its gamma prefactor. Thus the original gamma normalization and every branch constant remain fixed.

The same strict Mellin strip as in the unweighted transform suffices in a smaller neighborhood of $s=t=0$. The elementary bound

\[
0\le W(1/y,1/z)
\le\log(1+1/y)\log(1+1/z)+\zeta_2
\]

adds at most logarithmic powers to the Dirichlet endpoints. Positive real parts of $A,B,C$ make all fixed logarithmic moments integrable. This also justifies fixed parameter derivatives and analyticity on compact substrips. No divergent endpoint is replaced by its formal point value.

## Role in the new kernel problem

Unlike the homogeneous one-loop joint family, this transform contains the nonconstant rung factor $\mathcal R$. Its parameter derivatives encode correlations between the rung and logarithmic insertions. The [weighted Horn source identities](../physical-log-moment.md) are the differential counterpart of this extra factor.

The transform provides a controlled route to boundary constants or contiguous relations for a future pure-basis identification. It does not prove that $\mathcal R$ reduces to a chosen combination of polygamma functions, nor that the degree-two logarithmic moments carry the amplitude's nonzero primitive witness. Those are concrete remaining tests. The positivity of the raw physical-weight square moments is compatible with this representation and is separate from identifying their full normalized function content.

# Reflection of the weighted moment

Research date: 2026-11-15. The physical weighted family has an exact reflection relating its two Mellin directions. This provides finite coefficient constraints without identifying either direction with an indexed ladder.

## Integral identity

In the projective representation, interchange $\alpha_3\leftrightarrow\alpha_5$ and $\alpha_2\leftrightarrow\alpha_6$. The polynomial $F$ then interchanges $u,v$ and leaves $w$ unchanged. The physical rung arguments $\alpha_4/\alpha_3$ and $\alpha_4/\alpha_5$ interchange, so their symmetric weight $W$ is unchanged. The odd-parameter factor transforms as

\[
\alpha_1^s\alpha_3^t\alpha_5^{-s-t}
\longmapsto
\alpha_1^s\alpha_3^{-s-t}\alpha_5^t.
\]

The gamma normalization is also invariant under $(s,t)\mapsto(s,-s-t)$. Thus on the original positive branch,

\[
\boxed{
H(s,t;u,v,w)=H(s,-s-t;v,u,w),
\qquad H=\mathcal J_W.
}
\tag{1}
\]

This is a change of variables in a convergent integral, so it also holds for every fixed Mellin derivative. Multiplication by the positive branch of $\sqrt\Delta$ preserves the same reflection.

## Coefficient constraint

Write $h_{pq}=[s^pt^q]H$ and let $\mathsf R f(u,v,w)=f(v,u,w)$. Coefficient extraction gives

\[
\boxed{
h_{pq}=\sum_{m=0}^{p}
(-1)^{p+q-m}\binom{p+q-m}{q}
\mathsf R h_{m,p+q-m}.
}
\tag{2}
\]

In particular,

\[
\mathsf R h_{00}=h_{00},\qquad
\mathsf R h_{01}=-h_{01},\qquad
\mathsf R(h_{10}-\tfrac12h_{01})=h_{10}-\tfrac12h_{01},
\]

\[
\mathsf R h_{02}=h_{02},\qquad
\mathsf R(h_{11}-h_{02})=-(h_{11}-h_{02}),
\]

\[
\mathsf R(h_{20}-\tfrac12h_{11})=h_{20}-\tfrac12h_{11}.
\tag{3}
\]

An equivalent centered parameter $\tau=t+s/2$ makes the reflection simply $\tau\mapsto-\tau$. The coefficient of $s^p\tau^q$ is therefore symmetric in $u,v$ for even $q$ and antisymmetric for odd $q$.

These identities can narrow a necessary pure-basis ansatz or check an integral-derived representation. They impose no purity assumption themselves and do not fix the remaining symmetric or antisymmetric functions.

## First-moment origin data

The exact [Dirichlet rung factor](dirichlet-source.md) has leading pole $1/(AB)$ as $A,B,s\to0$, with $T=1+s$. Multiplying the leading unweighted gamma product gives

\[
\widehat H\big|_{\text{highest pole}}
=\frac1{abc(a+s+t)^2(b-t)^2(c-s)}.
\]

Terms involving positive-weight zeta constants or less singular poles affect lower logarithmic degrees. With $\ell_u=-\log u$ and cyclic definitions, direct first-order coefficient extraction and inverse Mellin transformation therefore give

\[
\boxed{
(\sqrt\Delta\,h_{10})\big|_{\mathrm{LP},\deg\log=6}
=-\frac16\ell_u^3\ell_v^2\ell_w
+\frac18\ell_u^2\ell_v^2\ell_w^2,
}
\]

\[
\boxed{
(\sqrt\Delta\,h_{01})\big|_{\mathrm{LP},\deg\log=6}
=\frac16\ell_u^2\ell_v^2\ell_w(\ell_v-\ell_u).
}
\tag{4}
\]

Here multiplication by $\sqrt\Delta=1+O(u+v+w)$ does not change the leading-power logarithm. For example, the Mellin poles for $h_{10}$ are $-2/(a^4b^3c^2)+1/(a^3b^3c^3)$; factorials from inversion give the displayed coefficients. Equation (4) satisfies the reflection constraints directly and supplies physical leading data for a finite ansatz. As the [aligned quadratic example](aligned.md) demonstrates, matching only these highest logarithms would still not prove a full-function identity.

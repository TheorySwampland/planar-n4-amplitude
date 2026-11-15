# Period-free zero-mode identity

The normal-ordered momentum and scalar density prefactor act trivially on the pure-\(X\) part of the all-log word primitive. This is an exact formal Lagrange-inversion identity:

\[
\boxed{
\sum_{j\ge0}\frac{g^j}{j!}\mathsf M_X^j
\left[
z_g(X)^j\,X\,\frac{(1-z_g(X)^2)^2}{1+z_g(X)^2}
\right]=X,
}
\tag{1}
\]

where

\[
z_g(X)=\frac{\sqrt{1+4g^2X^2}-1}{2gX},
\qquad
\mathsf M_X=\text{shuffle multiplication by }X.
\]

Equation (1) is a word-algebra statement. It does not independently identify the physical BFKL zero-spin contour or remove a contour contact.

## Reduction

When the Riccati generator is specialized to \(Q=X\), every higher-time derivative vanishes. The heat operator in [period-free-bes.md](period-free-bes.md) therefore acts as the identity. The two left/right variables coincide, so its density prefactor reduces to

\[
F_{\rm diag}(X)=\frac{(1-z_g(X)^2)^2}{1+z_g(X)^2}.
\]

The momentum factor in the completed primitive contains \((g/2)^j\), because \(\mathcal C(X)=2X\). Its diagonal left/right sum is \(2z_g(X)\), leaving precisely (1). The shuffle multiplications remain outside the concatenation multipliers. Commuting them through would change the result.

## Formal inversion

Represent a one-letter concatenation series by an ordinary formal variable \(x\). The shuffle operator acts on monomials as

\[
\mathsf M_x x^n=(n+1)x^{n+1},
\qquad
\mathsf M_x^j f(x)=x^j\frac{d^j}{dx^j}[x^j f(x)].
\]

Put

\[
f(x)=x\frac{(1-z_g(x)^2)^2}{1+z_g(x)^2},
\qquad \phi(x)=xz_g(x).
\]

The left side of (1) is

\[
\left.
\sum_{j\ge0}\frac{t^j}{j!}\frac{d^j}{dx^j}
[\phi(x)^j f(x)]\right|_{t=gx}.
\]

The Lagrange–Bürmann identity, applied with \(t\) independent of \(x\) until the final substitution, gives

\[
\sum_{j\ge0}\frac{t^j}{j!}
\frac{d^j}{dx^j}[\phi(x)^j f(x)]
=\frac{f(w)}{1-t\phi'(w)},
\qquad w=x+t\phi(w).
\tag{2}
\]

All series have a unique formal branch at \(g=t=0\). The algebraic relation

\[
gw=\frac{z_g(w)}{1-z_g(w)^2}
\]

and \(t=gx\) solve (2) explicitly:

\[
z_g(w)=gx,\qquad
w=\frac{x}{1-g^2x^2}.
\]

Moreover

\[
\phi'(w)=\frac{2z_g(w)}{1+z_g(w)^2}.
\]

Hence

\[
f(w)=x\frac{1-g^2x^2}{1+g^2x^2},
\qquad
1-gx\phi'(w)=\frac{1-g^2x^2}{1+g^2x^2},
\]

and their ratio is \(x\), proving (1) at every order.

The [period-free BES certificate](period-free-bes.json) includes a finite expansion check of the actual normal-ordered shuffle expression. The unrestricted result follows from (2), not from that finite check.

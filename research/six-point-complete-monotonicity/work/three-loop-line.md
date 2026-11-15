# Three-loop boundary line

The exact restriction to $(u,1,1)$ supplies a useful boundary condition for the three-loop problem. The function $-\mathcal E^{(3)}(u,1,1)$ has every required **nonzero pure derivative sign** for $0<u<1$. Its value at $u=1$ is negative, so this is not a claim of complete monotonicity including the value on that line. The line lies outside the target region $P$; its role is to support a future transport argument once interior mixed-derivative signs are established.

The full proof is in [the coefficient certificate note](three-loop-line/proof.md). It treats the infinite Taylor tail analytically and checks only the remaining 63 coefficients by exact arithmetic and rigorous zeta bounds. The new derivation awaits independent review.

## Exact restriction

Let $z=1-u$ with $v=w=1$. Use the coproduct convention $dG=\sum_\ell G^\ell\,d\log\ell$ in the [versioned research input](three-loop.md). Taking the smooth Euclidean limit of the ordinary derivative formula gives

\[
\frac{d}{dz}G(1-z,1,1)
=\frac{G^{1-u}+2G^{y_u}-G^{y_v}-G^{y_w}}{z}
+\frac{-G^u+G^{y_u}}{1-z}.
\]

Both numerator functions have lower weight. The coefficient of the constant HPL in the first numerator vanishes, so there is no forbidden $\log z$ term at $z=0$. Starting from the supplied values at $(1,1,1)$, integration simply prepends $0$ or $1$ to each lower-weight HPL word. This reconstructs the entire restriction by exact rational algebra, with zeta-valued constants carried symbolically.

[derive.py](three-loop-line/derive.py) applies this recurrence to the 216 states of the weight-at-most-six coproduct system. The portable [system data](three-loop-scan/system.json) come from the unchanged author file, extracted by [extract.wl](three-loop-scan/extract.wl). The resulting exact expressions, including the task's factor $2^{-L}$, are saved in [hpl.json](three-loop-line/hpl.json).

## Certificate

For $F(z)=-\mathcal E^{(3)}(1-z,1,1)$, the constant is

\[
F(0)=-\frac{59}{15}\zeta_2^3-\zeta_3^2.
\]

The HPL expression has a single negative nonconstant term, $-11\zeta_2^2H_{11}(z)/10$. Its contribution is dominated coefficientwise by explicitly selected positive HPL terms for every Taylor degree $n\ge64$; the proof gives a positive lower bound of the form $c/n$. The remaining degrees $1\le n\le63$ are certified exactly. Thus $[z^n]F(z)>0$ for all $n\ge1$, and convergence of the HPL series on $|z|<1$ proves every positive-order derivative inequality.

Run from the repository root:

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/three-loop-line/derive.py
uv run --with sympy research/six-point-complete-monotonicity/work/three-loop-line/certificate.py
```

[certificate.json](three-loop-line/certificate.json) records the exact finite-check results and the analytic tail bound. The earlier failed allocation search is retained only as exploratory provenance. Neither a finite Taylor scan nor the signs of the raw HPL coefficients alone are the proof.

## Remaining requirement

The two-loop method used mixed-derivative signs to transport pure derivative signs from this boundary line into the cube. That interior input is still missing at three loops. The present result supplies the boundary component of that method and does not assert positivity of the three-loop value, a full three-variable theorem, or any higher-loop induction.

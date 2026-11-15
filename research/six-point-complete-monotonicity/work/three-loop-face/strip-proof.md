# First normal derivative proof

Status: a new all-order boundary derivative result for the actual noncosmic amplitude. The proof establishes every signed derivative with index $(i,1,0)$ at $(u,1,1)$, for $i\ge0$ and $0<u<1$. It does not establish all mixed derivatives at a general point $(u,v,1)$. The derivation has not been independently reviewed.

## Exact restriction

Let

$$
F(x,y)=-\mathcal E^{(3)}(1-x,1-y,1),\qquad
g(x)=[y]F(x,y).
$$

The radial coproduct construction in [derive.py](derive.py) gives an exact finite iterated-integral representation of $F$. Extracting the coefficient of $y$ gives

$$
g(x)=\frac{C(x)}x+B(x),
$$

where all HPLs below have argument $x$, and $q=\zeta_2$, $s=\zeta_3$, $r=\zeta_4=2q^2/5$:

$$
C=\frac q4H_1+\left(\frac q4-\frac18\right)H_{101}
+\frac18(H_{11001}+H_{11011}+H_{10001}+H_{10011}-H_{10101}),
$$

$$
\begin{aligned}
B={}&q^2+\frac q4+\frac32
+\frac{21q^2}{10}H_1
+\left(\frac q2+\frac18\right)H_{11}
-\frac q4H_{01}-\frac{3q}4H_{101}
+\frac{3q}4H_{111}+\frac38H_{1111}\\
&+\frac18(H_{001}+H_{011}-H_{0001}-H_{0011}+H_{0101}+H_{1101})\\
&-\frac14(H_{10001}+H_{10011}+H_{11001}+H_{11011})
-\frac38(H_{10111}+H_{11101}).
\end{aligned}
$$

These expressions are retained in [strip.json](strip.json). The following derivation of them avoids numerical differentiation. For a radial word containing exactly one letter $2$, write it as $p2q$ with $p,q$ binary words. Then

$$
x[y]G_{p2q}(x,y)=I_p\int_0^x H_q(t)\,dt,
$$

where $I_0$ and $I_1$ are the ordinary HPL integration operators. Integration of the tail is elementary by parts:

$$
J_\emptyset=x,\qquad
J_{0q}=xH_{0q}-J_q,\qquad
J_{1q}=(x-1)H_{1q}+J_q.
$$

Subsequent $I_0,I_1$ operations preserve the form $\sum_w(a_w+b_wx)H_w$. The exact computation is [strip.py](strip.py).

## Coefficientwise bound

Write $A\succeq B$ when every Taylor coefficient of $A-B$ at zero is nonnegative. If $H_w$ has nonnegative coefficients and finite value $M=H_w(1)$, then

$$
H_{1w}\preceq M H_1.
$$

Indeed, its coefficient of $x^n$ is $n^{-1}\sum_{k=0}^{n-1}[x^k]H_w$, which is bounded by $M/n$. Prepending any common binary word preserves this inequality. The convergent endpoint values used here are

$$
H_{01}(1)=q,\quad H_{001}(1)=H_{011}(1)=s,
$$

$$
H_{0001}(1)=H_{0111}(1)=r,\quad
H_{0011}(1)=r/4,\quad H_{0101}(1)=3r/4.
$$

They are the elementary weight-at-most-four multiple-zeta evaluations, obtained from the HPL shuffle/stuffle identities and duality. Also, directly from coefficients,

$$
H_1\succeq H_{01},\qquad
H_{001}\succeq H_{0001},\qquad
H_{011}\succeq H_{0011}.
$$

The tail bound gives

$$
\begin{gathered}
H_{10101}\preceq\tfrac34rH_1,\quad
H_{101}\preceq qH_1,\quad
H_{10001}\preceq rH_1,\quad
H_{10011}\preceq\tfrac14rH_1,\\
H_{11001},H_{11011}\preceq sH_{11},\quad
H_{10111}\preceq rH_1,\quad
H_{11101}\preceq qH_{111}.
\end{gathered}
$$

Consequently,

$$
C\succeq
\left(\frac q4-\frac{3r}{32}\right)H_1
+\left(\frac q4-\frac18\right)H_{101}
+\frac18(H_{11001}+H_{11011}+H_{10001}+H_{10011}),
$$

and

$$
\begin{aligned}
B\succeq{}&q^2+\frac q4+\frac32
+\left(\frac{43q^2}{40}-\frac q4\right)H_1
+\left(\frac{q-s}{2}+\frac18\right)H_{11}\\
&+\frac{3q}{8}H_{111}+\frac38H_{1111}
+\frac18(H_{0101}+H_{1101})\\
&+\frac18(H_{001}-H_{0001})
+\frac18(H_{011}-H_{0011}).
\end{aligned}
$$

Every displayed coefficient is positive: $q>1$, $q>s$, and $q>r$ follow directly from the defining zeta series. Every displayed difference is coefficientwise nonnegative. Hence $C$ and $B$ have nonnegative Taylor coefficients. Since $C(0)=0$, division by $x$ simply shifts its coefficient sequence, so $g=C/x+B$ also has nonnegative coefficients. In fact they are strictly positive because the positive constant and $H_1$ terms already supply every degree.

## Derivative conclusion

Convergence of these HPL series for $|x|<1$ permits arbitrary termwise differentiation. Therefore

$$
\boxed{
(-1)^{i+1}\partial_u^i\partial_v
[-\mathcal E^{(3)}](u,1,1)>0
\qquad(i\ge0,\ 0<u<1).
}
$$

This includes the mixed derivatives for every $i\ge1$ and, by permutation symmetry, the analogous first-normal-derivative strips on the other boundary lines. It does not control second or higher normal derivatives at those lines, or finite displacements into the face.

[strip-certificate.py](strip-certificate.py) checks the exact decomposition into the displayed positive HPL terms and proved gaps, with rational zeta enclosures for its positive scalar coefficients. The [certificate](strip-certificate.json) records that finite identity; no Taylor cutoff is involved in the proof.

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/three-loop-face/derive.py
uv run --with sympy research/six-point-complete-monotonicity/work/three-loop-face/strip.py
uv run --with sympy research/six-point-complete-monotonicity/work/three-loop-face/strip-certificate.py
```

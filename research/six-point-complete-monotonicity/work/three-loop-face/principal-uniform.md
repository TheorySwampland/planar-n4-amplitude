# Uniform principal-part positivity

Status: the 53-term tensor-HPL principal generating function is proved coefficientwise positive for **all** mixed Taylor indices, with a uniform positive reserve. This is a new exact result, not an extrapolation from a finite scan. It does not by itself settle the lower-polynomial remainder or the full face theorem. The derivation awaits independent review.

## Claim

Let $S(x,y)$ be the finite tensor expression in [top-normal-tensor.json](top-normal-tensor.json). It is the part depending nontrivially on $x$ in the generating function of the all-normal-order principal terms $A_j(x)$, as defined in [normal-family.md](normal-family.md):

$$
S(x,y)=\sum_{j\ge1}\bigl(A_j(x)-A_j(0)\bigr)y^j.
$$

Write $A\succeq B$ for coefficientwise nonnegativity of $A-B$ at $(x,y)=(0,0)$. Then

$$
\boxed{S(x,y)\succeq\frac{16739}{48000}H_1(x)H_1(y).}
$$

In particular, for every $i,j\ge1$,

$$
[x^iy^j]S\ge\frac{16739}{48000\,ij}>0.
$$

Consequently, every positive-order derivative of every nonconstant principal normal term has its required sign. More quantitatively,

$$
A_j(x)-A_j(0)\succeq\frac{16739}{48000j}H_1(x)
\qquad(j\ge1).
$$

All series converge on $|x|,|y|<1$, so these coefficient bounds imply the corresponding derivative inequalities throughout that bidisk's positive real part.

## Harmonic coefficient notation

For a composition $\boldsymbol a=(a_1,\ldots,a_d)$, use the strict finite harmonic sum

$$
H_N(\boldsymbol a)=\sum_{N\ge n_1>\cdots>n_d\ge1}
\frac1{n_1^{a_1}\cdots n_d^{a_d}},\qquad H_N(\emptyset)=1.
$$

The coefficient rule for an HPL is

$$
n[x^n]H_{0^{a_1-1}1\cdots0^{a_d-1}1}(x)
=n^{1-a_1}H_{n-1}(a_2,\ldots,a_d).
$$

Fix arbitrary $i,j\ge1$. For the $x$ index, abbreviate

$$
\begin{aligned}
h_x&=H_{i-1}(1),&b_x&=H_{i-1}(2),&c_x&=H_{i-1}(3),&d_x&=H_{i-1}(4),\\
e_x&=H_{i-1}(1,1),&f_x&=H_{i-1}(1,1,1),&p_x&=H_{i-1}(2,1),&r_x&=H_{i-1}(1,2,1).
\end{aligned}
$$

Use the same symbols with subscript $y$ at cutoff $j-1$. Let $q=\zeta_2$, $s=\zeta_3$, and $\rho=\zeta_4=2q^2/5$. All finite harmonic quantities are nonnegative, and

$$
b_x,b_y\le q,\quad c_x,c_y\le s,\quad d_x,d_y\le\rho,
\quad p_x,p_y\le\zeta(2,1)=s.
$$

The last endpoint identity is Euler's weight-three multiple-zeta identity, already used in the normal-strip bounds.

## Exact cancellation

Partition the 53 tensor terms into those whose two words both begin with $1$, and those with at least one leading $0$. Normalize the coefficient by $ij$:

$$
P_{ij}=ij[x^iy^j]S=K_{ij}+R_{ij}.
$$

The three finite stuffle identities needed to simplify $K$ are

$$
H_N(1,2)+H_N(2,1)=H_N(1)H_N(2)-H_N(3),
$$

$$
H_N(1,3)+H_N(3,1)=H_N(1)H_N(3)-H_N(4),
$$

$$
H_N(1,1,2)+H_N(1,2,1)+H_N(2,1,1)
=H_N(1,1)H_N(2)-H_N(1)H_N(3)+H_N(4).
$$

They give the exact identity

$$
\begin{aligned}
K_{ij}={}&\frac{21q^2}{10}-\frac{3q}{4}(b_x+b_y)-\frac38(d_x+d_y)\\
&+\frac38(e_x+e_y)(2q-b_x-b_y)\\
&+h_xh_y\left(\frac{b_x+b_y}{2}-\frac q4\right)
-\frac14\left[h_x(c_y+p_y)+h_y(c_x+p_x)\right]\\
&+\frac38(f_xh_y+h_xf_y)
+\frac18h_xc_x+\frac14h_yc_y+\frac18r_x+\frac14r_y.
\end{aligned}
$$

The nonnegative term

$$
\frac38(e_x+e_y)(2q-b_x-b_y)
$$

is the crucial cancellation. Bounding its constituent HPLs separately by their endpoint zeta values loses the correlation between the large harmonic sums and the positive tails. The identity retains that correlation exactly before dropping any nonnegative term.

The leading-zero part has only three negative terms. All its other terms are manifestly nonnegative, so

$$
R_{ij}\ge-\frac{q}{4ij}-\frac1{8i^3j}-\frac{h_x}{8i^2j}.
$$

The exact decomposition, including the list of positive leading-zero terms, is checked in [principal-uniform.py](principal-uniform.py) and recorded in [principal-uniform.json](principal-uniform.json).

## Bulk index bound

Suppose $i,j\ge2$. Then $h_x,h_y,b_x,b_y,c_x,c_y\ge1$. The first line of $K$ is bounded below by

$$
\frac{21q^2}{10}-\frac{3q}{4}(2q)-\frac38(2\rho)
=\frac{3q^2}{10}.
$$

Dropping the explicitly nonnegative harmonic-tail term, the $f$ terms and the $r$ terms, and bounding $c_x+p_x,c_y+p_y\le2s$, gives

$$
K_{ij}\ge\frac{3q^2}{10}
+ch_xh_y-dh_x-eh_y,
$$

where

$$
c=1-\frac q4,\qquad d=\frac s2-\frac18,
\qquad e=\frac s2-\frac14.
$$

The elementary bounds $q<5/3$ and $s<5/4$ imply $c>d$ and $c>e$. Hence the polynomial $ch_xh_y-dh_x-eh_y$ is increasing in each variable on $h_x,h_y\ge1$ and is minimized at $(1,1)$. Therefore

$$
K_{ij}\ge\frac{3q^2}{10}+\frac{11}{8}-\frac q4-s.
$$

Also $h_x\le i-1$ and $(i-1)/i^2\le1/4$. Since $i,j\ge2$,

$$
R_{ij}\ge-\frac q{16}-\frac1{128}-\frac1{64}.
$$

Combining them yields

$$
P_{ij}\ge\frac{3q^2}{10}+\frac{173}{128}-\frac{5q}{16}-s.
$$

Now use the deliberately coarse rational bounds $8/5<q<5/3$ and $s<5/4$:

$$
\boxed{P_{ij}>\frac{16739}{48000}>0\qquad(i,j\ge2).}
$$

These zeta bounds follow from the integral test. For example, the sum through $n=5$ plus the lower tail integral from $6$ gives $q>8/5$, while the upper tail integral from $5$ gives $q<5/3$. For $s$, the sum through $n=2$ plus the upper tail integral from $2$ is $5/4$.

## Boundary index bound

If $i=1$ or $j=1$, the corresponding finite harmonic sums vanish. In the exact identity for $K$, all non-baseline surviving terms are nonnegative. Consequently,

$$
K_{ij}\ge\frac{21q^2}{10}-\frac{3q^2}{4}-\frac{3\rho}{8}
=\frac{6q^2}{5}.
$$

For the rational part, use $ij\ge1$, $i^3j\ge1$, and $h_x/i^2\le1/4$ to obtain

$$
R_{ij}\ge-\frac q4-\frac5{32}.
$$

It follows that

$$
\boxed{P_{ij}>\frac{29989}{12000}>0
\qquad(i=1\text{ or }j=1).}
$$

This is stronger than the common bulk bound, completing the uniform coefficient theorem.

## Certificate and scope

Run

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/three-loop-face/principal-uniform.py
```

The script checks the 53-term coefficient identity after finite stuffle reductions, verifies that the leading-zero remainder has precisely the three stated negative terms, and checks the rational inequalities and source hash. There is no finite-index scan or asymptotic extrapolation in this certificate.

The principal normal family is therefore fully controlled, with the explicit reserve $16739/(48000j)H_1(x)$ at every normal order. Within this decomposition, the lower-polynomial normal remainder is not controlled separately; its negative part could instead be bounded by this reserve. The subsequent [uniform face proof](face-uniform.md) resolves the full mixed face theorem by bounding the complete radial combination, without needing that additional comparison.

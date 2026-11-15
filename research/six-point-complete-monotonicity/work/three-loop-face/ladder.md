# Even-ladder face reduction

Status: exact component reduction derived 2026-11-15, pending independent review. This gives a reusable separable formula for the physical double pentaladder on $w=1$. It also proves that neither sign of its mixed derivative is uniformly positive on the full unit square. It is not a counterexample to the actual amplitude $-\mathcal E^{(3)}$.

## Source and alphabet

The source is the already retained author file [omega.tex](../two-loop/source/1806.01361v2/omega.tex) for arXiv:1806.01361v2, specifically the coproduct recursion in equations labeled `Omega space`, `Omega space remaining`, and the Catalan reconstruction `IntegralsInBasis`.

On $w=1$, choose the smooth parity branch $\sqrt\Delta=u-v$. The singular $y$ letters satisfy, at the level of tangential logarithmic differentials,

$$
d\log y_u+d\log y_v
=d\log u-d\log v-d\log(1-u)+d\log(1-v),
$$

$$
d\log y_w=d\log(1-u)-d\log(1-v).
$$

For the physical even ladder, the exact coproduct identities are $\Omega^{y_u}=\Omega^{y_v}$ and $\Omega^{y_w}=0$. Hence the apparent $u-v$ letter cancels. More generally, on this face the enveloping functions have $\kappa_n=-\widetilde\kappa_n$; their two $y_u,y_v$ coproducts coincide there as well. The entire restricted ladder recursion therefore closes on tensor products of one-variable HPLs with arguments $1-u$ and $1-v$.

The script [ladder.py](ladder.py) implements that restricted exact recursion through weight six. It integrates the $u$ derivative and then supplies the $u=1$ boundary function by integrating the $v$ derivative; constants come from the source's values at $(1,1,1)$. It reconstructs the physical ladders with

$$
\Omega^{(L)}=\sum_{r=0}^{L-1}(-1/4)^r C_r\Omega_{2r}^{(L-r)}.
$$

The exact tensor-HPL coefficients are stored in [ladder.json](ladder.json). The two-loop result recovers the established mixed part $A_2(u)A_2(v)$.

## Three-loop factorization

All HPLs in the following definitions have argument $1-x$:

$$
A_2(x)=H_{01}+H_{11}=-\operatorname{Li}_2(1-1/x),
$$

$$
A_3(x)=H_{001}+H_{011}+H_{101}+H_{111}
=-\operatorname{Li}_3(1-1/x),
$$

$$
B_4(x)=H_{0001}+H_{0011}+H_{1001}+H_{1011}.
$$

The exact restricted physical ladder has the form

$$
\boxed{
\Omega^{(3)}(u,v,1)
=A_3(u)A_3(v)-B_4(u)A_2(v)-A_2(u)B_4(v)
+U_6(u)+U_6(v)-10\zeta_6,
}
$$

where the complete univariate function $U_6$ is given in the saved tensor-HPL file. Its explicit form is irrelevant for any derivative involving both $u$ and $v$. The factorization is an identity of the full function restricted to this face, including beyond-symbol constants in the omitted univariate sector.

Set

$$
t_x=-\log x,\qquad C_3(x)=H_{001}(1-x)+H_{011}(1-x).
$$

The defining HPL derivatives give

$$
-A_2'(x)=\frac{t_x}{x(1-x)},\qquad
-A_3'(x)=\frac{A_2(x)}{x(1-x)},\qquad
-B_4'(x)=\frac{C_3(x)}{x(1-x)}.
$$

Therefore

$$
\boxed{
\partial_u\partial_v\Omega^{(3)}(u,v,1)
=\frac{A_2(u)A_2(v)-C_3(u)t_v-t_uC_3(v)}
{uv(1-u)(1-v)}.
}
$$

This reduces the mixed derivative of this physical component to products of one-variable functions. It can be combined with other amplitude contributions without a new two-variable transcendental evaluator.

## Sign change of the isolated component

At $u,v\to1$, all of $t_x,A_2(x),C_3(x)$ are $1-x+O((1-x)^2)$. Consequently,

$$
\partial_{uv}\Omega^{(3)}(1,1,1)=-1.
$$

Near the double origin, $A_2(x)=\tfrac12t_x^2+\zeta_2+o(1)$ and $C_3(x)\to2\zeta_3$. Thus, for example on $u=v=x\to0^+$,

$$
\partial_{uv}\Omega^{(3)}(x,x,1)
\sim\frac{t_x^4}{4x^2}>0.
$$

So the isolated physical even ladder changes the sign of its mixed derivative inside the unit square. Its opposite sign also fails uniformly. This rules out a face proof based on assigning a single sign to every even-ladder component, but does not exclude a positive combination after the actual amplitude terms are assembled.

## Rung-integrand obstruction

The positive rung measure in [the physical odd-ladder proof](../physical-ladder.md) does not automatically fix this even face problem. After all rungs are composed, let

$$
X=1+uA,\qquad Y=1+vB,\qquad q=XY,
$$

where $A,B>0$ depend only on the rung parameters. At original $w=1$, only the seed terms $\log U\log V$ and $\operatorname{Li}_2(1-W)$ contain both $u$ and $v$. Their mixed derivative is

$$
\frac1{uvq}
+AB\frac{(q-1)/q-\log q}{(q-1)^2}.
$$

For $A,B\to\infty$ with fixed external $u,v$, this behaves as $(1-\log q)/(uvq)<0$. Hence the same positive rung measure can still multiply a signed differentiated seed. The odd-ladder proof works because a derivative in the distinguished variable removes all other seed terms; that simplification is absent here.

The single-pentaladder formula in arXiv:2012.13094v3,

$$
\Psi_L(u,v,1)=(-1)^{L+1}
\operatorname{Li}_L(1-1/u)\operatorname{Li}_L(1-1/v),
$$

concerns a different integral family and cannot replace the double pentaladder in the amplitude.

## Reproduction and remaining task

Run

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/three-loop-face/ladder.py
```

The actual face amplitude still requires combining this sector with the cyclicly oriented ladders and the explicit lower-weight counterterm. The separable formula above is a concrete input to that task; it does not establish the amplitude's mixed derivative signs by itself.

# Bilocal symbol chain rule

The bilocal chain rule used in [leading-log-sewing.md](leading-log-sewing.md), equation (8), survives the focused first- and second-moment check. Its validity depends on the symbol-order convention for the one-variable iterated integrals. In that convention,

\[
dH_{wa}(z)=H_w(z)\,d\log a(z),
\qquad X(z)=\log\frac{1-z}{z},\quad Z(z)=\log z.
\tag{1}
\]

The standard HPL index convention differentiates the first letter instead; applying that convention to the same written word gives a different bilocal function. The physical word Hamiltonian in [ope-word-hamiltonian.md](ope-word-hamiltonian.md) uses (1).

## Exact pairing

For a free word \(w\), define

\[
T_w(p,q)=\sum_{w=rs}H_r(p)H_{\operatorname{rev}s}(q).
\]

Choose a marked occurrence \(w=r a s\). The \(p\) derivative at the cut \((ra)|s\) contributes

\[
H_r(p)H_{\operatorname{rev}s}(q)\,d\log a(p).
\]

The \(q\) derivative at the adjacent cut \(r|(as)\) contributes

\[
H_r(p)H_{\operatorname{rev}s}(q)\,d\log a(q),
\]

because \(\operatorname{rev}(as)=\operatorname{rev}(s)a\). Their coefficient is identical without setting \(p=q\). Summing all marked occurrences proves

\[
\boxed{dT_w=\sum_{w=ras}H_r(p)H_{\operatorname{rev}s}(q)
\bigl(d\log a(p)+d\log a(q)\bigr).}
\tag{2}
\]

This is precisely the free-letter variation evaluated bilocally. On the sewing curve \(p=x/(a+x)\), \(q=1/(1+ax)\),

\[
dX(p)=-dx/x,\qquad dX(q)=dx/x,
\]

so the complete \(X\) contribution vanishes before any evaluation of its coefficient. No equality of unequal-prefix iterated integrals is being assumed.

## First moment

Write \(q_k=\partial_t^kQ(0)\) and \(a_k=\partial_t^k\mathscr A(0)\). The first terms are

\[
q_1=XZ+ZX+2ZZ,\qquad a_1=\tfrac12X+Z.
\]

Equation (2), or direct differentiation of all cuts, gives

\[
dT_{q_1}=(Z_p+Z_q)(dX_p+dX_q)
+(X_p+X_q+2Z_p+2Z_q)(dZ_p+dZ_q).
\]

Along the curve this becomes \(2(a_1(p)+a_1(q))(dZ_p+dZ_q)\), exactly the first derivative in \(t\) of the claimed primitive.

## Second moment

The Riccati and unit equations give

\[
\begin{aligned}
q_2={}&\tfrac12XXZ+XZX+\tfrac12ZXX
+2XZZ+2ZXZ+2ZZX+4ZZZ,\\
a_2={}&\tfrac14XX+XZ+ZX+2ZZ.
\end{aligned}
\]

Put \(H_{w,p}=H_w(p)\), and likewise at \(q\). Differentiating the displayed \(q_2\) term by term gives

\[
dT_{q_2}=F_X(dX_p+dX_q)+F_Z(dZ_p+dZ_q),
\]

\[
\begin{aligned}
F_X={}&\tfrac12(H_{ZX,p}+H_{ZX,q})+H_{XZ,p}+H_{XZ,q}\\
&+\tfrac12(X_pZ_q+Z_pX_q)
+2(H_{ZZ,p}+H_{ZZ,q}+Z_pZ_q),
\end{aligned}
\]

\[
\begin{aligned}
F_Z={}&\tfrac12(H_{XX,p}+H_{XX,q})
+2(H_{XZ,p}+H_{ZX,p}+H_{XZ,q}+H_{ZX,q})\\
&+4(H_{ZZ,p}+H_{ZZ,q})
+X_pX_q+2X_pZ_q+2Z_pX_q+4Z_pZ_q\\
={}&2\bigl(a_2(p)+a_2(q)+2a_1(p)a_1(q)\bigr).
\end{aligned}
\]

Thus \(F_X\) is not zero, but multiplies the identically vanishing differential \(dX_p+dX_q\). The remaining coefficient is exactly the second derivative in \(t\) of \(2a_t(p)a_t(q)\). This confirms the contested step at \(k=2\) without invoking the \(\delta_ZQ\) factorization.

## Convention limit

Under standard first-letter HPL differentiation, the corresponding word formula instead gives

\[
dT_w=\omega_{w_1}(p)T_{w_2\cdots w_n}
+\omega_{w_n}(q)T_{w_1\cdots w_{n-1}}.
\]

Its \(k=2\) coefficient of \(dX_p=-dX_q\) is

\[
\tfrac12\bigl(T_{ZX}-T_{XZ}\bigr),
\]

which need not vanish. This is the apparent counterexample obtained by reversing the differential convention while keeping the written bilocal word series unchanged. It does not apply to (1). Basepoint periods or branch constants in a concrete realization can only change the corresponding shorter-length terms; equation (2) itself is an exact differential identity whenever (1) holds consistently.

This check addresses only the bilocal primitive. It neither verifies the physical scalar Hamiltonian nor the prefactor reduction, endpoint subtraction, or contact sewing. The new NLL conflict therefore requires investigation of a different step if the stated symbol-order realization is retained.

## Certificate

[bilocal-sewing-chain-rule.py](bilocal-sewing-chain-rule.py) differentiates each cut directly using (1) and compares the result with marked-letter pairing for the displayed \(q_1,q_2\). It stores the exact coefficients in [bilocal-sewing-chain-rule.json](bilocal-sewing-chain-rule.json). This is a focused convention check, not a second review of the sewing theorem.

```sh
uv run research/antipodal-amplitude-duality/work/bilocal-sewing-chain-rule.py
```

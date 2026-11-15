# Three-loop face theorem

Status: **every mixed-derivative sign of the actual three-loop amplitude on the face $w=1$ is proved**. For $0<u,v<1$ and every $i,j\ge1$,

$$
\boxed{(-1)^{i+j}\partial_u^i\partial_v^j
[-\mathcal E^{(3)}](u,v,1)>0.}
$$

The proof uses the fixed noncosmic BDS-like normalization and coupling from the research problem. It does not assert positivity of the value on this face, which lies outside $P$. Its role is to supply mixed boundary data for a bulk transport argument. The new derivations await independent review.

## Uniform proof

The complete argument is [face-uniform.md](three-loop-face/face-uniform.md). Set

$$
F(x,y)=-\mathcal E^{(3)}(1-x,1-y,1).
$$

The proof establishes every mixed Taylor coefficient $[x^iy^j]F>0$, not merely a finite sample. It uses a coefficientwise lower bound on the complete radial-word combination:

$$
\begin{aligned}
F_{\rm mixed}\succeq{}&\frac38\bigl[H_{1111}(x)H_{11}(y)+H_{11}(x)H_{1111}(y)\bigr]
-\frac{\zeta_2}{4}H_{11}(x)H_{11}(y)\\
&-\frac{3\zeta_3}{4}\bigl[H_{11}(x)H_1(y)+H_1(x)H_{11}(y)\bigr]
-\frac{11\zeta_2^2}{40}H_1(x)H_1(y).
\end{aligned}
$$

Writing $h_i=H_{i-1}$ gives the uniform scalar bound

$$
ij[x^iy^j]F\ge
h_ih_j\left[\frac{h_i^2+h_j^2}{16}-\frac{5\zeta_2}{8}\right]
-\frac{3\zeta_3}{4}(h_i+h_j)-\frac{11\zeta_2^2}{40}.
$$

It proves positivity whenever both indices are at least 32, or their maximum is at least 256 and their minimum is at least two. The already-proved first normal family handles minimum index one. Exactly 7,185 index pairs remain after symmetry; every one has a strictly positive directed-integer enclosure in [uniform-certificate.json](three-loop-face/uniform-certificate.json). Their smallest certified lower endpoint exceeds $0.01262780761807552$. This is a bound for that finite region only.

The analytic bounds determine the finite region and cover every index outside it. The finite computation therefore completes an infinite-index proof, rather than treating a derivative cutoff as evidence for the theorem. Convergence on $|x|,|y|<1$ permits arbitrary termwise mixed differentiation.

## Exact radial representation

[derive.py](three-loop-face/derive.py) uses the retained author [coproduct system](three-loop-scan/system.json) and its supplied values at $(1,1,1)$. On $w=1$, choose the analytic parity sheet $\sqrt\Delta=v-u$ and the radial Euler derivative $D=x\partial_x+y\partial_y$. The tangential coproduct becomes

$$
DG=G^{1-u}+G^{1-v}
-\frac{x}{1-x}G^u-\frac{y}{1-y}G^v
+\frac1{1-x}G^{y_u}-\frac1{1-y}G^{y_v}.
$$

This eliminates the apparent $u-v$ singularity from the radial equation. Integrating lower-weight functions constructs a finite sum of iterated integrals with kernels

$$
\omega_0=dt/t,\qquad
\omega_1=x\,dt/(1-tx),\qquad
\omega_2=y\,dt/(1-ty).
$$

Each word has nonnegative Taylor coefficients. The exact amplitude [radial.json](three-loop-face/radial.json) has 343 word terms, including 262 mixed words and 64 negative mixed word coefficients. Its pure-color restriction matches the existing line HPL expression, and its coefficients are exactly symmetric under exchange of the two colors. The proof groups the signed amplitude combination; it does not infer positivity from raw word coefficients.

## Normal-family result

The following additional results retain information useful beyond the uniform proof:

| Family | Result | Derivation |
| --- | --- | --- |
| First normal order | Every signed $(i,1,0)$ derivative at $(u,1,1)$ is positive for $i\ge0$ | [Convergent-tail HPL proof](three-loop-face/strip-proof.md) |
| Second normal order | Every signed $(i,2,0)$ derivative at $(u,1,1)$ is positive for $i\ge0$ | [Exact decomposition and analytic tail](three-loop-face/normal-family.md) |
| All normal orders | Exact finite-weight recurrence in HPL moments | [Normal-family recurrence](three-loop-face/normal-family.py) |
| Uniform principal generating function | Its 53-term tensor expression obeys $S\succeq(16739/48000)H_1(x)H_1(y)$ | [Harmonic-sum proof](three-loop-face/principal-uniform.md) |

The full face proof does not require separate positivity of every lower-polynomial remainder in the normal decomposition. It controls the complete mixed combination directly.

## Earlier diagnostic and obstruction

The initial [coefficient diagnostic](three-loop-face/coefficient-diagnostic.json) enclosed 276 mixed coefficients through total degree 24. It remains exploratory provenance; the theorem rests on the complete analytic-tail and finite-region argument above.

The [ladder calculation](three-loop-face/ladder.md) also gives

$$
\Omega^{(3)}_{uv}(u,v,1)
=\frac{A_2(u)A_2(v)-C_3(u)t_v-t_uC_3(v)}{uv(1-u)(1-v)},
$$

where $t_u=-\log u$, $A_2=H_{01}+H_{11}$ and $C_3=H_{001}+H_{011}$ with argument $1-u$. This isolated component tends to $-1$ at $(1,1)$ and is positive near the double origin. The full theorem therefore depends on compensation among amplitude terms.

The earlier finite colored-word allocation cones were insufficient, even for the known two-loop face. Their failure is not an obstruction to the physical function. The successful covered-tail lemma has the precise scope used in the proof: the prefix consists solely of nonzero color letters and contains every color in a convergent tail. The old exploratory wording and code allowed broader prefixes; that unused rule has been narrowed. No result relies on the overbroad formulation. The corrected unsuccessful cone is retained in [tail-search.py](three-loop-face/tail-search.py) as provenance.

## Reproduction and remaining task

```sh
uv run --with sympy research/six-point-complete-monotonicity/work/three-loop-face/uniform-certificate.py
```

This checks the finite word decomposition exactly, proves the threshold constants with rational arithmetic, and generates directed enclosures for exactly the remaining 7,185 coefficients. The source hash and every enclosure are retained in the certificate. No floating-point value determines a sign.

The face requirement is complete. A full three-loop theorem still needs the appropriate bulk full-support inequalities and a transport argument; the all-loop proposition has further requirements beyond this boundary result.

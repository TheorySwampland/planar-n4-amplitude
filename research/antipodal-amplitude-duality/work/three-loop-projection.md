# Scalar differential and insertion projection

The known three-loop remainder determines the two cyclically summed dotted components of the periodic source. It does not determine a unique stripped single-edge integral. The conversion below is purely kinematic and applies at any loop order; at three loops its final-entry tails have weight five.

The conventions are those of [arXiv:2610.30633v1, equations (2.4), (2.12), and (4.8)–(4.11)](https://arxiv.org/html/2610.30633v1). The common twistor chart and the stripped Grassmann projection are the ones already used in [qbar-source.md](qbar-source.md). The paper states the cyclic differential relation; the matrices and gauge observation below follow directly from that chart and from elementary differential identities.

## Dotted component

Write the two dotted coordinates of \(Z_3\) as \((m,n)\). In the chosen fixed-period chart,

\[
Z_3=(1,1,m,n)=(1,1,u+v,v),\qquad
u=m-n,\quad v=n,\quad w=1-m.
\]

With \(\chi_1=\chi_2=0\), the periodic generator is therefore

\[
\bar q_{\dot1}^{A}f=\chi_3^A\partial_u f,
\qquad
\bar q_{\dot2}^{A}f=\chi_3^A(\partial_v-\partial_u)f.
\tag{1}
\]

The derivatives in (1) already implement \(w=1-u-v\). They are not independent derivatives in an unconstrained three-variable extension.

For the third edge, \(c_3=\langle23\rangle/\langle3,1^+\rangle=1\). The dotted entries of the measure covector \((2,3,1^+)\) are \((v,w)\): they are the signed three-by-three minors of the matrix with rows \(Z_2,Z_3,PZ_1\). Restoring the measure after the existing scalar Grassmann projection thus gives

\[
(\mathcal I_{3,\dot1}^A,\mathcal I_{3,\dot2}^A)
=\chi_3^A(v,w)K(u,v,w).
\]

Combining this with (1), the third edge contributes the ordinary one-form

\[
\omega_3=K[u,v,w]\,[v\,du+(v+w)\,dv]
=vwK(u,v,w)\,d\log(v/w).
\tag{2}
\]

There is no additional factor of two in this conversion. The leading coefficient of \(\Gamma_{\rm cusp}/4\) is one in the coupling convention of the periodic equation; any conversion of independently supplied loop coefficients must be done separately.

## Cyclic sum

Put \(K_0=K(u,v,w)\), \(K_1=K(v,w,u)\), and \(K_2=K(w,u,v)\). The three edge one-forms give

\[
df=D_u\,du+D_v\,dv,
\]

\[
D_u=v(K_0+K_2)-(u+w)K_1,
\qquad
D_v=(v+w)K_0-u(K_1+K_2).
\tag{3}
\]

Equivalently, the two coefficients of \(\chi_3^A\) in the dotted source are

\[
\begin{pmatrix}D_u\\D_v-D_u\end{pmatrix}
=
\begin{pmatrix}
v&-(u+w)&v\\
w&w&-(u+v)
\end{pmatrix}
\begin{pmatrix}K_0\\K_1\\K_2\end{pmatrix}.
\tag{4}
\]

Thus a finite third-edge source must be cyclically relabelled and combined before comparison with a differential target. The remaining edges are not obtained by simply multiplying the third-edge result by three.

## Final-entry target

Suppose the maximal symbol of a scalar remainder is written in the primitive alphabet as

\[
\mathcal S_n(f)=\sum_{\ell\in\{u,v,w,1-u,1-v,1-w\}} F^\ell\otimes[\ell].
\]

Its weight-\(n-1\) dotted coefficient tensors are

\[
\begin{aligned}
\mathcal D_{\dot1}[f]&=
\frac{F^u}{u}-\frac{F^w}{w}
-\frac{F^{1-u}}{1-u}+\frac{F^{1-w}}{1-w},\\
\mathcal D_{\dot2}[f]&=
-\frac{F^u}{u}+\frac{F^v}{v}
+\frac{F^{1-u}}{1-u}-\frac{F^{1-v}}{1-v}.
\end{aligned}
\tag{5}
\]

The \(w\) and \(1-w\) tails cancel from the second dotted component. The rational coefficients are part of the projected differential; (5) is not an assertion that each dotted component is itself a pure MPL.

For the \(a,b,c,d,e,f\) alphabet used in the three-point bootstrap, the same two matrices are stored in [three-loop-projection.json](three-loop-projection.json). In particular, if the last entries are only \(d=(1-u)/u\), \(e=(1-v)/v\), and \(f=(1-w)/w\), then

\[
\mathcal D_{\dot1}[f]=-rac{F^d}{u(1-u)}+rac{F^f}{w(1-w)},
\qquad
\mathcal D_{\dot2}[f]=rac{F^d}{u(1-u)}-rac{F^e}{v(1-v)}.
\tag{6}
\]

At three loops, use the tails of \(\mathcal S_6(R_3^{(3)})\) in (5) or (6), and compare them with the cyclic source (4). The independent target data in [three-loop-target.json](three-loop-target.json) supply `d_e_f_tail_primitive`; the `def_qbar_matrix` field of the projection JSON acts directly on those three tensors, without expanding their words again. Positive-weight constants absent from the maximal symbol cannot be recovered by this comparison.

## Single-edge gauge freedom

The two-by-three matrix in (4) has the null vector

\[
\left(\frac1{vw},\frac1{wu},\frac1{uv}\right)^T.
\]

Equivalently, define \(H_0=vwK_0\), \(H_1=wuK_1\), \(H_2=uvK_2\). A common shift \(H_i\mapsto H_i+G\) does not change the differential, because

\[
d\log(v/w)+d\log(w/u)+d\log(u/v)=0.
\]

If the three kernels are cyclic images of one function, \(G\) must have the corresponding cyclic invariance. Consequently the known remainder cannot fix the raw third-edge integral without an extra gauge condition. A failed comparison to an arbitrarily selected single-edge representative would not disprove the periodic equation.

One possible convention is \(H_0+H_1+H_2=0\). For a cyclic scalar \(f\), it gives the representative

\[
K_{\rm can}(u,v,w)=
\frac{u(w-v)\,\partial_u f+v(u+2w)\,\partial_v f}{3vw}.
\tag{7}
\]

The actual source integral is not asserted to satisfy this convention. The robust target is the pair of cyclically summed components (4), not (7).

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/three-loop-projection.py
```

The script derives and checks the logarithmic-letter chain rule, the dotted measure factor, and the cyclic null vector. It writes both primitive and \(a,\ldots,f\) projection matrices with explicit rational coefficients. It does not assume or test the all-loop antipodal identity.

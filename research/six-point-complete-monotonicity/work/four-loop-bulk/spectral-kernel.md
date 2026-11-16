# Spectral kernel and transverse coefficient

Research date: 2026-11-15. Every physical scalar odd ladder has a nonnegative cut density that is completely monotone in its two uncut variables, in every cut channel. Every centered even Mellin moment has the same property in its distinguished channel. The latter statement fails for a cyclically rotated active channel: an explicit sequence of cut locations and transverse Taylor orders has a strictly negative asymptotic coefficient. These are component-level results for the actual density route, not a sign theorem or counterexample for the four-loop amplitude.

The cut and subtraction conventions below agree with [the amplitude moment density](coefficient-density.md). The new derivations await independent review.

## Cut convention

Let $t=1-w$, and use upper-minus-lower discontinuities in either named variable. For $0<r<1$, put

\[
\tau=\frac{1-r}{r},\qquad w=1-\frac1r=-\tau.
\]

Since $t+i0$ corresponds to $w-i0$, the compact density is

\[
\frac{\operatorname{Disc}_t f(1-t)|_{t=1/r}}{2\pi i}
=-\frac{\operatorname{Disc}_w f(w)|_{w=-\tau}}{2\pi i}.
\tag{1}
\]

For the divided logarithm,

\[
k(q,w)=\frac{\log(q/w)}{q-w},\quad q>0,
\]

the principal logarithm therefore gives

\[
\boxed{-\frac{\operatorname{Disc}_w k(q,-\tau)}{2\pi i}
=\frac1{q+\tau}>0.}
\tag{2}
\]

There is no factor $r$, $1/r$, or $2$ missing in (2). Such factors enter only when changing an integration measure or converting a radial projection to its normalized fixed-pair function. The amplitude density is $\mathcal W_{ij}(r)=[x^iy^j](-\operatorname{Disc}_w\mathcal E^{(4)}(1-x,1-y,-\tau)/(2\pi i))$.

## Physical distinguished-channel density

The exact ordered-rung representation gives

\[
H_L=-\frac{\mathcal O^{(L)}}{\sqrt\Delta}
=\int_{A,B>0}\frac{W_{L-1}(A,B)}{S}
k((1+uA)(1+vB),w)\,dA\,dB,
\quad S=A+B+AB.
\]

Thus its distinguished cut density is

\[
\rho_L^{(w)}(u,v;\tau)
=\int\frac{W_{L-1}(A,B)}{S[(1+uA)(1+vB)+\tau]}\,dA\,dB.
\tag{3}
\]

The raw rational kernel is not jointly CM in $u,v$: its mixed derivative is

\[
\partial_u\partial_v\frac1{(1+uA)(1+vB)+\tau}
=\frac{AB[(1+uA)(1+vB)-\tau]}{[(1+uA)(1+vB)+\tau]^3},
\]

which changes sign. The full rung integral must be reorganized before asserting transverse positivity.

Define $V_n(a,b)=W_n(1/a,1/b)$. The exact rung recursion becomes

\[
\boxed{
V_{n+1}(a,b)=\int_0^1\!\int_0^1
\frac{V_n(a/s,b/t)}{bs+at+st}\,ds\,dt,
\qquad V_0=1.
}
\tag{4}
\]

Every affine denominator is positive and CM in $a,b$. Positive scaling preserves CM, so (4) proves inductively that every $V_n$ is globally CM. Schwinger parameters for the displayed denominators also give constructive positive Laplace measures for these functions.

Now reciprocate $A=1/x$, $B=1/y$, and rescale $x=uX$, $y=vY$. Equation (3) becomes

\[
\boxed{
\rho_L^{(w)}(u,v;\tau)
=\int_{X,Y>0}
\frac{V_{L-1}(uX,vY)}
{(1+uX+vY)[(1+X)(1+Y)+\tau XY]}\,dX\,dY.
}
\tag{5}
\]

This is jointly CM in $u,v,\tau$ by (4) and the positive affine denominators. Consequently every transverse coefficient

\[
[x^iy^j]\rho_L^{(w)}(1-x,1-y;\tau)\ge0
\qquad(i,j\ge0,\ \tau\ge0)
\tag{6}
\]

has an explicit positive parameter representation. This is a cut-density theorem, stronger than inferring signs from CM of $H_L$ itself.

For example, if $V_n(a,b)=\int e^{-aP-bQ}d\mu_n(P,Q)$ is the positive measure supplied by (4), then the coefficient in (6) equals

\[
\int\frac{dX\,dY\,d\lambda\,e^{-\lambda}}{(1+X)(1+Y)+\tau XY}
\int d\mu_n(P,Q)\,
\frac{[X(P+\lambda)]^i[Y(Q+\lambda)]^j}{i!j!}
e^{-X(P+\lambda)-Y(Q+\lambda)}.
\tag{7}
\]

All parameter substitutions and derivative interchanges are controlled by the finite positive rung integral and nearby absolute Mellin moments on compact positive kinematic sets.

## Physical active-channel density

The other two cuts are also positive, by a different direct formula. Cut $u=-\tau$, with $v,w>0$, and set $d=\tau A-1$. Only $A>1/\tau$ makes the argument $q=(1-\tau A)(1+vB)$ negative. The discontinuity of $\log q$ gives

\[
\boxed{
\rho_L^{(u)}(v,w;\tau)
=\int_{A>1/\tau,\,B>0}
\frac{W_{L-1}(A,B)}{S[w+(\tau A-1)(1+vB)]}\,dA\,dB.
}
\tag{8}
\]

Its integration domain is independent of $v,w$, and the denominator is affine with nonnegative coefficients in those variables. Thus it is CM in the uncut pair. The exact Taylor coefficient is

\[
\boxed{
[x^iy^j]\rho_L^{(u)}(1-x,1-y;\tau)
={i+j\choose i}\int_{A>1/\tau,B>0}
\frac{W_{L-1}(A,B)(dB)^i}{S[1+d(1+B)]^{i+j+1}}\,dA\,dB\ge0.
}
\tag{9}
\]

Exchange $u,v$ for the remaining active channel. Thus all cyclic physical-ladder contributions admit positive transverse spectral coefficient measures. No monotonicity in the active-channel cut location $\tau$ is asserted by (8).

## Centered Mellin distinguished channel

Let

\[
J_s=\frac1{\mathcal B(s)}\int\frac{(B/A)^s}{S}k(q,w)\,dA\,dB,
\qquad \mathcal B(s)=\Gamma(1+s)\Gamma(1-s).
\]

The [complete distinguished-cut proof](spectral-kernel/mellin.md) constructs a positive transverse Laplace measure for every $[s^{2m}](-\operatorname{Disc}_wJ_s/(2\pi i))$. A concise form uses positive rates $R,T$, an auxiliary $z>0$, and

\[
p=(R+z)(T+z),\qquad d=\log\frac{T+z}{R+z},\qquad
\chi=\frac{\tau RT}{p}.
\]

Define

\[
f_s(\chi)={}_2F_1(-s,s;1;-\chi).
\]

Its equation and regular boundary are

\[
(\chi f_s')'=\frac{s^2f_s}{1+\chi},\qquad f_s(0)=1.
\]

Thus $f_s=1+s^2\mathcal Kf_s$ with the positive Volterra operator

\[
(\mathcal Kf)(\chi)=\int_0^\chi\frac{dt}{t}\int_0^t\frac{f(q)}{1+q}\,dq.
\]

Every even coefficient of $f_s$ is nonnegative. The exact inverse transverse Laplace density is

\[
\mathcal L_s^{(w)}(R,T;\tau)
=\int_0^\infty\frac{e^{-z}e^{sd}f_s(\chi)}{p+\tau RT}\,dz.
\tag{10}
\]

Its even coefficients are nonnegative because both the even powers of $d$ and the even coefficients of $f_s$ are nonnegative. Therefore every distinguished-channel cut of an even centered Mellin moment is CM in $u,v$, including all transverse Taylor orders. The proof derives (10) from a Bessel Laplace identity; it does not infer cut positivity from the original global CM theorem. For $m>0$, no CM claim in $\tau$ follows from this argument.

## Controlled failure for an active Mellin cut

The distinguished-channel theorem cannot be cycled without also cycling the Mellin weight. In the active $u$ channel the exact cut is

\[
\rho_s^{(u)}(v,w;\tau)=\frac1{\mathcal B(s)}
\int_{A>1/\tau,B>0}\frac{(B/A)^s}{S[w+d(1+vB)]}\,dA\,dB,
\quad d=\tau A-1.
\]

Introduce the Laplace parameter $T$ for the denominator and put $R=TdB$, then $x=Td$. The resulting exact inverse Laplace density is

\[
\boxed{
\mathcal L_s^{(u)}(R,T;\tau)
=\frac1{\mathcal B(s)}\int_0^\infty
\frac{e^{-x}\,[\tau RT/(x(T+x))]^s}
{(T+x)(R+x)+\tau RT}\,dx.
}
\tag{11}
\]

In particular,

\[
\mathcal L_2^{(u)}=\int_0^\infty
\frac{e^{-x}\{\tfrac12\log^2[\tau RT/(x(T+x))]-\zeta_2\}}
{(T+x)(R+x)+\tau RT}\,dx.
\]

Let $\gamma_E$ be Euler's constant, and choose $\tau_n=e^{-\gamma_E}/n$. Define the actual transverse Taylor coefficient

\[
a_n=[x^ny^n]\rho_2^{(u)}(1-x,1-y;\tau_n).
\]

Then

\[
\boxed{\lim_{n\to\infty}n^2a_n=-\frac{\zeta_2}{2}<0.}
\tag{12}
\]

For the proof, Taylor extraction in the Laplace representation gives

\[
n^2a_n=\mathbb E\left[RT\,\mathcal L_2^{(u)}(R,T;\tau_n)\right],
\]

where $R,T$ are independent gamma variables of shape $n$ and rate one. This is an exact identity: the factors $1/(RT)$ convert the original gamma shape $n+1$ Taylor measure to shape $n$. Since $R/n,T/n\to1$,

\[
\frac{RT}{(T+x)(R+x)+\tau_nRT}\to1,
\qquad
\log\frac{\tau_nRT}{x(T+x)}\to-\gamma_E-\log x.
\]

The rational factor is bounded by one. The squared logarithms are uniformly integrable: $\log(R/n)$ has bounded higher moments and tends to zero, while $\log(1+x/T)\le x/T$ and gamma inverse moments are uniformly bounded for $n\ge3$. The remaining $e^{-x}(1+|\log x|^2+x^2)$ moments are finite. Hence the limit is

\[
\int_0^\infty e^{-x}\left[\frac12(\log x+\gamma_E)^2-\zeta_2\right]dx
=\frac12\operatorname{Var}(\log X)-\zeta_2
=-\frac{\zeta_2}{2},
\]

using $X$ of unit exponential law. This proves eventual negativity without a numerical scan. In compact density coordinates, the cut points are $r_n=(1+e^{-\gamma_E}/n)^{-1}\to1^-$. Multiplication by the physical enveloping normalization $H_P=4[s^2]J_s$ only multiplies (12) by four.

Thus even at the transverse cube vertex, an isolated cyclic centered-Mellin component need not have a nonnegative spectral Taylor density. This is not an amplitude counterexample. It excludes a componentwise positivity argument for all cyclic Mellin pieces of the actual amplitude.

## Boundary integral and derivative normalization

Suppose a fixed-pair function has the once-subtracted form

\[
f(t)=f_0+t\int_0^1\frac{W(r)}{1-rt}\,dr.
\]

Prepending the HPL zero kernel, with $f_0=0$, gives the positive cut operator

\[
\operatorname{density}\left(\int_0^t\frac{f(s)}s\,ds\right)(R)
=\int_R^1\frac{W(r)}r\,dr.
\tag{13}
\]

The one kernel behaves differently:

\[
\boxed{
\operatorname{density}\left(\int_0^t\frac{f(s)}{1-s}\,ds\right)(R)
=f_0+\int_0^R\frac{W(r)}{1-r}\,dr-\int_R^1\frac{W(r)}r\,dr.
}
\tag{14}
\]

It is not positivity preserving. For $f=H_1$ one has $f_0=0$, $W=1$, and (14) is $\log[R/(1-R)]$, the exact sign-changing density of $H_{11}$. The boundary constant in (14) must not be dropped.

There is an exact useful closure criterion. If $W\ge0$ and $\int_0^1W(r)\,dr/r<\infty$, then the right side of (14) is increasing, with derivative $W(R)/[R(1-R)]$. It is nonnegative for every $R$ precisely when

\[
\boxed{f_0\ge\int_0^1\frac{W(r)}r\,dr.}
\tag{14a}
\]

By the same subtracted dispersion relation, this is equivalent to $f(-\infty)\ge0$. Thus a nonnegative cut density together with the correctly completed boundary constant is preserved by the one kernel under this explicit inverse-moment condition. Whether the actual grouped amplitude provides that boundary contribution is a separate inequality; it is not assumed here.

An ordinary primitive has cut density $\int_R^1W(r)/r^2\,dr$. Its polynomial terms and subtraction order still have to be retained. For a genuine Stieltjes input $H(w)=\int_0^\infty h(\tau)/(w+\tau)d\tau$ with the established physical ladder decay, the boundary relation fixes them. In particular,

\[
-\partial_w\Omega^{(L+1)}=H_L
\quad\Longrightarrow\quad
-\frac{\operatorname{Disc}_w\Omega^{(L+1)}(-\tau)}{2\pi i}
=\int_0^\tau\rho_L^{(w)}(\sigma)\,d\sigma.
\tag{15}
\]

Here the finite $w\to0$ pentaladder boundary fixes the cut integration constant to zero. Equation (15) preserves the positive transverse coefficient measure of (5).

Signed differentiation in the cut variable is not positivity preserving at the level of an ordinary density. If $h(0)$ is finite and the endpoint terms converge, integration by parts gives

\[
\boxed{-\partial_wH(w)=\frac{h(0)}w
+\int_0^\infty\frac{h'(\tau)}{w+\tau}\,d\tau.}
\tag{16}
\]

Thus the transformed measure contains the threshold atom $h(0)\delta(r-1)$ as well as the open density $h'(\tau(r))=-r^2\partial_rW(r)$. For $k(q,w)$ the open density is negative, $-1/(q+\tau)^2$, and the positive atom has mass $1/q$. Together they give the correct positive Taylor coefficients. Dropping the atom produces a false sign conclusion. For more singular amplitude endpoints, the corresponding subtractions or distributions must be treated explicitly before using such a formula.

## Bridge to the actual four-loop density

Equations (5), (9), and (10) provide positive measures for the known physical ladder and distinguished Mellin pieces after transverse projection. They can be compared directly with the amplitude density convention (1), without a new derivative-order scan. Equation (15) also handles the relevant distinguished-variable primitive with its physical boundary constant.

The full $\mathcal W_{ij}$ still contains nonladder functions and signed combinations of the cyclic terms. The active-channel counterexample (12), the signed one-kernel operator (14), and the derivative atom in (16) show that these pieces cannot all be assumed separately nonnegative. A successful amplitude proof must retain the actual cyclic coefficients, boundary subtractions, and nonladder cut contribution before seeking a positive measure or a uniform moment inequality. No common positive measure for that complete combination has been established here.

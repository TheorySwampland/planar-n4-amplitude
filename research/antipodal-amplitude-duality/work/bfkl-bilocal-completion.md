# Bilocal BFKL completion

The real-line completion of the BFKL word generator has an exact two-copy product law, a closed divided-difference resolvent, and a driven evolution equation. These retain the two ends of a word before their shuffle projection. A concrete palindromic kernel element proves that the completed one-variable tensor alone does not generically determine the quadratic Riccati term.

The result is an algebraic characterization of the proved BFKL target. It does not identify the physical Born form-factor evolution with that target. In particular, its divided differences are in formal letter operators, not automatically the rational collision denominator of the physical two-coordinate seed.

## Product law

Work in the completed free concatenation algebra on \(X,Z\). Define

\[
\mathcal B(w)=\sum_{w=pq}p\otimes\operatorname{rev}(q),
\qquad C=\mu_{\shuffle}\mathcal B,
\]

where \(\mu_{\shuffle}(p\otimes q)=p\shuffle q\). Tensor products below use concatenation in each factor. Splitting a concatenated word either inside its left factor or inside its right factor gives

\[
\boxed{\mathcal B(ab)
=(1\otimes\operatorname{rev}b)\mathcal B(a)
+(a\otimes1)\mathcal B(b)-a\otimes\operatorname{rev}b.}
\tag{1}
\]

The subtraction removes the split at the junction, counted twice. Thus the law includes both empty-factor splits and applies also when either argument is the unit.

For any word series \(f(X)\) in the single letter, put \(X_L=X\otimes1\), \(X_R=1\otimes X\). They commute with each other. Directly summing the cuts of \(X^n\) gives

\[
\boxed{\mathcal B(f(X))=\Delta f:={X_Lf(X_L)-X_Rf(X_R)\over X_L-X_R}.}
\tag{2}
\]

The quotient in (2) is a divided-difference series: on \(X^n\) it equals \(\sum_{j=0}^nX_L^jX_R^{n-j}\). No inverse of a letter or actual singular denominator is required. In particular, the expression has a regular coincident-operator limit.

## Closed two-copy generator

Use the [proved BFKL series](bfkl-lla-symbol-generator.md), with

\[
E=e^{tX/2},\qquad D={e^{tX}-1\over X},\qquad
H=(1-ZD)^{-1}Z,
\qquad J=EH,
\qquad Q=X+2EHE.
\]

The identity \((1-ZD)^{-1}Z=Z(1-DZ)^{-1}\) shows that \(H\), and hence \(Q\), is invariant under word reversal. Applying (1) to \(H=Z+ZDH\) gives

\[
(1-Z_LD_L)\mathcal B(H)
=Z_L+(1-Z_LD_L)H_R+Z_LH_R\Delta D.
\]

Therefore

\[
\boxed{\mathcal B(H)=H_L+H_R+H_LH_R\Delta D.}
\tag{3}
\]

Next, two applications of (1) give

\[
\mathcal B(EHE)=E_LE_R\mathcal B(H)
+(E_LH_L+E_RH_R)\Delta E
-E_LE_R(H_L+H_R).
\]

Substituting (3) yields the closed result

\[
\boxed{
T(t):=\mathcal B(Q(t))
=X_L+X_R+2(J_L+J_R)\Delta E+2J_LJ_R\Delta D,
}
\tag{4}
\]

where

\[
\Delta E={X_Le^{tX_L/2}-X_Re^{tX_R/2}\over X_L-X_R},
\qquad
\Delta D={e^{tX_L}-e^{tX_R}\over X_L-X_R}.
\tag{5}
\]

The order in (4) matters: the divided-difference kernels are on the right of the indicated \(J\) factors. Operators in different tensor factors commute, while \(X_L,Z_L\) and \(X_R,Z_R\) remain noncommutative. Equation (4) has only the bare term and three dressed boundary channels \(J_L,J_R,J_LJ_R\); it does not require an expanding list of independently specified word-end states.

The desired completed series is obtained only at the end, by applying \(\mu_{\shuffle}\) and then the physical letter map \(X\mapsto[1-u]-[u]\), \(Z\mapsto[u]\). Ordinary multiplication of scalar functions or commuting letter substitution cannot replace that shuffle step.

## Volterra propagation and evolution

The second kernel in (5) is the two-copy propagation integral

\[
\mathcal G(t)=\int_0^t e^{sX_L+(t-s)X_R}\,ds=\Delta D.
\tag{6}
\]

It obeys

\[
(\partial_t-X_L)(\partial_t-X_R)\mathcal G=0,
\qquad \mathcal G(0)=0,\qquad \mathcal G'(0)=1,
\]

and \(\Delta E=\mathcal G'(t/2)\). These are exact formal identities because the two copy operators commute. They turn the divided difference into a finite auxiliary propagation problem, rather than an arbitrary list of coefficient recurrences.

The one-copy generator obeys the noncommutative Riccati equation

\[
Q'=\tfrac12(Q^2-X^2),\qquad Q(0)=X+2Z.
\]

Applying (1), and using \(\operatorname{rev}Q=Q\), gives the two-copy evolution

\[
\boxed{T'=\tfrac12\big[(Q_L+Q_R)T-Q_LQ_R
-X_L^2-X_LX_R-X_R^2\big].}
\tag{7}
\]

Its initial condition is \(T(0)=X_L+X_R+2Z_L+2Z_R\). Both endpoint projections of \(T\) recover \(Q\): apply the word counit to either tensor factor. Thus (7) is a concrete closed system for a lifted target, and (4) is its explicit solution. An intertwiner from physical Born evolution could be tested against this lifted equation before its diagonal/shuffle projection.

## Failure of generic one-copy closure

The extra end data cannot in general be reconstructed from \(C(Q)\), even when \(Q\) is palindromic. Consider

\[
\delta=XXZZ-XZZX-ZXXZ+ZZXX
=\tfrac14(XZ-ZX)\shuffle(XZ-ZX).
\tag{8}
\]

It is invariant under reversal. The map \(C\) preserves shuffle multiplication: deconcatenation preserves the shuffle product, reversal is a shuffle automorphism, and the final shuffle multiplication is commutative. Since \(C(XZ-ZX)=0\), equation (8) gives \(C(\delta)=0\).

However,

\[
X\delta+\delta X=XXXZZ-XZXXZ-ZXXZX+ZZXXX,
\]

and

\[
\boxed{[ZZXXX],C(X\delta+\delta X)=16\ne0.}
\tag{9}
\]

For a direct count, \(XXXZZ\) and its reversal each contribute \(1+3+3+1=8\) to this output word. The two remaining words contribute zero, because their two \(Z\)'s cannot be emitted before every \(X\) in an end-preserving shuffle.

Consequently the two palindromic inputs \(X\) and \(X+\varepsilon\delta\) have the same completed image, but their completed squares differ already at first order in \(\varepsilon\). Hence \(C(Q^2)\) is not a well-defined function of \(C(Q)\) on the generic palindromic word space. This rules out deriving a universal scalar Riccati law merely by applying completion and replacing concatenation with a scalar product.

The example does not rule out a special closed equation on the physical Born orbit or on the unique BFKL Riccati trajectory. It identifies the additional information that such a construction must retain. The two-coordinate obstruction on the form-factor side in [ope-leading-log-closure.md](ope-leading-log-closure.md) has the same logical form, but no physical identification of the two lifts follows from that resemblance.

## Certificate

[bfkl-bilocal-completion.py](bfkl-bilocal-completion.py) implements the new product law, the closed formula (4), and equation (7), and checks their exact coefficients through formal degree five. The all-order statements follow from (1)–(7); the finite calculation checks their implementation and ordering. It also records the exact kernel and nonclosure witness (8)–(9), with no numerical sampling or amplitude fit.

```sh
uv run research/antipodal-amplitude-duality/work/bfkl-bilocal-completion.py
```

The resulting [JSON certificate](bfkl-bilocal-completion.json) is reusable in a comparison with an independently derived physical prefactor module. The physical intertwiner remains unproved.

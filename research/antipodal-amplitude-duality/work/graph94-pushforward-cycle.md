# Causal completion of the graph-94 cut

The seven-propagator cut used to expose the elliptic fiber includes a nonseparating single cut of a one-loop box. It is therefore not, by itself, a union of ordinary separating Cutkosky cuts. Its algebraic curve and differential remain valid generalized-cut data, but they do not specify a physical discontinuity cycle.

Removing just that extra cut gives a concrete positive-energy six-cut completion. Its factorization has three tree blocks and a one-loop four-point amplitude block. Supersymmetric degree counting forces all four blocks to be MHV. Consequently the physical state sum at this stage contains the standard zero-mass one-loop box, whose pushforward has MPL dependence. This settles the inner block of a causal completion, not the remaining outer integration or the original all-loop proposition.

The graph and ribbon calculations are [graph94-pushforward-cycle.py](graph94-pushforward-cycle.py), with exact records in [graph94-pushforward-cycle.json](graph94-pushforward-cycle.json). They use the actual source graph and momentum seed, without rechecking the previously established elliptic fiber.

## Nonseparating edge

Reconstruct momentum flow from the primary graph-94 seed. The seven cut propagators correspond to

| Propagator | Oriented graph edge | Momentum |
| --- | --- | --- |
| 1 | \(v_1\to v_2\) | \(a\) |
| 3 | \(v_2\to v_3\) | \(a-c\) |
| 6 | \(v_4\to v_6\) | \(k=d+p_1-c\) |
| 7 | \(v_4\to v_8\) | \(c-q\) |
| 8 | \(v_5\to v_6\) | \(y=c-p_1\) |
| 12 | \(v_1\to v_q\) | \(-h=-a-b\) |
| 13 | \(v_3\to v_q\) | \(h-q\) |

Propagator 6 is the only cut edge of the cycle

\[
v_4\longrightarrow v_6\longrightarrow v_9\longrightarrow v_7\longrightarrow v_4,
\qquad (6,9,11,10).
\]

After all seven cuts, \(v_4\) and \(v_6\) remain connected by the three uncut edges. Thus propagator 6 becomes a self-loop when each uncut connected component is contracted.

This gives a simple obstruction to a separating-cut interpretation. Any partition defining an ordinary Cutkosky cut must keep the endpoints of every uncut path on the same side. The two endpoints of propagator 6 are joined by such a path, so that edge cannot cross the partition. The same argument applies to a union of separating cuts all contained in this seven-edge set. A forward single-cut representation can still use this edge, but requires additional prescription data.

## Six-cut completion

Leave propagator 6 uncut and keep \(1,3,7,8,12,13\) on shell. The four blocks are

\[
Q=\{v_q\},\quad C=\{v_1,v_3,v_8\},\quad
A=\{v_2,v_5\},\quad B=\{v_4,v_6,v_7,v_9\}.
\]

Their external content and loop order are

| Block | Object | Loop order |
| --- | --- | ---: |
| \(Q\) | Two-point minimal form factor | 0 |
| \(C\) | Five-point amplitude | 0 |
| \(A\) | Four-point amplitude | 0 |
| \(B\) | Four-point amplitude | 1 |

Let

\[
j=q-h,\qquad a'=c-a,\qquad j_2=q-c=P_{23}-y,
\qquad P_{23}=p_2+p_3.
\]

For future-directed physical decay momenta \(q\to p_1+p_2+p_3\), an admissible positive-energy cycle is organized by

\[
d\Phi_2(q;h,j)\;
d\Phi_2(P_{23};y,j_2)\;
d\Phi_2(c;a,a'),\qquad c=p_1+y.
\tag{1}
\]

The energy flow is acyclic: \(Q\to C\), \(C\to A\), \(C\to B\), and \(A\to B\). The block conservation laws are

\[
q=h+j=a+a'+j_2,\qquad c=a+a'=p_1+y,\qquad
P_{23}=y+j_2=p_2+p_3.
\]

All three two-body phase spaces have nonempty real support at generic decay kinematics. Collinear endpoint singularities still require the original regulator and analytic continuation. Equation (1) specifies a separating generalized-unitarity cycle; it is not an assertion that every ordering of external monodromies is represented by this same cycle.

For the MHV form factor, a block of N\(^{k}\)MHV degree contributes Grassmann degree \(8+4k\), while each sewn line removes four degrees. The six-cut degree is

\[
4\cdot8+4\sum_i k_i-6\cdot4=8+4\sum_i k_i.
\]

Thus \(\sum_i k_i=0\): all four blocks are MHV. Restoring cut 6 opens the last box into a six-point forward tree with legs \(k,-k\); then \(4\cdot8-7\cdot4=4\), so one NMHV block is required. This is another reason the isolated forward term must not be treated as the unchanged MHV four-point loop amplitude.

## Explicit sewing kernel

The two leading-color ribbons of the supplied graph induce the following cyclic orders, with all momenta outgoing from each amplitude:

\[
\begin{array}{c|cc}
&\text{ribbon 1}&\text{ribbon 2}\\ \hline
Q&(h,j)&(h,j)\\
C&(a',-j,-h,a,j_2)&(a',j_2,a,-h,-j)\\
A&(p_1,y,-a,-a')&(p_1,y,-a',-a)\\
B&(p_3,-j_2,-y,p_2)&(p_3,-j_2,-y,p_2).
\end{array}
\tag{2}
\]

The script derives these orders by expanding the actual cubic color factor into its ribbon orientations and tracing the block boundaries. It records the two graph-expansion signs, each \(-1\), whose sum gives the known graph color coefficient \(-2N_c^4\). These graph-specific signs do not replace the color contractions needed to assemble every ordering in the full physical cut.

Write \(\mathrm{PT}(i_1,\ldots,i_n)=\prod_r\langle i_r i_{r+1}\rangle\). Adopt \(\lambda_{-p}=\lambda_p\) and reverse the cut supermomentum consistently. Integrating the six internal Grassmann variables gives, for either fixed cyclic ordering,

\[
\mathcal K_6=
\frac{\mathrm{PT}(1,2,3)
\langle hj\rangle^4\langle aa'\rangle^4\langle yj_2\rangle^4}
{\mathrm{PT}(h,j)\mathrm{PT}(C)\mathrm{PT}(A)\mathrm{PT}(B)},
\tag{3}
\]

times the one-loop four-point ratio \(M_4^{(1)}\), up to the common phase and cut normalization. The numerator follows from three independent two-variable Grassmann Jacobians. For one R-symmetry index, the relevant six-by-six determinant is block diagonal and equals \(\langle hj\rangle\langle aa'\rangle\langle yj_2\rangle\); the script checks this identity before taking its fourth power.

Equation (3) retains the \(h\)- and \(a\)-dependent poles of the full state sum. Replacing it by a single graph's cut numerator would discard physical tree-channel contributions. It gives a concrete rational kernel for the remaining phase-space pushforward without choosing an arbitrary scalar numerator.

## Inner physical amplitude

For the cyclic order in (2), the one-loop block has invariants

\[
S=s_{23}>0,\qquad T=(y-p_2)^2\le0,\qquad
z_B=-T/S\in[0,1].
\]

In the \(P_{23}\) rest frame, \(z_B=(1-\cos\theta_{y,p_2})/2\). The one-loop four-point MHV amplitude is the tree amplitude times a scalar zero-mass box with numerator \(ST\), apart from the fixed measure convention; see [Farrow–Lipstein, arXiv:1705.07087v3, Appendix D, equation (63)](https://arxiv.org/html/1705.07087v3#A4). Its dimensionally regulated expansion is polylogarithmic; the finite part and higher terms are displayed in [Anastasiou et al., arXiv:hep-th/0309040v3, equation (14)](https://arxiv.org/html/hep-th/0309040v3#S0.E14).

This closure is not limited to the first few regulator orders. The causal scalar-box representation and its on-shell limit in [Haug–Wunder, arXiv:2211.14110v2, sections 2–3 and Appendix B.1](https://arxiv.org/html/2211.14110v2#A2.SS1) use Gauss functions with the exact expansion

\[
{}_2F_1(1,-\epsilon;1-\epsilon;x)
=1-\sum_{n\ge1}\epsilon^n\operatorname{Li}_n(x).
\]

For the on-shell box the arguments are rational functions of \(z_B\); gamma prefactors and scale powers add only constants and logarithms. Thus every required finite regulator coefficient of this inner block remains polylogarithmic, with causal continuation fixed before taking endpoint limits.

The inner box therefore leaves the outer variables only through \(S,z_B\), with logarithmic letters \(S,z_B,1-z_B\) and their fixed causal branches. This statement concerns the completed physical four-point block. It does not prove that integrating (3) over all three outer phase spaces is MPL, nor does it identify the original fixed-spectator elliptic cycle with that completed cycle.

## Forward-cut prescription

For the scalar box routing

\[
q_0=k,\quad q_1=k+y,\quad q_2=k+y-p_2,\quad q_3=k+y-P_{23},
\]

closing the Feynman energy contour yields the sum of four single-cut terms,

\[
I_4=-\int_k\sum_{i=0}^3
\widetilde\delta_+(q_i^2)
\prod_{j\ne i}\frac1{q_j^2-i0\,\eta\cdot(q_j-q_i)}.
\tag{4}
\]

Here \(\eta\) is the same generic future-like vector in every term. This is the one-loop dual prescription of [Catani et al., arXiv:0804.3170v2, equations (30)–(33)](https://arxiv.org/html/0804.3170v2#S4). The original seventh cut supplies only the \(i=0\) on-shell locus. Keeping that locus while retaining the ordinary Feynman \(+i0\) in all other denominators does not give (4); in the Feynman tree theorem it must instead be supplemented by multiple-cut terms.

Thus the causal completion is explicit: sum the four appropriately prescribed forward terms, or keep the four-point loop block uncut and integrate it with its Feynman contour. The earlier elliptic-fiber residue did not specify this completion. Its nontrivial divisor class remains a statement about that algebraic fiber, not a surviving physical monodromy of the completed box.

At the graph level one must use the numerator **before** imposing \(k^2=0\) when restoring this loop, because terms proportional to \(k^2\) can survive the completion. The full state-sum construction above avoids that graph-representative ambiguity by using the physical one-loop amplitude block.

## Reproduction

```sh
uv run research/antipodal-amplitude-duality/work/graph94-pushforward-cycle.py
```

The script reconstructs every edge momentum, proves the nonseparating-edge obstruction, identifies the six-cut block loop orders and acyclic energy flow, derives the two source ribbon orderings, and checks the Grassmann determinant. The standard one-loop amplitude and causal contour identities are supplied by the cited primary sources. The outer phase-space integration and complete leading-color state-sum weights remain separate tasks.

(* ::Package:: *)

(************************************************************************)
(* This file contains an implementation of the algorithm of             *)
(* subsection 4.2, which evaluates integrals of the form of eq.(30) at  *)
(* weak coupling g, see also eq.(36).                                   *)
(*                                                                      *)
(* The algorithm has two customizable initial parameters, the maximum   *)
(* order \[CapitalLambda] in g to which we expand the integrand, and \[Eta], where \[Eta]=1      *)
(* gives the integrand of the MHV case, and \[Eta]=0 gives the integrand of  *)
(* the NMHV case. See also discussion below eq.(31).                    *)
(*                                                                      *)
(* The first part of the algorithm deals with the expansion of the      *)
(* integrand, for which we have adapted definitions from the file       *)
(* f1f2f3f4.nb accompanying arXiv submission 1306.2058 [hep-th] by      *)
(* Basso,Sever and Vieira.                                              *)
(*                                                                      *)
(* The second part deals with the evaluation of the integrand, and may  *)
(* be used independently in order to calculate any integral of u on the *)
(* entire real line, made of products of the functions (41)-(46), and   *)
(* also PolyGamma[m,3/2+I u], PolyGamma[m,3/2-I u] and                  *)
(* PolyGamma[m,1/2+I u].                                                *)
(************************************************************************)


\[CapitalLambda]=10; (* Set order or perturbation theory g^\[CapitalLambda] *)
\[Eta]=1; (*Set \[Eta]=1 for MHV integral and \[Eta]=0 for NMHV integral *)

int={Cos[t u]/(E^t-1) E^(t s_.) t^n_.-> (-1)^(n+1)/2 (PolyGamma[n,-s+1-I u]+PolyGamma[n,-s+1+I u]),Sin[t u]/(E^t-1) E^(t s_.) t^n_.-> (I (-1)^n)/2 (PolyGamma[n,-s+1-I u]-PolyGamma[n,-s+1+I u]),(E^(t s_.)  Cos[t u])/(-1+E^t)-> -1/2 (PolyGamma[0,-s+1-I u]+PolyGamma[0,-s+1+I u]),(E^(t s_.)  Sin[t u])/(-1+E^t)-> I/2 (PolyGamma[0,-s+1-I u]-PolyGamma[0,-s+1+I u]),t^n_./(E^t-1)->n! Zeta[1+n],1/(E^t-1)->EulerGamma};

treat=Collect[Expand@Normal@Series[#,{g,0,\[CapitalLambda]-2}]//.int,g,Expand]&;

\[ScriptCapitalK]=Table[(-1)^(j (i+1)) 2j (BesselJ[i,2g t]BesselJ[j,2g t])/(E^t-1) 1/t//treat,{i,\[CapitalLambda]-3},{j,\[CapitalLambda]-3}];
\[Kappa][u_]=Table[-(1/t) (BesselJ[i,2g t](E^(+(-1)^(\[Eta] i)t/2) Cos[u t]-BesselJ[0,2g t]))/(E^t-1)//treat,{i,1,\[CapitalLambda]-3}];
\[Kappa]t[u_]=Table[(-1)^(i+1)/t (BesselJ[i,2g t] E^((-1)^(\[Eta] (i+1)) t/2) Sin[u t])/(E^t-1)//treat,{i,1,\[CapitalLambda]-3}];

ClearAll[power]
power[\[ScriptCapitalK]_,n_]:=power[\[ScriptCapitalK],n]=\[ScriptCapitalK].power[\[ScriptCapitalK],n-1]//treat
power[\[ScriptCapitalK]_,0]:=IdentityMatrix[\[CapitalLambda]-3];

\[DoubleStruckCapitalM]=Sum[power[\[ScriptCapitalK],n] (-1)^n//treat,{n,0,\[CapitalLambda]/2-1}];
\[DoubleStruckCapitalQ]=DiagonalMatrix@((-1)^(1+Range[\[CapitalLambda]-3]) Range[\[CapitalLambda]-3]);

{f3,f4}=Normal@Series[{2 \[Kappa]t[u].\[DoubleStruckCapitalQ].\[DoubleStruckCapitalM].\[Kappa]t[u],2 \[Kappa][u].\[DoubleStruckCapitalQ].\[DoubleStruckCapitalM].\[Kappa][u]},{g,0,\[CapitalLambda]-2}];
\[Gamma]=Normal@Series[4g (\[DoubleStruckCapitalQ].\[DoubleStruckCapitalM])[[1]].\[Kappa][u],{g,0,\[CapitalLambda]-2}];
p=Normal@Series[2u-4g (\[DoubleStruckCapitalQ].\[DoubleStruckCapitalM])[[1]].\[Kappa]t[u],{g,0,\[CapitalLambda]-2}];
\[CapitalGamma]cusp=4g (\[DoubleStruckCapitalQ].\[DoubleStruckCapitalM])[[1,1]];


ridpsi={PolyGamma[0,z_]->HarmonicNumber[z-1]-EulerGamma,PolyGamma[n_/;n>0,z_]->(-1)^(n+1)n!(Zeta[n+1]-HarmonicNumber[z-1,n+1])};
harmdown=HarmonicNumber[n_,r_:1]->n^-r+HarmonicNumber[-1+n,r];
harmup=HarmonicNumber[n_,r_:1]->-(1+n)^-r+HarmonicNumber[1+n,r];

x[u_]:=(u+Sqrt[u^2-(2g)^2])/2
repx={xp->x[u+I/2],xm->x[u-I/2]};



\[Mu]exp=1/t (BesselJ[0,2g t]-1) (2E^(t/2) Cos[u t]-BesselJ[0,2g t]-1)/(E^t-1)//treat;

\[Mu][u_]:=(\[Pi] g^2 Sech[\[Pi] u])(-((4  (1+g^2/xm^2) (1+g^2/xp^2))/((1+4 u^2) Sqrt[(1-g^2/xm^2) (1-g^2/xp^2)] (1-g^2/(xm xp)))))^\[Eta] Exp[\[Mu]exp+f3-f4]
\[Mu][u]/(2Pi)Exp[I p \[Sigma]-\[Gamma] \[Tau]];
nonexp=\[Mu][u]/(2Pi)Exp[I p \[Sigma]-\[Gamma] \[Tau]]/.Exp[_]->1;
exp=\[Mu][u]/(2Pi)Exp[I p \[Sigma]-\[Gamma] \[Tau]]/nonexp;
nonexpser=Series[(Together/@(nonexp/.{xp->Simplify[Series[xp/.repx,{g,0,\[CapitalLambda]-4},Assumptions->u>0],u>0],xm->Simplify[Series[xm/.repx,{g,0,\[CapitalLambda]-4},Assumptions->u>0],u>0]}))/.Power[(-I+2 u),k_:1]->Power[(4 u^2+1)/(I+2 u),k],{g,0,\[CapitalLambda]}];
integrand=exp nonexpser;


(* Quasi-shuffle algebra *)
sha[a_Plus]:=sha[Sequence@@#]&/@a
sha[a___,Z[m1___]^n1_,c___]:=sha[a,Sequence@@ConstantArray[Z[m1],n1],c]
sha[a__,b_,c_]:=sha[a,sha[b,c]]
sha[a___,b_Plus]:=sha[a,#]&/@b
sha[Z[a_],(c_:1) Z[b__]]/;FreeQ[c,Z]:=Expand[c*Block[{i},Plus@@(Table[Insert[Z[b],a,i],{i,1,Length[Z[b]]+1}]~Join~Table[ReplacePart[Z[b],i->Z[b][[i]]+a],{i,1,Length[Z[b]]}])]]
sha[a_,b_]/;FreeQ[a,Z]||FreeQ[b,Z]:=a b
sha[a__]:=a


integrate[f_]:=Block[{temp1,k0res,part1,part2,part3,k,e,r},
temp1=2Pi I f/.u->(2k+1)/2I+e/.{PolyGamma[i_,b__]:>PolyGamma[i,Expand[b]],Sech[(e+1/2 I (1+2 k)) \[Pi]]->-I (-1)^k Csch[e \[Pi]]}/.{PolyGamma[m_,1+I e-k]->(-1)^m (I e-k)^(-1-m) m!+PolyGamma[m,I e-k],PolyGamma[m_,2-I e+k]->(-1)^m (1-I e+k)^(-1-m) m!+PolyGamma[m,1-I e+k]}/.PolyGamma[m_,I e-k]->(-1)^m PolyGamma[m,1-I e+k]-\[Pi] (-I)^(m+1)D[Coth[\[Pi] e],{e,m}]/.ridpsi;
k0res=Coefficient[Series[temp1/.k->0,{e,0,-1}],1/e]/.ridpsi//Expand;
temp1=Apart[Expand[Coefficient[Series[temp1,{e,0,-1}],1/e]/.ridpsi] /.E^(-\[Sigma]-2 k \[Sigma])->(-Exp[-2\[Sigma]])^k Exp[-\[Sigma]]/(-1)^k,k]//Expand;
part3=temp1/.{Power[k+1,__]->0,Power[k,__]->0};
part1=(temp1-part3)/.Power[k+1,__]->0;
part2=(temp1-part3)/.Power[k,__]->0;
part1=sha[Expand[part1/.harmdown]/.HarmonicNumber[k-1,n_:1]->Z[n]]/.Times[a___,k^n_,b___,(-E^(-2 \[Sigma]))^k,Z[m__]]->a b HPL[{-n,m},-E^(-2 \[Sigma])]/.Times[a___,k^n_,b___,(-E^(-2 \[Sigma]))^k]->a b HPL[{-n},-E^(-2 \[Sigma])];
part2=sha[part2/.k->k-1/.(-E^(-2 \[Sigma]))^(-1+k)->(-E^(-2 \[Sigma]))^k/(-E^(-2 \[Sigma]))/.HarmonicNumber[k-1,n_:1]->Z[n]]-(part2/.k->0)/.Times[a___,k^n_,b___,(-E^(-2 \[Sigma]))^k,Z[m__]]->a b HPL[{-n,m},-E^(-2 \[Sigma])]/.Times[a___,k^n_,b___,(-E^(-2 \[Sigma]))^k]->a b HPL[{-n},-E^(-2 \[Sigma])];
part3=sha[part3/.HarmonicNumber[k,n_:1]->Z[n]]-(part3/.k->0)/.Times[b___,(-E^(-2 \[Sigma]))^k,Z[m__]]->b/(1+E^(-2 \[Sigma])) HPL[{m},-E^(-2 \[Sigma])]/.Times[b___,(-E^(-2 \[Sigma]))^k]->  b/(1+E^(-2 \[Sigma]));
temp1=Collect[part1+part2+part3+k0res,Exp[-\[Sigma]],Expand];
temp1=temp1/.\[Sigma]->-1/2Log[x](*/.Log[x]->HPL[{0},x]*)
]


integrate[integrand]

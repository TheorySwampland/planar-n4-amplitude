(* Normal-cone pullback of the alphabet along the exact collinear insertion. *)

workDirectory=DirectoryName[$InputFileName];
kinematic=Get[FileNameJoin[{workDirectory,"qbar-collinear-kinematic-result.wl"}]];
Get[FileNameJoin[{workDirectory,"source","arxiv-2411.01571v3","anc","AntipodalAlphabet.m"}]];
kinematicRule=Thread[{u1,u2,u3,v1,v2}->Join[kinematic["u"][[1;;3]],kinematic["v"][[1;;2]]]];
rootPolynomial=Map[Factor[ReplaceAll[Last[#]^2,kinematicRule]]&,fourPointRoots];
Print["Root polynomial leading terms: ",Map[Factor[ReplaceAll[#,eps->0]]&,rootPolynomial]];

valuation[expression_]:=Module[{num,den,numOrder,denOrder},
    {num,den}=Through[{Numerator,Denominator}[Factor[expression]]];
    numOrder=Min[Map[#[[1,1]]&,CoefficientRules[num,eps]]];
    denOrder=Min[Map[#[[1,1]]&,CoefficientRules[den,eps]]];
    {numOrder-denOrder,Factor[Coefficient[num,eps,numOrder]/Coefficient[den,eps,denOrder]]}
];

rationalIndex=Complement[Range[56],{43,44}];
rationalLeading=Map[
    Function[index,index->valuation[ReplaceAll[aletters[[index,2,1]],kinematicRule]]],
    rationalIndex
];
Print["Rational-letter valuation and leading factor: ",rationalLeading];

(* Choose analytic roots with positive limits in the positive simplex.
   sqrt3 has the oriented continuation agreeing with the positive root for
   eps>0 and tau<u/v. Its sign is recorded, not silently reset at tau=u/v. *)
rootLimit={rad/(1+tau),1-u,tau*(1-u-v)/(1+tau),v/(1+tau)};
rootTaylor=Table[Module[{p0,p1,p2,r0},
    r0=rootLimit[[i]];
    p1=Factor[SeriesCoefficient[rootPolynomial[[i]],{eps,0,1}]];
    p2=Factor[SeriesCoefficient[rootPolynomial[[i]],{eps,0,2}]];
    r0+eps*p1/(2*r0)+eps^2*(p2/(2*r0)-p1^2/(8*r0^3))
],{i,4}];
AppendTo[rootTaylor,eps*(1-u-v)*(u-tau*v)/((1-eps+eps^2)*(1-eps+tau))];
rootRule=Thread[Map[First,fourPointRoots]->rootTaylor];

logLeading[arg_]:=logLeading[arg]=Module[{series,coeff,index},
    series=Normal[Series[ReplaceAll[ReplaceAll[arg,rootRule],kinematicRule],{eps,0,2}]];
    coeff=Table[Factor[Coefficient[series,eps,i]],{i,0,2}];
    index=SelectFirst[Range[Length[coeff]],coeff[[#]]=!=0&,Missing["Unresolved"]];
    If[MissingQ[index],Return[Missing["Unresolved",arg]]];
    {index-1,coeff[[index]]}
];
algebraicLeading[index_Integer]:=Module[{expr,terms,pieces,leading},
    expr=aletters[[index,2]];
    terms=If[Head[expr]===Plus,Apply[List,expr],{expr}];
    pieces=Map[Function[term,Module[{log,coefficient},
        log=First[Cases[term,Log[_],{0,Infinity}]];
        coefficient=Cancel[term/log];
        {coefficient,logLeading[log[[1]]]}
    ]],terms];
    If[!FreeQ[pieces,_Missing],Return[index->Missing["Unresolved"]]];
    leading={Total[Map[#[[1]]*#[[2,1]]&,pieces]],
        Factor[Apply[Times,Map[#[[2,2]]^#[[1]]&,pieces]]]};
    index->leading
];
algebraicIndex=Complement[Range[57,93],{73,76,87}];
algebraicNormal=Map[algebraicLeading,algebraicIndex];
Print["Algebraic-letter normal cone: ",algebraicNormal];
allNormal=SortBy[Join[rationalLeading,algebraicNormal],First];
Export[FileNameJoin[{workDirectory,"qbar-collinear-alphabet.json"}],
    Map[<|
        "original_index"->First[#],
        "epsilon_power"->#[[2,1]],
        "leading_factor"->ToString[#[[2,2]],InputForm]
    |>&,allNormal],"RawJSON"];
Put[<|
    "rootPolynomial"->rootPolynomial,
    "radSquared"->Factor[ReplaceAll[rootPolynomial[[1]]*(1+tau)^2,eps->0]],
    "rootBranch"->"sqrt3=eps*(1-u-v)*(u-tau*v)/((1-eps+eps^2)*(1-eps+tau))",
    "rationalLeading"->rationalLeading,
    "algebraicLeading"->algebraicNormal
|>,
    FileNameJoin[{workDirectory,"qbar-collinear-alphabet-result.wl"}]];

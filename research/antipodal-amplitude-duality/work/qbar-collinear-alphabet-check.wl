(* Check the chosen analytic branch and powers against original alphabet data. *)

workDirectory=DirectoryName[$InputFileName];
kinematic=Get[FileNameJoin[{workDirectory,"qbar-collinear-kinematic-result.wl"}]];
normal=Get[FileNameJoin[{workDirectory,"qbar-collinear-alphabet-result.wl"}]];
Get[FileNameJoin[{workDirectory,"source","arxiv-2411.01571v3","anc","AntipodalAlphabet.m"}]];
kinematicRule=Thread[{u1,u2,u3,v1,v2}->Join[kinematic["u"][[1;;3]],kinematic["v"][[1;;2]]]];
allNormal=Join[normal["rationalLeading"],normal["algebraicLeading"]];
point={u->1/5,v->1/3,tau->1/4};
radRule=rad->Sqrt[ReplaceAll[normal["radSquared"],point]];

relativeError[index_Integer,power_Integer,factor_,regulator_]:=Module[{actual,leading},
    actual=N[ReplaceAll[ReplaceAll[ReplaceAll[ReplaceAll[
        Exp[aletters[[index,2]]],fourPointRoots],kinematicRule],point],eps->regulator],60];
    leading=N[regulator^power*ReplaceAll[ReplaceAll[factor,radRule],point],60];
    Abs[actual/leading-1]
];
errors=Table[
    Map[relativeError[#[[1]],#[[2,1]],#[[2,2]],regulator]&,allNormal],
    {regulator,{1/10000,1/100000}}
];
Print["Max relative errors at eps=10^-4,10^-5: ",Map[Max,errors]];
Print["Error ratio: ",Max[errors[[1]]]/Max[errors[[2]]]];
Print["Worst original indices: ",Map[allNormal[[First[Ordering[#,-1]],1]]&,errors]];
If[Max[errors[[2]]]>1/1000,Exit[1]];

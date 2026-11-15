(* Exact rational zero divisors of the active remainder alphabet. *)

workDirectory=DirectoryName[$InputFileName];
kinematic=Get[FileNameJoin[{workDirectory,"qbar-collinear-kinematic-result.wl"}]];
Get[FileNameJoin[{workDirectory,"source","arxiv-2411.01571v3","anc","AntipodalAlphabet.m"}]];
source=Import[FileNameJoin[{workDirectory,"qbar-left-remainder-symbol.json"}],"RawJSON"];
active=Union[Flatten[Map[#["word"]&,source]]];
kinRule=Thread[{u1,u2,u3,v1,v2}->Join[kinematic["u"][[1;;3]],kinematic["v"][[1;;2]]]];
root=Map[First,fourPointRoots];
rootSquare=Map[First[#]^2->Last[#]^2&,fourPointRoots];
argument=Union[Flatten[Map[Cases[aletters[[#,2]],Log[arg_]:>arg,{0,Infinity}]&,active]]];
norm[arg_]:=Module[{appearing,answer},
    appearing=Select[root,!FreeQ[arg,#]&];
    answer=If[appearing==={},arg,Expand[arg*ReplaceAll[arg,First[appearing]->-First[appearing]]]];
    answer=ReplaceAll[answer,rootSquare];
    If[!FreeQ[answer,Apply[Alternatives,root]],Print["Unresolved radical: ",arg];Abort[]];
    Factor[ReplaceAll[answer,kinRule]]
];
norms=Map[norm,argument];
polynomial=DeleteDuplicates[Flatten[Map[
    Function[expression,Map[First,Join[
        Rest[FactorList[Numerator[expression]]],Rest[FactorList[Denominator[expression]]]
    ]]],norms]]];
polynomial=Select[polynomial,!FreeQ[#,eps]||!FreeQ[#,tau]&];
Export[FileNameJoin[{workDirectory,"qbar-left-remainder-divisor.json"}],
    Map[ToString[#,InputForm]&,polynomial],"RawJSON"];
Print["Active logarithmic arguments: ",Length[argument],"; rational divisor factors: ",Length[polynomial]];
rootPolynomial=Map[Factor[ReplaceAll[Last[#]^2,kinRule]]&,fourPointRoots];
rootDivisor=DeleteDuplicates[Flatten[Map[
    Function[expression,Map[First,Join[
        Rest[FactorList[Numerator[expression]]],Rest[FactorList[Denominator[expression]]]
    ]]],rootPolynomial]]];
rootDivisor=Select[rootDivisor,!FreeQ[#,eps]||!FreeQ[#,tau]&];
Export[FileNameJoin[{workDirectory,"qbar-left-remainder-root-divisor.json"}],
    Map[ToString[#,InputForm]&,rootDivisor],"RawJSON"];
Print["Root-discriminant factors: ",Length[rootDivisor]];

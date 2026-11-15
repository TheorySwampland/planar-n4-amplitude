(* Exact quartic Horn identification: identify-correction.wl *)
base=DirectoryName[$InputFileName];
Get[FileNameJoin[{base,"identify-common.wl"}]];
homogeneous=Get[FileNameJoin[{base,"leading-solution-0-4.m"}]]["leading_nullspace"];
operatorFile=FileNameJoin[{base,"horn-nullspace-7.m"}];
operators=If[FileExistsQ[operatorFile],Get[operatorFile],
    Table[
        op=Table[horn[homogeneous[[n]]/r,dir],{dir,1,3}];
        Print["NULLSPACE OPERATOR ",n," ",InputForm[op]];op,
        {n,Length[homogeneous]}
    ]
];
Put[operators,operatorFile];
polynomialEquations[expressions_]:=Module[{functions,raw},
    functions=Sort[DeleteDuplicates[Cases[expressions,G[_,_],Infinity]]];
    raw=Flatten[Table[Numerator[Together[Coefficient[Expand[expr],fun]*If[oddQ[fun[[1]],fun[[2]]],r,1]]],{expr,expressions},{fun,functions}]];
    DeleteCases[DeleteDuplicates[Flatten[Map[Function[poly,Map[Last,CoefficientRules[poly,{u,v,w}]]],DeleteCases[raw,0]]]],0]
];
unknowns=Array[z,Length[homogeneous]];
operatorCombination=unknowns.operators;
report=Import[FileNameJoin[{base,"identification.json"}],"RawJSON"];
Do[
    q=4-p;
    partFile=FileNameJoin[{base,"leading-solution-"<>ToString[p]<>"-"<>ToString[q]<>".m"}];
    If[!FileExistsQ[partFile],Print["MISSING PARTICULAR ",{p,q}];Exit[]];
    part=Get[partFile];
    eqs=polynomialEquations[operatorCombination+part["full_residual"]];
    arrays=CoefficientArrays[eqs,unknowns];matrix=Normal[arrays[[2]]];rhs=-Normal[arrays[[1]]];
    solution=Quiet[LinearSolve[matrix,rhs]];ns=NullSpace[matrix];
    If[!VectorQ[solution],Print["CORRECTION INCONSISTENT ",{p,q}];Abort[]];
    pure=Expand[part["T"]+solution.homogeneous];
    fullResidual=Map[canonical,part["full_residual"]+solution.operators];
    Print["FINAL QUARTIC ",{p,q}," NULLITY ",Length[ns]," RESIDUAL ",fullResidual," T ",InputForm[pure]];
    If[fullResidual=!={0,0,0},Abort[]];
    Put[pure/r,FileNameJoin[{base,"coefficient-"<>ToString[p]<>"-"<>ToString[q]<>".m"}]];
    report[ToString[{p,q}]]=<|"consistent"->True,"T"->ToString[pure,InputForm],"vector"->Map[ToString[#,InputForm]&,Table[Coefficient[pure,G[7,n]],{n,196,225}]],"nullity"->Length[ns],"nullspace"->Map[ToString[Expand[#.homogeneous],InputForm]&,ns],"full_horn_residual"->Map[ToString[#,InputForm]&,fullResidual],"method"->"highest-weight first-coproduct system followed by exact seven-dimensional lower-weight correction"|>;
    Export[FileNameJoin[{base,"identification.json"}],report,"RawJSON"],
    {p,0,4}
];

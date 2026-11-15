(* Exact quartic Horn identification: identify-leading.wl *)
base=DirectoryName[$InputFileName];
Get[FileNameJoin[{base,"identify-common.wl"}]];
Do[coefficient[p,3-p]=Get[FileNameJoin[{base,"coefficient-"<>ToString[p]<>"-"<>ToString[3-p]<>".m"}]],{p,0,3}];
coefficient[p_,q_]/;p<0||q<0:=0;
rootDerivative[expr_,dir_]:=D[expr,coordinates[[dir]]]+D[delta,coordinates[[dir]]]*D[expr,r]/(2*r);
qlog=Table[-D[delta,var]/(2*delta),{var,coordinates}];
leading=Table[
    aa=ConstantArray[0,{3,3}];
    xx=coordinates[[dir]];
    others=DeleteCases[Range[3],dir];
    aa[[dir,dir]]=xx^2*(1-xx);
    Do[aa[[Min[dir,j],Max[dir,j]]]=-xx^2*coordinates[[j]],{j,others}];
    aa[[Min[others],Max[others]]]=-u*v*w;
    bb=-xx*coordinates;bb[[dir]]=xx*(1-3*xx);
    beta=Table[bb[[j]]+2*aa[[j,j]]*qlog[[j]]+
        Sum[If[k==j,0,aa[[Min[j,k],Max[j,k]]]*qlog[[k]]],{k,1,3}],{j,1,3}];
    Table[
        (Sum[aa[[j,k]]*rootDerivative[dlog[[k,letter]],j],{j,1,3},{k,j,3}]+
         Sum[beta[[j]]*dlog[[j,letter]],{j,1,3}])/r,
        {letter,1,9}
    ],
    {dir,1,3}
];
leading=Table[Factor[reduceCoefficient[leading[[dir,letter]],letter<=6]],{dir,1,3},{letter,1,9}];
Print["LEADING LETTER COEFFICIENTS ",InputForm[leading]];
Put[leading,FileNameJoin[{base,"horn-leading-letter.m"}]];
unknowns=Table[x[n],{n,196,225}];
trial=unknowns.Table[G[7,n],{n,196,225}]/r;
operators=Table[canonical[Sum[
    leading[[dir,letter]]*Sum[x[n]*Coefficient[heads[[letter]][7],g[n]],{n,196,225}],
    {letter,1,9}]],{dir,1,3}];
Put[operators,FileNameJoin[{base,"horn-leading-7.m"}]];
Print["LEADING OPERATORS READY"];
polynomialEquations[expressions_]:=Module[{functions,raw},
    functions=Sort[DeleteDuplicates[Cases[expressions,G[_,_],Infinity]]];
    raw=Flatten[Table[Numerator[Together[Coefficient[Expand[expr],fun]*If[oddQ[fun[[1]],fun[[2]]],r,1]]],{expr,expressions},{fun,functions}]];
    DeleteCases[DeleteDuplicates[Flatten[Map[Function[poly,Map[Last,CoefficientRules[poly,{u,v,w}]]],DeleteCases[raw,0]]]],0]
];
fullSource[p_,q_,dir_]:=Switch[dir,1,theta[coefficient[p-1,q]+coefficient[p,q-1],1],2,-theta[coefficient[p,q-1],2],3,-theta[coefficient[p-1,q],3]];
Do[
    q=4-p;
    leadingSource={u*qlog[[1]]*(coefficient[p-1,q]+coefficient[p,q-1]),-v*qlog[[2]]*coefficient[p,q-1],-w*qlog[[3]]*coefficient[p-1,q]};
    eqs=polynomialEquations[operators-leadingSource];
    arrays=CoefficientArrays[eqs,unknowns];mat=Normal[arrays[[2]]];rhs=-Normal[arrays[[1]]];
    solution=Quiet[LinearSolve[mat,rhs]]; ns=NullSpace[mat];
    Print["LEADING ",{p,q}," EQS ",Length[eqs]," NULLITY ",Length[ns]," SOLUTION ",VectorQ[solution]];
    If[!VectorQ[solution],Abort[]];
    pure=Expand[solution.Table[G[7,n],{n,196,225}]];
    homogeneous=Map[Expand[#.Table[G[7,n],{n,196,225}]]&,ns];
    fullResidual=Table[canonical[horn[pure/r,dir]-fullSource[p,q,dir]],{dir,1,3}];
    Print["FULL RESIDUAL ",{p,q}," ",InputForm[fullResidual]];
    Put[<|"T"->pure,"leading_nullspace"->homogeneous,"full_residual"->fullResidual|>,FileNameJoin[{base,"leading-solution-"<>ToString[p]<>"-"<>ToString[q]<>".m"}]];
    Export[FileNameJoin[{base,"leading-solution-"<>ToString[p]<>"-"<>ToString[q]<>".json"}],<|"p"->p,"q"->q,"T"->ToString[pure,InputForm],"vector"->Map[ToString[#,InputForm]&,solution],"leading_nullspace"->Map[ToString[#,InputForm]&,homogeneous],"full_residual"->Map[ToString[#,InputForm]&,fullResidual]|>,"RawJSON"],
    {p,0,4}
];

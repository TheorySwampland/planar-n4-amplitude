(* Necessary weight-six component of the degree-two source-free equation. *)
necessaryBase=DirectoryName[$InputFileName];
Get[FileNameJoin[{necessaryBase,"..","joint-mellin","identify-common.wl"}]];
base=necessaryBase;
jointBase=FileNameJoin[{base,"..","joint-mellin"}];
operator=Get[FileNameJoin[{jointBase,"horn-leading-7.m"}]][[3]];
degreeOne=Get[FileNameJoin[{base,"necessary.m"}]];
indices=Range[196,225];
unknowns=Map[x,indices];
qlog=-D[delta,w]/(2*delta);
free=Array[c,4];
previous={degreeOne["S10"]["particular"]+free.degreeOne["S10"]["nullspace"],
    free.degreeOne["S01"]["nullspace"],0};
primitiveData=Import[FileNameJoin[{base,"..","four-loop-kernel","odd-structure.json"}],"RawJSON"];
primitiveRow=ConstantArray[0,30];
Scan[Function[entry,primitiveRow[[entry["index"]-195]]=ToExpression[entry["coefficient"]]],
    primitiveData["odd_functional"]];

polynomialEquations[expression_]:=Module[{functions,raw},
    functions=DeleteDuplicates[Cases[expression,G[_,_],Infinity]];
    raw=Map[Function[fun,Numerator[Together[Coefficient[Expand[expression],fun]*
        If[oddQ[fun[[1]],fun[[2]]],r,1]]]],functions];
    DeleteCases[DeleteDuplicates[Flatten[Map[
        Function[polynomial,Map[Last,CoefficientRules[polynomial,{u,v,w}]]],raw
    ]]],0]
];
encode[expression_]:=ToString[expression,InputForm];
result=<|"scope"->"Necessary weight-six component of source-free Lw only; lower-weight residual not imposed",
    "odd_indices"->indices|>;
exact=<||>;
Do[
    name={"S20","S11","S02"}[[case]];
    source=-w*qlog*previous[[case]]/r;
    variables=If[case==3,unknowns,Join[unknowns,free]];
    equations=polynomialEquations[operator-source];
    arrays=CoefficientArrays[equations,variables];
    matrix=Normal[arrays[[2]]];
    rhs=-Normal[arrays[[1]]];
    solution=Quiet[LinearSolve[matrix,rhs]];
    If[!VectorQ[solution],Print["Leading necessary system inconsistent: ",name];Abort[]];
    nullspace=NullSpace[matrix];
    residual=canonical[ReplaceAll[operator-source,Thread[variables->solution]]];
    If[residual=!=0,Print["Leading identity residual: ",name," ",InputForm[residual]];Abort[]];
    pure=Expand[Take[solution,30].Map[G[7,#]&,indices]];
    pureNull=Map[Expand[Take[#,30].Map[G[7,#]&,indices]]&,nullspace];
    result[name]=<|"equation_count"->Length[equations],"rank"->MatrixRank[matrix],
        "nullity"->Length[nullspace],"particular"->encode[pure],
        "particular_vector"->Map[encode,solution],"nullspace"->Map[encode,pureNull],
        "nullspace_vectors"->Map[encode,nullspace,{2}],
        "primitive_particular"->encode[primitiveRow.Take[solution,30]],
        "primitive_nullspace"->Map[encode,Map[primitiveRow.Take[#,30]&,nullspace]],
        "leading_residual"->encode[residual]|>;
    exact[name]=<|"variables"->variables,"particular_vector"->solution,
        "nullspace_vectors"->nullspace,"particular"->pure,"nullspace"->pureNull|>;
    Print[name," rank/nullity ",{MatrixRank[matrix],Length[nullspace]},
        " primitive ",primitiveRow.Take[solution,30],
        " null images ",Map[primitiveRow.Take[#,30]&,nullspace]],
    {case,1,3}
];
Put[exact,FileNameJoin[{base,"necessary-leading.m"}]];
Export[FileNameJoin[{base,"necessary-leading.json"}],result,"RawJSON"];

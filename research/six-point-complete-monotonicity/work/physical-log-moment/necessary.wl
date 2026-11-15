(* Source-free third Horn equation: exact degree-one affine pure-basis spaces. *)
necessaryBase=DirectoryName[$InputFileName];
Get[FileNameJoin[{necessaryBase,"..","joint-mellin","identify-common.wl"}]];
base=necessaryBase;
jointBase=FileNameJoin[{base,"..","joint-mellin"}];

indices=Range[100,112];
unknowns=Map[x,indices];
operator=Get[FileNameJoin[{jointBase,"horn-operator-6.m"}]][[3]];
h2=(-G[5,49]+G[5,53]+G[5,54])/(4*r);
zeroResidual=horn[h2,3];
If[zeroResidual=!=0,Print["Zero-degree source-free identity failed: ",InputForm[zeroResidual]];Abort[]];
sources={-theta[h2,3],0};

polynomialEquations[expression_]:=Module[{functions,raw},
    functions=DeleteDuplicates[Cases[expression,G[_,_],Infinity]];
    raw=Map[Function[fun,Numerator[Together[Coefficient[Expand[expression],fun]*
        If[oddQ[fun[[1]],fun[[2]]],r,1]]]],functions];
    DeleteCases[DeleteDuplicates[Flatten[Map[
        Function[polynomial,Map[Last,CoefficientRules[polynomial,{u,v,w}]]],raw
    ]]],0]
];
primitiveData=Import[FileNameJoin[{jointBase,"cubic-primitive.json"}],"RawJSON"];
primitiveRow=Map[ToExpression,primitiveData["functional"]];
encode[expression_]:=ToString[expression,InputForm];
result=<|"scope"->"Necessary source-free Lw equation only; no purity or full-source identification",
    "zero_degree_residual"->encode[zeroResidual],"odd_indices"->indices|>;
exact=<||>;
Do[
    name=If[case==1,"S10","S01"];
    equations=polynomialEquations[operator-sources[[case]]];
    arrays=CoefficientArrays[equations,unknowns];
    matrix=Normal[arrays[[2]]];
    rhs=-Normal[arrays[[1]]];
    solution=Quiet[LinearSolve[matrix,rhs]];
    If[!VectorQ[solution],Print["Pure necessary system inconsistent: ",name];Abort[]];
    nullspace=NullSpace[matrix];
    residual=canonical[ReplaceAll[operator,Thread[unknowns->solution]]-sources[[case]]];
    If[residual=!=0,Print["Necessary identity residual: ",name," ",InputForm[residual]];Abort[]];
    pure=Expand[solution.Map[G[6,#]&,indices]];
    pureNull=Map[Expand[#.Map[G[6,#]&,indices]]&,nullspace];
    result[name]=<|
        "equation_count"->Length[equations],"rank"->MatrixRank[matrix],
        "nullity"->Length[nullspace],"particular"->encode[pure],
        "particular_vector"->Map[encode,solution],
        "nullspace"->Map[encode,pureNull],
        "nullspace_vectors"->Map[encode,nullspace,{2}],
        "primitive_particular"->encode[primitiveRow.solution],
        "primitive_nullspace"->Map[encode,primitiveRow.Transpose[nullspace]],
        "full_Lw_residual"->encode[residual]
    |>;
    exact[name]=<|"particular_vector"->solution,"nullspace_vectors"->nullspace,
        "particular"->pure,"nullspace"->pureNull|>;
    Print[name," rank/nullity ",{MatrixRank[matrix],Length[nullspace]},
        " particular ",InputForm[pure]," primitive ",primitiveRow.solution,
        " null images ",primitiveRow.Transpose[nullspace]],
    {case,1,2}
];
Put[exact,FileNameJoin[{base,"necessary.m"}]];
Export[FileNameJoin[{base,"necessary.json"}],result,"RawJSON"];

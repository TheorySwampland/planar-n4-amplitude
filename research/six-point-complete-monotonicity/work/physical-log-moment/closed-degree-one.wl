(* New weighted elimination: physical zero moment and bounded degree-one test. *)
physicalBase=DirectoryName[$InputFileName];
Get[FileNameJoin[{physicalBase,"..","joint-mellin","identify-common.wl"}]];
base=physicalBase;
jointBase=FileNameJoin[{base,"..","joint-mellin"}];

opX[f_]:=canonical[u*(f+theta[f,1]+theta[f,3])];
opY[f_]:=canonical[v*(f+theta[f,2]+theta[f,3])];
opC[f_]:=canonical[f+theta[f,1]+theta[f,2]];
opK[f_]:=canonical[theta[theta[f,2],1]-theta[opY[f],1]-theta[opX[f],2]];
opD0from[lu_,lv_]:=canonical[opY[lu]-theta[lu,2]+theta[lv,1]-opX[lv]];
opD0[f_]:=opD0from[horn[f,1],horn[f,2]];
opDs[f_]:=canonical[theta[theta[f,2]-opY[f],1]];
opDt[f_]:=canonical[opK[f]+theta[theta[f,2],1]];

j00=G[3,13]/r;
j01=-G[4,26]/(2*r);
j10=-G[4,27]/(2*r);
j02=G[5,49]/(4*r);
j11=(G[5,49]+G[5,51]-G[5,50])/(4*r);
h00=(-G[5,49]+G[5,53]+G[5,54])/(4*r);
d0h00=opD0[h00];
zeroResidual=canonical[d0h00-opK[opC[j01]]];
Print["WEIGHTED ZERO RESIDUAL ",InputForm[zeroResidual]];
Put[zeroResidual,FileNameJoin[{base,"closed-zero-residual.m"}]];
If[zeroResidual=!=0,Abort[]];

source10=canonical[opK[opC[j11+Z[2]*j00]]-d0h00-opDs[h00]];
source01=canonical[opK[opC[2*j02+2*Z[2]*j00]]-opDt[h00]];
Put[<|"source10"->source10,"source01"->source01|>,
    FileNameJoin[{base,"closed-degree-one-source.m"}]];
Print["PERIOD SOURCE IDENTITY ",canonical[opK[opC[j00]]-theta[theta[j00,2],1]]];

necessary=Get[FileNameJoin[{base,"necessary.m"}]];
cached=Get[FileNameJoin[{jointBase,"horn-operator-6.m"}]];
indices=Range[100,112];
unknowns=Array[c,4];
polynomialEquations[expr_]:=Module[{functions,raw},
    functions=DeleteDuplicates[Cases[expr,G[_,_],Infinity]];
    raw=Map[Function[fun,Numerator[Together[Coefficient[Expand[expr],fun]*
        If[oddQ[fun[[1]],fun[[2]]],r,1]]]],functions];
    DeleteCases[DeleteDuplicates[Flatten[Map[
        Function[polynomial,Map[Last,CoefficientRules[polynomial,{u,v,w,Z[2]}]]],raw
    ]]],0]
];
report=<|"scope"->"Closed weighted equations; degree-one test in supplied pure G6 basis only",
    "physical_zero_residual"->ToString[zeroResidual,InputForm]|>;
Do[
    name=If[case==1,"S10","S01"];
    pure=necessary[name]["particular"]+unknowns.necessary[name]["nullspace"];
    rules=Thread[Map[x,indices]->Table[Coefficient[Expand[pure],G[6,n]],{n,indices}]];
    operators=ReplaceAll[cached[[{1,2}]],rules];
    lhs=opD0from[operators[[1]],operators[[2]]];
    rhs=If[case==1,source10,source01];
    equations=polynomialEquations[lhs-rhs];
    arrays=CoefficientArrays[equations,unknowns];
    matrix=Normal[arrays[[2]]];right=-Normal[arrays[[1]]];
    solution=Quiet[LinearSolve[matrix,right]];
    report[name]=<|"consistent"->VectorQ[solution],"rank"->MatrixRank[matrix],
        "augmented_rank"->MatrixRank[Join[matrix,Transpose[{right}],2]],
        "equation_count"->Length[equations]|>;
    Put[<|"lhs"->lhs,"rhs"->rhs,"matrix"->matrix,"right"->right|>,
        FileNameJoin[{base,"closed-degree-one-"<>name<>".m"}]];
    Print["PURE DEGREE ONE ",name," ",report[name]],
    {case,1,2}
];
Export[FileNameJoin[{base,"closed-degree-one.json"}],report,"RawJSON"];

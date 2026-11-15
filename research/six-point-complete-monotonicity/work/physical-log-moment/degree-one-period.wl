(* Minimal weight-six period extension of the exact degree-one constraints. *)
periodBase=DirectoryName[$InputFileName];
Get[FileNameJoin[{periodBase,"..","joint-mellin","identify-common.wl"}]];
base=periodBase;
phi=G[3,13]/r;
opX[f_]:=canonical[u*(f+theta[f,1]+theta[f,3])];
opY[f_]:=canonical[v*(f+theta[f,2]+theta[f,3])];
uvPhi=theta[theta[phi,2],1];
uyPhi=theta[opY[phi],1];
vxPhi=theta[opX[phi],2];
(* G4,26/r=-2 J01 and G4,27/r=-2 J10. *)
d26=canonical[-2*(uyPhi+vxPhi-2*uvPhi)];
d27=canonical[-2*(uyPhi-uvPhi)];
w26=0;
w27=2*theta[phi,3];
unknowns=Join[Array[c,4],{a26,a27}];
polynomialEquations[expressions_]:=Module[{functions,raw},
    functions=DeleteDuplicates[Cases[expressions,G[_,_],Infinity]];
    raw=Flatten[Table[Numerator[Together[Coefficient[Expand[expr],fun]*
        If[oddQ[fun[[1]],fun[[2]]],r,1]]],{expr,expressions},{fun,functions}]];
    DeleteCases[DeleteDuplicates[Flatten[Map[
        Function[polynomial,Map[Last,CoefficientRules[polynomial,{u,v,w,Z[2]}]]],raw
    ]]],0]
];
report=<|"ansatz"->"supplied odd G6 plus zeta2*(a26 G426+a27 G427)/r; zeta3 Phi is a free homogeneous product"|>;
Do[
    data=Get[FileNameJoin[{base,"closed-degree-one-"<>name<>".m"}]];
    residuals={data["lhs"]+Z[2]*(a26*d26+a27*d27)-data["rhs"],
        Z[2]*(a26*w26+a27*w27)};
    eqs=polynomialEquations[residuals];
    arrays=CoefficientArrays[eqs,unknowns];matrix=Normal[arrays[[2]]];rhs=-Normal[arrays[[1]]];
    solution=Quiet[LinearSolve[matrix,rhs]];
    report[name]=<|"consistent"->VectorQ[solution],"rank"->MatrixRank[matrix],
        "augmented_rank"->MatrixRank[Join[matrix,Transpose[{rhs}],2]],
        "equation_count"->Length[eqs]|>;
    Put[<|"residuals"->residuals,"matrix"->matrix,"rhs"->rhs|>,
        FileNameJoin[{base,"degree-one-period-"<>name<>".m"}]];
    Print[name," ",report[name]],
    {name,{"S10","S01"}}
];
Export[FileNameJoin[{base,"degree-one-period.json"}],report,"RawJSON"];

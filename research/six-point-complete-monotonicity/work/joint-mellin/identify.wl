(* Exact cubic pure-function solvability test; quartics use the two companion scripts. *)
base=DirectoryName[$InputFileName];
Get[FileNameJoin[{base,"identify-common.wl"}]];
coefficient[0,0]=G[3,13]/r;
coefficient[1,0]=-G[4,27]/(2*r);
coefficient[0,1]=-G[4,26]/(2*r);
coefficient[2,0]=G[5,51]/(4*r);
coefficient[0,2]=G[5,49]/(4*r);
coefficient[1,1]=(G[5,49]+G[5,51]-G[5,50])/(4*r);
coefficient[p_,q_]/;p<0||q<0:=0;
source[p_,q_,direction_]:=Switch[direction,
    1,theta[coefficient[p-1,q]+coefficient[p,q-1],1],
    2,-theta[coefficient[p,q-1],2],
    3,-theta[coefficient[p-1,q],3]
];
encode[expression_]:=ToString[expression,InputForm];

Do[
    residual=canonical[horn[coefficient[p,n-p],direction]-source[p,n-p,direction]];
    If[residual=!=0,Print["KNOWN RAY FAILURE ",{p,n-p,direction}," ",InputForm[residual]];Abort[]],
    {n,0,2},{p,0,n},{direction,1,3}
];
Print["KNOWN DEGREE ZERO THROUGH TWO HORN IDENTITIES EXACT"];
Export[FileNameJoin[{base,"known-ray.json"}],<|
    "degree"->"0 through 2","horn_residual"->"0 for all eighteen coefficient/direction cases",
    "initial_T"->Flatten[Table[
        <|"p"->p,"q"->n-p,"T"->encode[r*coefficient[p,n-p]]|>,
        {n,0,2},{p,0,n}
    ]]
|>,"RawJSON"];

equations[expressions_]:=Module[{functions,raw},
    functions=Sort[DeleteDuplicates[Cases[expressions,G[_,_],Infinity]]];
    raw=Flatten[Table[
        Numerator[Together[Coefficient[Expand[expression],fun]*
            If[oddQ[fun[[1]],fun[[2]]],r,1]]],
        {expression,expressions},{fun,functions}
    ]];
    DeleteCases[DeleteDuplicates[Flatten[Map[
        Function[polynomial,Map[Last,CoefficientRules[polynomial,{u,v,w}]]],
        DeleteCases[raw,0]
    ]]],0]
];

result=<|"convention"->"T_pq=r[s^p t^q]J; normalized joint Mellin family"|>;
Do[
    weight=n+3;
    unknowns=Table[x[index],{index,odd[weight]}];
    trial=unknowns.Table[G[weight,index],{index,odd[weight]}]/r;
    operatorFile=FileNameJoin[{base,"horn-operator-"<>ToString[weight]<>".m"}];
    operators=If[FileExistsQ[operatorFile],Get[operatorFile],
        Table[Total[Table[
            x[index]*hornBasis[weight,index,direction],{index,odd[weight]}]],
            {direction,1,3}]
    ];
    Put[operators,operatorFile];
    Print["DEGREE ",n," OPERATOR BASIS READY"];
    Do[
        q=n-p;
        equationList=equations[operators-Table[source[p,q,direction],{direction,1,3}]];
        arrays=CoefficientArrays[equationList,unknowns];
        matrix=Normal[arrays[[2]]];
        rhs=-Normal[arrays[[1]]];
        solution=Quiet[LinearSolve[matrix,rhs]];
        nullspace=NullSpace[matrix];
        If[!VectorQ[solution],
            Print["PURE BASIS INCONSISTENT ",{p,q}," EQUATIONS ",Length[equationList]];
            Put[<|"degree"->n,"p"->p,"q"->q,"matrix"->matrix,"rhs"->rhs|>,
                FileNameJoin[{base,"inconsistent-"<>ToString[p]<>"-"<>ToString[q]<>".m"}]];
            result[ToString[{p,q}]]=<|"consistent"->False,"equations"->Length[equationList]|>;
            Export[FileNameJoin[{base,"identification.json"}],result,"RawJSON"];
            Abort[]
        ];
        coefficient[p,q]=Expand[solution.Table[G[weight,index],{index,odd[weight]}]/r];
        fullResidual=Table[canonical[horn[coefficient[p,q],direction]-source[p,q,direction]],
            {direction,1,3}];
        Print["PURE BASIS SOLUTION ",{p,q}," NULLITY ",Length[nullspace],
            " RESIDUAL ",fullResidual," T ",InputForm[r*coefficient[p,q]]];
        result[ToString[{p,q}]]=<|
            "consistent"->True,"equations"->Length[equationList],
            "T"->encode[r*coefficient[p,q]],"nullity"->Length[nullspace],
            "nullspace"->Map[encode[#.Table[G[weight,index],{index,odd[weight]}]]&,nullspace],
            "full_horn_residual"->Map[encode,fullResidual]
        |>;
        Put[coefficient[p,q],FileNameJoin[{base,"coefficient-"<>ToString[p]<>"-"<>ToString[q]<>".m"}]];
        Export[FileNameJoin[{base,"identification.json"}],result,"RawJSON"],
        {p,0,n}
    ],
    {n,3,3}
];

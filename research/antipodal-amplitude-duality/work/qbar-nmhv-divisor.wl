(* Exact rational zero and branch divisors for the complete retained NMHV alphabet. *)

workDirectory=DirectoryName[$InputFileName];
kinematic=Get[FileNameJoin[{workDirectory,"qbar-collinear-kinematic-result.wl"}]];
Get[FileNameJoin[{workDirectory,"source","arxiv-2411.01571v3","anc","AntipodalAlphabet.m"}]];
active=Complement[Range[93],{43,44,73,76,87}];
actualActive=Complement[active,Join[Range[27,34],{55,56}]];
kinRule=Thread[{u1,u2,u3,v1,v2}->Join[kinematic["u"][[1;;3]],kinematic["v"][[1;;2]]]];
root=Map[First,fourPointRoots];
rootSquare=Map[First[#]^2->Last[#]^2&,fourPointRoots];
argument=Union[Flatten[Map[Cases[aletters[[#,2]],Log[arg_]:>arg,{0,Infinity}]&,active]]];

norm[arg_]:=Module[{appearing,answer},
    appearing=Select[root,!FreeQ[arg,#]&];
    answer=If[appearing==={},arg,
        Expand[arg*ReplaceAll[arg,First[appearing]->-First[appearing]]]
    ];
    answer=ReplaceAll[answer,rootSquare];
    If[!FreeQ[answer,Apply[Alternatives,root]],
        Print["Unresolved radical: ",arg];Exit[1]
    ];
    Factor[ReplaceAll[answer,kinRule]]
];

divisor[expressions_]:=Module[{polynomial},
    polynomial=DeleteDuplicates[Flatten[Map[
        Function[expression,Map[First,Join[
            Rest[FactorList[Numerator[expression]]],
            Rest[FactorList[Denominator[expression]]]
        ]]],expressions
    ]]];
    Select[polynomial,!FreeQ[#,eps]||!FreeQ[#,tau]&]
];

norms=Map[norm,argument];
polynomial=divisor[norms];
Export[FileNameJoin[{workDirectory,"qbar-nmhv-divisor.json"}],
    Map[ToString[#,InputForm]&,polynomial],"RawJSON"
];
Print["Active logarithmic arguments: ",Length[argument],
    "; rational divisor factors: ",Length[polynomial]
];
rootPolynomial=Map[Factor[ReplaceAll[Last[#]^2,kinRule]]&,fourPointRoots];
rootDivisor=divisor[rootPolynomial];
Export[FileNameJoin[{workDirectory,"qbar-nmhv-root-divisor.json"}],
    Map[ToString[#,InputForm]&,rootDivisor],"RawJSON"
];
Print["Root-discriminant factors: ",Length[rootDivisor]];
Export[FileNameJoin[{workDirectory,"qbar-nmhv-norm.json"}],
    MapThread[Function[{arg,expression},Module[{owner},
        owner=Select[active,MemberQ[Cases[aletters[[#,2]],Log[value_]:>value,{0,Infinity}],arg]&];
        <|"argument"->ToString[arg,InputForm],
            "norm"->ToString[expression,InputForm],
            "original_letter"->owner,
            "active_original_letter"->Intersection[owner,actualActive],
            "divisor_index"->Map[First[First[Position[polynomial,#]]]&,divisor[{expression}]]
        |>
    ]],{argument,norms}],"RawJSON"
];

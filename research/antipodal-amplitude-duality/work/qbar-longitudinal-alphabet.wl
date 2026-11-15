(* Rationalize the computed normal-cone alphabet before source integration. *)

workDirectory=DirectoryName[$InputFileName];
normalCone=Get[FileNameJoin[{workDirectory,"qbar-collinear-alphabet-result.wl"}]];
w=1-u-v;
splitFraction=(v*x-u*w)*(x+1)/((v+w)^2*x);
tauRational=(v*x-u*w)*(x+1)/((w-v*x)*(x+u));
radRational=(v+w)*(v*x^2+u*w)/((w-v*x)*(x+u));
rootResidual=Factor[Together[
    radRational^2-ReplaceAll[normalCone["radSquared"],tau->tauRational]
]];
If[rootResidual=!=0,Print["Conic rationalization failed: ",rootResidual];Exit[1]];

leading=SortBy[Join[normalCone["rationalLeading"],normalCone["algebraicLeading"]],First];
rationalized=Map[
    Function[rule,First[rule]->{
        Last[rule][[1]],
        Factor[Together[ReplaceAll[Last[rule][[2]],{
            tau->tauRational,rad->radRational
        }]]]
    }],
    leading
];

signedFactor[expr_]:=Join[
    Rest[FactorList[Numerator[expr]]],
    Map[{First[#],-Last[#]}&,Rest[FactorList[Denominator[expr]]]]
];
factorData=Map[Function[rule,First[rule]->signedFactor[Last[rule][[2]]]],rationalized];
factorBasis=DeleteDuplicates[Flatten[Map[Map[First,Last[#]]&,factorData]]];
factorBasis=SortBy[factorBasis,{Exponent[#,x]&,LeafCount}];
longitudinalFactor=Select[factorBasis,!FreeQ[#,x]&];
kinematicFactor=Select[factorBasis,FreeQ[#,x]&];
degreeCount=Counts[Map[Exponent[#,x]&,longitudinalFactor]];
ratioTwoLoop=Import[FileNameJoin[{
    workDirectory,"source","arxiv-2605.28955v2","anc","NMHVFF4pt2LRatioFunction.wxf"
}]];
alphabetIndex=Complement[Range[93],{43,44,73,76,87}];
activePosition=Union[Flatten[Map[#["NonzeroPositions"]&,ratioTwoLoop]]];
activeIndex=alphabetIndex[[activePosition]];
activeFactorData=Select[factorData,MemberQ[activeIndex,First[#]]&];
activeFactor=DeleteDuplicates[Flatten[Map[Map[First,Last[#]]&,activeFactorData]]];
activeLongitudinal=Select[longitudinalFactor,MemberQ[activeFactor,#]&];
activeDegreeCount=Counts[Map[Exponent[#,x]&,activeLongitudinal]];
letterMatrix=Table[
    Prepend[
        Table[Total[Cases[Last[factorData[[i]]],{factorBasis[[j]],power_}:>power]],
            {j,Length[factorBasis]}],
        Last[rationalized[[i]]][[1]]
    ],
    {i,Length[rationalized]}
];
result=<|
    "variable"->x,"tau"->tauRational,"rad"->radRational,
    "endpoint"->{u*w/v,w/v},
    "letter"->rationalized,"factorization"->factorData,
    "factorBasis"->factorBasis,"longitudinalFactor"->longitudinalFactor,
    "kinematicFactor"->kinematicFactor,"degreeCount"->degreeCount,
    "activeTwoLoopIndex"->activeIndex,"activeTwoLoopLongitudinalFactor"->activeLongitudinal,
    "activeTwoLoopDegreeCount"->activeDegreeCount,"letterMatrix"->letterMatrix
|>;
Put[result,FileNameJoin[{workDirectory,"qbar-longitudinal-alphabet-result.wl"}]];
Export[FileNameJoin[{workDirectory,"qbar-longitudinal-alphabet.json"}],<|
    "coordinate"->"x","tau"->ToString[tauRational,InputForm],
    "rad"->ToString[radRational,InputForm],
    "endpoint"->Map[ToString[#,InputForm]&,{u*w/v,w/v}],
    "letter_count"->Length[rationalized],
    "longitudinal_factor"->Map[<|
        "factor"->ToString[#,InputForm],"degree"->Exponent[#,x]
    |>&,longitudinalFactor],
    "kinematic_factor"->Map[ToString[#,InputForm]&,kinematicFactor],
    "active_two_loop_index"->activeIndex,
    "active_two_loop_longitudinal_factor"->Map[<|
        "factor"->ToString[#,InputForm],"degree"->Exponent[#,x]
    |>&,activeLongitudinal],
    "letter_index"->Map[First,rationalized],
    "matrix_basis"->Prepend[Map[ToString[#,InputForm]&,factorBasis],"epsilon"],
    "letter_matrix"->letterMatrix
|>,"RawJSON"];
Print["Letter count: ",Length[rationalized]];
Print["Longitudinal factor degree count: ",degreeCount];
Print["Active two-loop letter count: ",Length[activeIndex]];
Print["Active two-loop longitudinal degree count: ",activeDegreeCount];
Print["Kinematic factor: ",kinematicFactor];

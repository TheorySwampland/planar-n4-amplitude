(* Run once all five degree-four coefficients have passed their Horn identities. *)
base=DirectoryName[$InputFileName];
orders=Table[{p,4-p},{p,0,4}];
coefficientPaths=Map[
    Function[pair,FileNameJoin[{base,"coefficient-"<>ToString[pair[[1]]]<>"-"<>
        ToString[pair[[2]]]<>".m"}]],orders
];
missing=Select[coefficientPaths,!FileExistsQ[#]&];
If[missing=!={},Print["Degree-four coefficient files not yet available: ",missing];Exit[2]];

identification=Import[FileNameJoin[{base,"identification.json"}],"RawJSON"];
Do[
    key=ToString[pair];
    If[!KeyExistsQ[identification,key]||identification[key]["consistent"]=!=True||
        identification[key]["full_horn_residual"]=!={"0","0","0"},
        Print["Completed exact Horn verification missing for ",pair];Exit[2]
    ],
    {pair,orders}
];

rational[value_String]:=ToExpression[StringReplace[value,"\\/"->"/"]];
rational[value_]:=value;
ladderData=Import[FileNameJoin[{base,"..","four-loop-kernel","ladder-map.json"}],"RawJSON"];
firstData=Import[FileNameJoin[{base,"..","four-loop-kernel","first-coproduct.json"}],"RawJSON"];
functionalData=Import[FileNameJoin[{base,"quartic-functional.json"}],"RawJSON"];
indices=ladderData["odd_indices"];
basis=Map[G[7,#]&,indices];
ladderRows=Map[rational,Flatten[ladderData["cyclic_ladders"],1],{2}];
functionalRows=Map[rational,functionalData["functional_rows"],{2}];
candidateExpressions=Map[Expand[r*Get[#]]&,coefficientPaths];
candidateRows=Map[Function[expression,Map[Coefficient[expression,#]&,basis]],candidateExpressions];
If[Map[Expand,candidateExpressions-candidateRows.basis]=!=ConstantArray[0,5]||
    !AllTrue[Flatten[candidateRows],MatchQ[#,_Integer|_Rational]&],
    Print["Candidate contains a prefactor, an unsupported basis function, or non-rational coefficients"];
    Abort[]
];
targetRows=Table[
    lookup=Association[Map[#["index"]->rational[#["coefficient"]]&,firstData["first_coproduct"][letter]]];
    Map[Lookup[lookup,#,0]&,indices],
    {letter,{"yu","yv","yw"}}
];
spanRows=Join[ladderRows,candidateRows];
extraZetaDirection=UnitVector[Length[indices],1];
extendedRows=Append[spanRows,extraZetaDirection];
representation[rows_,target_]:=Module[{solution},
    solution=Quiet[LinearSolve[Transpose[rows],target]];
    If[VectorQ[solution]&&Expand[solution.rows-target]===ConstantArray[0,Length[target]],
        <|"in_span"->True,"coordinates"->Map[ToString[#,InputForm]&,solution]|>,
        <|"in_span"->False|>
    ]
];
encodeMatrix[matrix_]:=Map[ToString[#,InputForm]&,matrix,{2}];
result=<|
    "scope"->"Exact pure degree-four Horn candidates; five completed PDE checks required",
    "candidate_order"->orders,
    "odd_indices"->indices,
    "candidate_rows"->encodeMatrix[candidateRows],
    "ladder_rank"->MatrixRank[ladderRows],
    "candidate_rank"->MatrixRank[candidateRows],
    "combined_rank"->MatrixRank[spanRows],
    "combined_plus_zeta_direction_rank"->MatrixRank[extendedRows],
    "augmented_target_ranks"->Map[MatrixRank[Append[spanRows,#]]&,targetRows],
    "all_target_augmented_rank"->MatrixRank[Join[spanRows,targetRows]],
    "target_representation"->Map[representation[spanRows,#]&,targetRows],
    "target_representation_with_zeta_direction"->Map[representation[extendedRows,#]&,targetRows],
    "primitive_on_candidates"->encodeMatrix[functionalRows.Transpose[candidateRows]],
    "primitive_on_targets"->encodeMatrix[functionalRows.Transpose[targetRows]],
    "primitive_candidate_rank"->MatrixRank[functionalRows.Transpose[candidateRows]],
    "primitive_target_rank"->MatrixRank[functionalRows.Transpose[targetRows]],
    "primitive_image_representation"->Map[
        representation[Transpose[functionalRows.Transpose[candidateRows]],#]&,
        Transpose[functionalRows.Transpose[targetRows]]
    ]
|>;
inputPaths=Join[coefficientPaths,{
    FileNameJoin[{base,"identification.json"}],
    FileNameJoin[{base,"quartic-functional.json"}],
    FileNameJoin[{base,"..","four-loop-kernel","ladder-map.json"}],
    FileNameJoin[{base,"..","four-loop-kernel","first-coproduct.json"}]
}];
result["source_sha256"]=Association[Map[
    FileNameTake[#]->IntegerString[FileHash[#,"SHA256"],16,64]&,inputPaths
]];
Export[FileNameJoin[{base,"quartic-comparison.json"}],result,"RawJSON"];
Put[<|"candidate_rows"->candidateRows,"ladder_rows"->ladderRows,
    "target_rows"->targetRows,"functional_rows"->functionalRows|>,
    FileNameJoin[{base,"quartic-comparison.m"}]];
Print["Ranks ladder, candidate, combined, with targets: ",
    {result["ladder_rank"],result["candidate_rank"],result["combined_rank"],result["all_target_augmented_rank"]}];
Print["Primitive candidate matrix: ",result["primitive_on_candidates"]];

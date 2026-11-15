(* Bounded comparison of cubic Horn candidates with the cyclic odd ladders. *)
base=DirectoryName[$InputFileName];
Get[FileNameJoin[{base,"..","three-loop","hexagon_coproducts_5loops.m"}]];
mapped=Get[FileNameJoin[{base,"..","four-loop-kernel","ladder-residual.m"}]];
odd7=Range[196,225];
odd6=Range[100,112];
heads={MGomu,MGomv,MGomw};
cyclic=mapped["cyclic_ladders"];
ladder=Flatten[Table[
    coefficients=Table[
        Coefficient[heads[[orientation]][7],g[n]],{n,odd7}
    ];
    Table[-cyclic[[orientation,family]].coefficients//Expand,{family,1,2}],
    {orientation,1,3}
],1];
rows=Table[Coefficient[expression,G[6,n]],{expression,ladder},{n,odd6}];
candidate=Table[Expand[r*Get[FileNameJoin[{base,file}]]],
    {file,{"coefficient-0-3.m","coefficient-1-2.m"}}];
vectors=Table[Coefficient[expression,G[6,n]],{expression,candidate},{n,odd6}];
rank=MatrixRank[rows];
joinedRank=Map[MatrixRank[Append[rows,#]]&,vectors];
echelon=RowReduce[rows];
pivots=Map[First[Flatten[Position[#,x_/;x!=0]]]&,echelon];
coordinates=Map[LinearSolve[Transpose[rows[[All,pivots]]],#[[pivots]]]&,vectors];
residuals=MapThread[#1-#2.rows&,{vectors,coordinates}];
result=<|"odd_indices"->odd6,"ladder_vectors"->rows,"ladder_rank"->rank,
    "candidate_order"->{"T03","T12"},"candidate_vectors"->vectors,
    "augmented_rank"->joinedRank,"coordinates"->coordinates,"residuals"->residuals|>;
Put[result,FileNameJoin[{base,"cubic-ladder.m"}]];
Export[FileNameJoin[{base,"cubic-ladder.json"}],
    Map[Function[item,ReplaceAll[item,x_Rational:>ToString[x,InputForm]]],result],"RawJSON"];
Print["LADDER RANK ",rank," AUGMENTED RANKS ",joinedRank];
Print["LADDER FUNCTIONS ",InputForm[ladder]];
Print["COORDINATES ",InputForm[coordinates]];
Print["RESIDUALS ",InputForm[residuals.Table[G[6,n],{n,odd6}]]];

(* Exact u-v reflection of the aligned degree-one necessary kernel. *)
base=DirectoryName[$InputFileName];
Get[FileNameJoin[{base,"..","three-loop","hexagon_coproducts_5loops.m"}]];
heads={MGu,MGv,MGw,MGomu,MGomv,MGomw,MGyu,MGyv,MGyw};
permutation={2,1,3,5,4,6,8,7,9};
count[0]=1;
reflection[0]={{1}};
Do[
    count[weight]=Max[Cases[Join[Map[#[weight]&,heads],{G111[weight]}],g[n_]:>n,Infinity]];
    ng=count[weight];
    nl=count[weight-1];
    lower=Table[G[weight-1,n],{n,1,nl}];
    matrices=Table[
        expressions=Table[Coefficient[heads[[letter]][weight],g[n]],{n,1,ng}];
        arrays=CoefficientArrays[expressions,lower];
        If[Length[arrays]<2,ConstantArray[0,{nl,ng}],Transpose[Normal[arrays[[2]]]]],
        {letter,1,9}
    ];
    boundary=Table[Coefficient[G111[weight],g[n]],{n,1,ng}];
    boundaryRows=Switch[weight,
        2,{boundary/Z[2]},4,{boundary/Z[2]^2},
        5,{Coefficient[boundary,Z[5]],Coefficient[Coefficient[boundary,Z[2]],Z[3]]},
        6,{Coefficient[boundary,Z[2],3],Coefficient[boundary,Z[3],2]},_,{}
    ];
    lhs=Join[Flatten[matrices,1],boundaryRows];
    rhs=Join[Flatten[Table[reflection[weight-1].matrices[[permutation[[letter]]]],
        {letter,1,9}],1],boundaryRows];
    reflection[weight]=LinearSolve[lhs,rhs];
    If[!MatrixQ[reflection[weight]],Print["REFLECTION FAILURE ",weight];Abort[]],
    {weight,1,6}
];
indices={100,103,106,109};
kernelReflection=reflection[6][[indices,indices]];
If[reflection[6][[Complement[Range[112],indices],indices]]=!=ConstantArray[0,{108,4}],
    Print["KERNEL NOT REFLECTION STABLE"];Abort[]];
antisymmetric=NullSpace[kernelReflection+IdentityMatrix[4]];
pure=Map[Expand[#.Map[G[6,#]&,indices]]&,antisymmetric];
Print["KERNEL REFLECTION ",InputForm[kernelReflection]];
Print["ANTISYMMETRIC BASIS ",InputForm[pure]];
Export[FileNameJoin[{base,"necessary-symmetry.json"}],<|
    "indices"->indices,"reflection_matrix"->kernelReflection,
    "antisymmetric_vectors"->antisymmetric,
    "antisymmetric_functions"->Map[ToString[#,InputForm]&,pure]
|>,"RawJSON"];
Put[reflection[6][[100;;112,100;;112]],FileNameJoin[{base,"reflection-odd-6.m"}]];

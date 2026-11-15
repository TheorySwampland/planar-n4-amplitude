(* Exact ordinary derivatives of minus the prescribed four-loop coefficient. *)
base=DirectoryName[$InputFileName];
Get[FileNameJoin[{base,"..","three-loop","hexagon_coproducts_5loops.m"}]];
heads={MGu,MGv,MGw,MGomu,MGomv,MGomw,MGyu,MGyv,MGyw};
labels={"u","v","w","1-u","1-v","1-w","yu","yv","yw"};
coordinates={u,v,w};
epsilon=1-u-v-w;
delta=epsilon^2-4*u*v*w;
dlog={
    {1/u,0,0,-1/(1-u),0,0,
        epsilon/(u*r),(epsilon+2*w)/((1-u)*r),(epsilon+2*v)/((1-u)*r)},
    {0,1/v,0,0,-1/(1-v),0,
        (epsilon+2*w)/((1-v)*r),epsilon/(v*r),(epsilon+2*u)/((1-v)*r)},
    {0,0,1/w,0,0,-1/(1-w),
        (epsilon+2*v)/((1-w)*r),(epsilon+2*u)/((1-w)*r),epsilon/(w*r)}
};

oddQ[weight_,index_]:=Switch[weight,
    7,index>=196,6,index>=100,5,index>=49,4,index>=26,3,index==13,
    _,False
];
basisDerivative[weight_,index_,direction_]:=
    basisDerivative[weight,index,direction]=Expand[Sum[
        Coefficient[heads[[letter]][weight],g[index]]*dlog[[direction,letter]],
        {letter,1,9}
    ]];
reduceCoefficient[coefficient_,odd_]:=Module[{expression},
    expression=Expand[coefficient*If[odd,r,1]];
    expression=ReplaceAll[expression,
        Power[r,n_Integer]/;EvenQ[n]:>delta^(n/2)];
    If[!FreeQ[expression,r],Print["ROOT REDUCTION FAILURE"];Abort[]];
    Together[expression]/If[odd,r,1]
];
canonical[expression_]:=Module[{expanded,functions},
    expanded=Expand[expression];
    functions=Sort[DeleteDuplicates[Cases[expanded,G[_,_],{0,Infinity}]]];
    Total[Map[
        Function[fun,fun*reduceCoefficient[
            Coefficient[expanded,fun],oddQ[fun[[1]],fun[[2]]]]],
        functions
    ]]
];
partial[expression_,direction_]:=Module[{variable,functions,lower},
    variable=coordinates[[direction]];
    functions=DeleteDuplicates[Cases[expression,G[_,_],{0,Infinity}]];
    lower=Total[Map[
        Function[fun,Coefficient[expression,fun]*
            basisDerivative[fun[[1]],fun[[2]],direction]],functions
    ]];
    canonical[D[expression,variable]+D[delta,variable]*D[expression,r]/(2*r)+lower]
];
coproduct[expression_,weight_,head_]:=Module[{functions},
    functions=DeleteDuplicates[Cases[expression,G[weight,_],{0,Infinity}]];
    Expand[Total[Map[
        Function[fun,Coefficient[expression,fun]*Coefficient[head[weight],g[fun[[2]]]]],
        functions
    ]]]
];
encode[expression_]:=Map[
    Function[fun,<|
        "weight"->fun[[1]],"index"->fun[[2]],
        "odd"->oddQ[fun[[1]],fun[[2]]],
        "coefficient"->ToString[Coefficient[expression,fun],InputForm]
    |>],
    Sort[DeleteDuplicates[Cases[expression,G[_,_],{0,Infinity}]]]
];

negativeAmplitude=-euvw[4]/16;
first=Map[coproduct[negativeAmplitude,8,#]&,heads];
evenMixed=partial[partial[first[[1]],2],3]/(u*(1-u));
evenMixed=canonical[evenMixed];
Put[evenMixed,FileNameJoin[{base,"even-mixed.m"}]];
Export[FileNameJoin[{base,"even-mixed.json"}],encode[evenMixed],"RawJSON"];
Print["EVEN MIXED BASIS COUNT ",Length[encode[evenMixed]]];

expression=negativeAmplitude;
Do[
    elapsed=AbsoluteTiming[expression=partial[expression,direction];][[1]];
    Print["DIRECTION ",direction," SECONDS ",elapsed,
        " BASIS COUNT ",Length[encode[expression]]];
    Put[expression,FileNameJoin[{base,"ordinary-"<>ToString[direction]<>".m"}]],
    {direction,1,3}
];
fullMixed=expression;
Export[FileNameJoin[{base,"ordinary-mixed.json"}],encode[fullMixed],"RawJSON"];

normalizedOdd=Take[first,-3]/r;
oddMixed=Total[Table[
    function=normalizedOdd[[i]];
    dv=partial[function,2];
    dw=partial[function,3];
    dvw=partial[dv,3];
    Switch[i,
        1,(epsilon*dvw-dv-dw)/u,
        2,((epsilon+2*w)*dvw+dv-dw)/(1-u),
        3,((epsilon+2*v)*dvw-dv+dw)/(1-u)
    ],
    {i,1,3}
]];
residual=canonical[fullMixed-evenMixed-oddMixed];
Export[FileNameJoin[{base,"ordinary-summary.json"}],<|
    "target"->"-partial_u partial_v partial_w E4; E4=euvw[4]/16",
    "root"->"r=sqrt((1-u-v-w)^2-4uvw)",
    "even_contribution_basis_count"->Length[encode[evenMixed]],
    "full_contribution_basis_count"->Length[encode[fullMixed]],
    "normalized_odd_operator_residual"->ToString[residual,InputForm],
    "first_coproduct"->AssociationThread[labels,Map[ToString[#,InputForm]&,first]]
|>,"RawJSON"];
Print["NORMALIZED OPERATOR RESIDUAL ",residual];

base=DirectoryName[$InputFileName];
Get[FileNameJoin[{base,"..","three-loop","hexagon_coproducts_5loops.m"}]];
heads={MGu,MGv,MGw,MGomu,MGomv,MGomw,MGyu,MGyv,MGyw};
perm={2,3,1,5,6,4,8,9,7}; inverse=Ordering[perm];
count[0]=1; rotation[0]={{1}};
Do[
    count[weight]=Max[Cases[Join[Table[heads[[a]][weight],{a,1,9}],{G111[weight]}],g[n_]:>n,Infinity]];
    ng=count[weight]; nl=count[weight-1];
    gl=Table[G[weight-1,n],{n,1,nl}];
    matrices=Table[
        exprs=Table[Coefficient[heads[[a]][weight],g[n]],{n,1,ng}];
        ca=CoefficientArrays[exprs,gl];
        If[Length[ca]<2,ConstantArray[0,{nl,ng}],Transpose[Normal[ca[[2]]]]],
        {a,1,9}
    ];
    b=Table[Coefficient[G111[weight],g[n]],{n,1,ng}];
    br=Switch[weight,
        2,{b/Z[2]},4,{b/Z[2]^2},
        5,{Coefficient[b,Z[5]],Coefficient[Coefficient[b,Z[2]],Z[3]]},
        6,{Coefficient[b,Z[2],3],Coefficient[b,Z[3],2]},_,{}
    ];
    lhs=Join[Flatten[matrices,1],br];
    rhs=Join[Flatten[Table[rotation[weight-1].matrices[[inverse[[a]]]],{a,1,9}],1],br];
    timing=AbsoluteTiming[rotation[weight]=LinearSolve[lhs,rhs];][[1]];
    If[!MatrixQ[rotation[weight]],Print["ROTATION SOLVE FAILED ",weight];Abort[]];
    Print["WEIGHT ",weight," COUNT ",ng," SOLVESECONDS ",timing," SHAPE ",Dimensions[rotation[weight]]];
    Put[rotation[weight],FileNameJoin[{base,"rotation-"<>ToString[weight]<>".m"}]],
    {weight,1,6}
];
rotate[expr_]:=Module[{weight,vec},
    weight=Max[Cases[expr,G[w_,_]:>w,Infinity]];
    vec=Table[Coefficient[expr,G[weight,n]],{n,1,count[weight]}];
    rotation[weight].vec.Table[G[weight,n],{n,1,count[weight]}]//Expand
];
sumCycle[expr_]:=Expand[expr+rotate[expr]+rotate[rotate[expr]]];
omega2idx=-(G[6,82]+G[6,85])/4;
tilde3=(-G[6,77]-G[6,81]+G[6,88]+G[6,91])/16;
tilde2idx=Get[FileNameJoin[{base,"tilde-indexed.m"}]];
combo=sumCycle[omega2idx]/16-sumCycle[tilde3]/8-3*sumCycle[tilde2idx]/32;
residual=Expand[euvw[3]/8-combo];
Print["RESIDUAL ",InputForm[residual]];
Put[residual,FileNameJoin[{base,"primitive-residual.m"}]];
Put[combo,FileNameJoin[{base,"primitive-ladder.m"}]];

heads={MGu,MGv,MGw,MGomu,MGomv,MGomw,MGyu,MGyv,MGyw};
coords={u,v,w};
epsilon=1-u-v-w;
delta=epsilon^2-4*u*v*w;
dlog={
    {1/u,0,0,-1/(1-u),0,0,epsilon/(u*r),(1-u-v+w)/((1-u)*r),(1-u+v-w)/((1-u)*r)},
    {0,1/v,0,0,-1/(1-v),0,(1-v-u+w)/((1-v)*r),epsilon/(v*r),(1-v+u-w)/((1-v)*r)},
    {0,0,1/w,0,0,-1/(1-w),(1-w-u+v)/((1-w)*r),(1-w+u-v)/((1-w)*r),epsilon/(w*r)}
};
oddQ[weight_,index_]:=Switch[weight,5,index>=49,4,index>=26,3,index==13,_,False];
basisDerivative[weight_,index_,direction_]:=basisDerivative[weight,index,direction]=Sum[
    Coefficient[heads[[letter]][weight],g[index]]*dlog[[direction,letter]],
    {letter,1,9}
]//Expand;
reduceCoefficient[coeff_,odd_]:=Module[{e},
    e=Expand[coeff*If[odd,r,1]];
    e=ReplaceAll[e,Power[r,n_Integer]/;EvenQ[n]:>delta^(n/2)];
    If[!FreeQ[e,r],Print["ROOT REDUCTION FAILURE ",InputForm[e]];Abort[]];
    Together[e]/If[odd,r,1]
];
canonical[expr_]:=Module[{expanded,basis,rows},
    expanded=Expand[expr];
    basis=Cases[expanded,G[_,_],{0,Infinity}]//DeleteDuplicates//Sort;
    rows=Map[
        Function[fun,fun*reduceCoefficient[Coefficient[expanded,fun],oddQ[fun[[1]],fun[[2]]]]],
        basis
    ];
    Total[rows]
];
partial[expr_,direction_]:=Module[{variable,basis,lower},
    variable=coords[[direction]];
    basis=Cases[expr,G[_,_],{0,Infinity}]//DeleteDuplicates;
    lower=Map[
        Function[fun,Coefficient[expr,fun]*basisDerivative[fun[[1]],fun[[2]],direction]],
        basis
    ]//Total;
    canonical[D[expr,variable]+D[delta,variable]*D[expr,r]/(2*r)+lower]
];

expr=residual;
Do[expr=partial[expr,i],{i,1,3}];
Put[expr,FileNameJoin[{base,"primitive-mixed.m"}]];
Print["MIXED RESIDUAL ",InputForm[expr]];

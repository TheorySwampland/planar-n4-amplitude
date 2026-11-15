(* Exact three-loop coproduct extraction in the task's a=2 g^2 convention. *)
base=DirectoryName[$InputFileName];
Get[FileNameJoin[{base,"hexagon_coproducts_5loops.m"}]];

heads={MGu,MGv,MGw,MGomu,MGomv,MGomw,MGyu,MGyv,MGyw};
labels={"u","v","w","1-u","1-v","1-w","yu","yv","yw"};

coproduct[expr_,weight_,head_]:=Module[{indices},
    indices=Cases[expr,G[weight,n_]:>n,{0,Infinity}]//DeleteDuplicates;
    Map[
        Coefficient[Expand[expr],G[weight,#]]*Coefficient[head[weight],g[#]]&,
        indices
    ]//Total//Expand
];

inputString[expr_]:=ToString[expr,InputForm];
amplitude3=euvw[3]/8;
first=Map[coproduct[amplitude3,6,#]&,heads];
odd=Take[first,-3];

doubleY=Table[
    coproduct[coproduct[odd[[i]],5,heads[[j+6]]],4,MGyu],
    {i,1,3},{j,1,3}
];

(* Identify the two weight-five odd families from their ladder coproducts. *)
ansatz=Sum[x[n]*G[5,n],{n,49,54}];
unknowns=Table[x[n],{n,49,54}];
specialY={MGyw,MGyu,MGyv};
qFamily={};
physicalFamily={};
solutionCounts={};

Do[
    zeroMCoproduct=Table[
        Coefficient[coproduct[ansatz,5,head],G[4,n]]==0,
        {head,{MGomu,MGomv,MGomw}},{n,1,27}
    ]//Flatten;
    next=coproduct[ansatz,5,specialY[[i]]];
    doubleConditions=Table[
        Coefficient[
            coproduct[next,4,head]+If[head===specialY[[i]],0,G[3,13]/2],
            G[3,n]
        ]==0,
        {head,{MGyu,MGyv,MGyw}},{n,1,13}
    ]//Flatten;
    qSolutions=Solve[Join[zeroMCoproduct,doubleConditions],unknowns];
    physicalConditions=Table[
        Coefficient[next-G[4,22+i]/2,G[4,n]]==0,
        {n,1,27}
    ];
    physicalSolutions=Solve[physicalConditions,unknowns];
    AppendTo[solutionCounts,{Length[qSolutions],Length[physicalSolutions]}];
    AppendTo[qFamily,ReplaceAll[ansatz,First[qSolutions]]//Expand];
    AppendTo[physicalFamily,ReplaceAll[ansatz,First[physicalSolutions]]//Expand],
    {i,1,3}
];

pFamily=MapThread[4*(#1-#2)&,{qFamily,physicalFamily}]//Expand;
ladderResidual=Expand[
    odd[[1]]+physicalFamily[[1]]/8+physicalFamily[[2]]/16+
    physicalFamily[[3]]/8+3*Total[pFamily]/64
];

(* Final-letter coproducts act by the Leibniz rule on products. *)
coproductProduct[expr_,head_]:=Module[{marker},
    Coefficient[
        ReplaceAll[
            expr,
            G[weight_Integer,index_Integer]:>
                G[weight,index]+If[
                    weight>0,
                    marker*coproduct[G[weight,index],weight,head],
                    0
                ]
        ]//Expand,
        marker,1
    ]//Expand
];

obstruction[expr_]:=Module[{firstU},
    firstU=coproductProduct[expr,MGu];
    ReplaceAll[
        coproductProduct[firstU,MGu]+coproductProduct[firstU,MGomu],
        G[0,1]->1
    ]//Expand
];

amplitude1=euvw[1]/2;
amplitude2=euvw[2]/4;
odd2=coproduct[amplitude2,4,MGyu];
yFunction=-2*amplitude1;
signedLog3Odd=Expand[-odd[[1]]+amplitude1*odd2];
signedLog3Residual=Expand[
    signedLog3Odd+odd[[1]]-yFunction*G[3,13]/8
];
oddBasisObstruction=Table[obstruction[G[5,n]],{n,49,54}];
signedLog3Obstruction=obstruction[signedLog3Odd];

epsilon=1-u-v-w;
discriminant=epsilon^2-4*u*v*w;
algebraicFactor=epsilon/(u*Sqrt[discriminant]);
factorDerivative=Together[D[algebraicFactor,v]]//FullSimplify;

result=<|
    "coupling"->"a=2 g^2; amplitude3=euvw[3]/8",
    "first_coproduct"->AssociationThread[labels,Map[inputString,first]],
    "final_entry_sum_u"->inputString[Expand[first[[1]]+first[[4]]]],
    "double_y_then_yu"->Map[inputString,doubleY,{2}],
    "ladder_solution_counts"->solutionCounts,
    "ladder_Q"->Map[inputString,qFamily],
    "ladder_P"->Map[inputString,pFamily],
    "ladder_physical_O2"->Map[inputString,physicalFamily],
    "ladder_decomposition_residual"->inputString[ladderResidual],
    "two_loop_odd_coproduct"->inputString[odd2],
    "signed_log3_odd"->inputString[signedLog3Odd],
    "signed_log3_identity_residual"->inputString[signedLog3Residual],
    "odd_basis_obstruction"->Map[inputString,oddBasisObstruction],
    "signed_log3_obstruction"->inputString[signedLog3Obstruction],
    "prefactor_dv"->inputString[factorDerivative]
|>;

Export[FileNameJoin[{base,"coproduct.json"}],result,"RawJSON"];
Print["Odd coproducts: ",InputForm[odd]];
Print["Double y extraction ending with yu: ",InputForm[doubleY]];
Print["Ladder basis map P,Q,O2: ",InputForm[{pFamily,qFamily,physicalFamily}]];
Print["Ladder decomposition residual: ",ladderResidual];
Print["Signed log3 odd identity residual: ",signedLog3Residual];
Print["Obstruction on the six odd basis functions: ",oddBasisObstruction];
Print["Obstruction on signed log3 odd coproduct: ",InputForm[signedLog3Obstruction]];
Print["Derivative of epsilon/(u sqrt(Delta)) with respect to v: ",InputForm[factorDerivative]];

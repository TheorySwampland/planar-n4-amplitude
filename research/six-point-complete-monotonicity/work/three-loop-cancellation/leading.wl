(* Highest logarithmic degree at the normal-crossing origin. *)
base=DirectoryName[$InputFileName];
Get[FileNameJoin[{base,"..","three-loop","hexagon_coproducts_5loops.m"}]];
letters={{MGu,MGyu},{MGv,MGyv},{MGw,MGyw}};
ts={tu,tv,tw};
leading[0,1]=1;
leading[weight_,index_]:=leading[weight,index]=Expand[-Sum[
    ts[[i]]*ReplaceAll[
        Coefficient[letters[[i,1]][weight]+letters[[i,2]][weight],g[index]],
        G[ww_,nn_]:>leading[ww,nn]
    ],{i,1,3}
]/weight];
phiTop=leading[3,13];
hpTop=Table[leading[5,n],{n,49,51}];
hoTop={
    (leading[5,53]+leading[5,54]-leading[5,49])/4,
    (leading[5,52]+leading[5,54]-leading[5,50])/4,
    (leading[5,52]+leading[5,53]-leading[5,51])/4
}//Expand;
comparisonTop=Expand[hoTop-hpTop/4];
quarterReducedTop=Expand[
    tu*tv*tw/8-D[comparisonTop[[1]]+comparisonTop[[2]]/2+comparisonTop[[3]],tv,tw]/8
];
Print["PHI TOP ",InputForm[phiTop]];
Print["HP TOP ",InputForm[hpTop]];
pTripleTop=3*D[Total[hpTop],tv,tw]/64//Expand;
Print["P SECTOR 1/(uvw) TOP ",InputForm[pTripleTop]];
Print["P SECTOR DIAGONAL ",InputForm[ReplaceAll[pTripleTop,{tu->t,tv->t,tw->t}]]];
bTopDiag=(-2*leading[3,4]-leading[3,13]-leading[3,3]-5*leading[3,1])/16;
bTopDiag=ReplaceAll[bTopDiag,{tu->t,tv->t,tw->t}]//Expand;
Print["B DIAGONAL TOP ",InputForm[bTopDiag]];
Print["B+P DIAGONAL TOP ",InputForm[bTopDiag+ReplaceAll[pTripleTop,{tu->t,tv->t,tw->t}]]];
combinedTop=Expand[bTopDiag+ReplaceAll[pTripleTop,{tu->t,tv->t,tw->t}]];
(* Rows: O1,O2,O3,P1,P2,P3. Columns: six cyclic even families. *)
familyMatrix={
    {1/2,1/4,0,1,1/2,0},
    {0,1/2,0,0,1/2,0},
    {1/2,1/4,0,1,1/2,0},
    {0,1/16,1/2,3/4,1/8,1},
    {0,0,0,1/2,1/8,0},
    {0,1/16,1/2,3/4,1/8,1}
};
target={1/8,1/16,1/8,3/64,3/64,3/64};
separatingRow={0,1/8,0,1,-3/2,0};
(* The first logarithmic moment has the same scalar source as -G4,26/r. *)
sourceMoment=ReplaceAll[
    Coefficient[MGyw[4],g[26]],
    {
        G[3,1]->tu^3/6+tu*(tv-tw)^2/2+2*Zeta[2]*tu,
        G[3,5]->tv^3/6+tv*(tw-tu)^2/2+2*Zeta[2]*tv,
        G[3,4]->au,G[3,8]->av,
        G[3,10]->-(li2w+tw^2/2)*(tv-tu)
    }
];
sourceMomentExpected=2*(av-au-(tv-tu)^3/6-(tv-tu)*(2*Zeta[2]-li2w));
momentResidual=Expand[sourceMoment-sourceMomentExpected];
result=<|
    "log_convention"->"tu=-log(u), tv=-log(v), tw=-log(w)",
    "phi_top"->ToString[phiTop,InputForm],
    "HP_top"->Map[ToString[#,InputForm]&,hpTop],
    "HO_top"->Map[ToString[#,InputForm]&,hoTop],
    "HO_minus_HP_quarter_top"->Map[ToString[Factor[#],InputForm]&,comparisonTop],
    "comparison_path_x4_x_x_top"->ToString[
        ReplaceAll[comparisonTop[[1]],{tu->4*t,tv->t,tw->t}]//Expand,InputForm
    ],
    "P_sector_top_times_uvw"->ToString[pTripleTop,InputForm],
    "P_diagonal_top_times_x3"->ToString[
        ReplaceAll[pTripleTop,{tu->t,tv->t,tw->t}],InputForm
    ],
    "B_diagonal_top_times_x3"->ToString[bTopDiag,InputForm],
    "combined_diagonal_top_times_x3"->ToString[combinedTop,InputForm],
    "quarter_reduced_top_times_uvw"->ToString[Factor[quarterReducedTop],InputForm],
    "quarter_reduced_diagonal_top_times_x3"->ToString[
        ReplaceAll[quarterReducedTop,{tu->t,tv->t,tw->t}]//Expand,InputForm
    ],
    "first_moment_source_residual"->ToString[momentResidual,InputForm],
    "cone_generator_functional"->Map[ToString[#,InputForm]&,separatingRow.familyMatrix],
    "cone_target_functional"->ToString[separatingRow.target,InputForm]
|>;
Export[FileNameJoin[{base,"leading.json"}],result,"RawJSON"];
Print["Separating functional on generators: ",separatingRow.familyMatrix];
Print["Separating functional on target: ",separatingRow.target];
Print["Physical scalar kernel highest logarithms: ",InputForm[hoTop]];
Print["Quarter comparison on (x^4,x,x): ",
    ReplaceAll[comparisonTop[[1]],{tu->4*t,tv->t,tw->t}]//Expand];
Print["Reduced quarter-bound target: ",InputForm[Factor[quarterReducedTop]]];
Print["First Mellin moment source residual: ",momentResidual];

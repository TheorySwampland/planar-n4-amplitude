(* Exact highest-log origin projection for the bounded aligned-ray comparison. *)
base=DirectoryName[$InputFileName];
Get[FileNameJoin[{base,"..","three-loop","hexagon_coproducts_5loops.m"}]];
ladder=Get[FileNameJoin[{base,"..","four-loop-kernel","ladder-map.m"}]];
heads={MGu,MGv,MGw};
yheads={MGyu,MGyv,MGyw};
logs={lu,lv,lw};
count[0]=1;
Do[count[weight]=Max[Cases[Table[heads[[a]][weight]+yheads[[a]][weight],{a,1,3}],g[n_]:>n,Infinity]],
    {weight,1,7}];
highest[weight_,index_]:=highest[weight,index]=Module[{value},
    If[weight==0,Return[1]];
    value=-Sum[logs[[a]]*Coefficient[heads[[a]][weight]+yheads[[a]][weight],g[index]],{a,1,3}]/weight;
    ReplaceAll[value,G[w_Integer,n_Integer]:>highest[w,n]]//Expand
];
polynomials=Table[
    ladder[[family]].Table[highest[7,n],{n,1,225}]//Expand,
    {family,1,3}
];
target=lw*(lu^4*lv^2/16+lu^2*lv^4/16-lu^3*lv^3/9);
conditions=CoefficientRules[Expand[Sum[c[n]*polynomials[[n]],{n,1,3}]-target],logs];
solution=Solve[Map[Last[#]==0&,conditions],Table[c[n],{n,1,3}]];
result=<|"ladder_highest_logs"->polynomials,"weighted_target"->target,"solution"->solution|>;
Put[result,FileNameJoin[{base,"aligned-leading.m"}]];
Print["LADDER POLYNOMIALS ",InputForm[polynomials]];
Print["ALIGNED TARGET ",InputForm[target]];
Print["FULL THREE-FAMILY MATCH ",InputForm[solution]];

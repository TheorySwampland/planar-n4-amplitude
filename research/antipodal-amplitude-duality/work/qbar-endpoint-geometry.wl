(* Exact endpoint data before the transverse residue. *)

workDirectory=DirectoryName[$InputFileName];
Clear[eps,tau,u,v];
baseTwistor={
    {1,0,0,0},{0,1,0,0},{1,1,u+v,v},
    {1+eps*tau,1-eps+eps^2,u+v+eps*tau,v+eps^2}
};
twistor[k_Integer]:=twistor[k]=Module[{j,m,z},
    j=Mod[k-1,4]+1;m=Quotient[k-1,4];z=baseTwistor[[j]];
    z+{0,0,m*z[[1]],m*z[[2]]}
];
bracket[a_Integer,b_Integer,c_Integer,d_Integer]:=
    bracket[a,b,c,d]=Factor[Det[Map[twistor,{a,b,c,d}]]];
projectFive[index_List]:=Module[{minor,ac,bc},
    minor=Table[Apply[bracket,RotateLeft[index,j][[1;;4]]],{j,1,5}];
    ac=Total[MapThread[If[Mod[#1-1,4]==2,#2,0]&,{index,minor}]];
    bc=Total[MapThread[If[Mod[#1-1,4]==3,#2,0]&,{index,minor}]];
    Factor[bc^3*(ac+bc)/Apply[Times,minor]]
];
ordinary[i_Integer]:=projectFive[{2,3,4,0,1}+i-1];
boundary[i_Integer]:=Module[{s=i-1},Factor[
    bracket[1+s,-1+s,0+s,4+s]*bracket[1+s,3+s,4+s,-1+s]/
    (bracket[5+s,3+s,4+s,1+s]*bracket[4+s,0+s,3+s,-1+s])*
    projectFive[{-1,0,3,4,1}+s]
]];
kinematic=Get[FileNameJoin[{workDirectory,"qbar-collinear-kinematic-result.wl"}]];
triangle=Get[FileNameJoin[{workDirectory,"qbar-triangle-result.wl"}]];
data=<|
    "u"->kinematic["u"],"v"->kinematic["v"],
    "ordinary"->Table[ordinary[i],{i,4}],
    "boundary"->Table[boundary[i],{i,4}],
    "triangle_trace"->triangle["exactTrace"]
|>;
Export[FileNameJoin[{workDirectory,"qbar-endpoint-exact.json"}],
    Map[Map[ToString[#,InputForm]&,#]&,data],"RawJSON"];
Print["Exact finite-regulator kinematics and projected prefactors exported."];

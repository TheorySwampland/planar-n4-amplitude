(* Collinear Grassmann projection of published rational NMHV prefactors. *)

workDirectory=DirectoryName[$InputFileName];
Clear[eps,tau,u,v];
baseTwistor={
    {1,0,0,0},{0,1,0,0},{1,1,u+v,v},
    {1+eps*tau,1-eps+eps^2,u+v+eps*tau,v+eps^2}
};

twistor[k_Integer]:=twistor[k]=Module[{j,m,z},
    j=Mod[k-1,4]+1;
    m=Quotient[k-1,4];
    z=baseTwistor[[j]];
    z+{0,0,m*z[[1]],m*z[[2]]}
];
bracket[a_Integer,b_Integer,c_Integer,d_Integer]:=
    bracket[a,b,c,d]=Factor[Det[Map[twistor,{a,b,c,d}]]];

(* chi_1=chi_2=0, chi_3=alpha, chi_4=beta; all periodic images agree.
   Integrate beta^2 beta^3 beta^4 and then set beta^1=alpha^1.
   The result below is the scalar coefficient of alpha^1. *)
projectFive[index_List]:=Module[{minor,alphaCoefficient,betaCoefficient},
    minor=Table[Apply[bracket,RotateLeft[index,j][[1;;4]]],{j,1,5}];
    alphaCoefficient=Total[MapThread[If[Mod[#1-1,4]==2,#2,0]&,{index,minor}]];
    betaCoefficient=Total[MapThread[If[Mod[#1-1,4]==3,#2,0]&,{index,minor}]];
    Factor[betaCoefficient^3*(alphaCoefficient+betaCoefficient)/Apply[Times,minor]]
];

ordinary[i_Integer]:=projectFive[{2,3,4,0,1}+i-1];
boundary[i_Integer]:=Module[{s=i-1},
    Factor[
        bracket[1+s,-1+s,0+s,4+s]*bracket[1+s,3+s,4+s,-1+s]/
        (bracket[5+s,3+s,4+s,1+s]*bracket[4+s,0+s,3+s,-1+s])*
        projectFive[{-1,0,3,4,1}+s]
    ]
];

residue[expression_]:=Factor[Limit[eps^2*expression,eps->0]];
ordinaryResidue=Table[residue[ordinary[i]],{i,4}];
boundaryResidue=Table[residue[boundary[i]],{i,4}];
plusTree=Factor[Total[ordinaryResidue+boundaryResidue]/2];
minusTree=Factor[Total[ordinaryResidue-boundaryResidue]/2];
referenceTree=Factor[-1/(v*(1-u-v)*tau)+1/(v*(1-u)*(tau+u))+
    1/((1-u-v)*(1-u)*(tau+1/u))];

Print["Ordinary residue: ",ordinaryResidue];
Print["Boundary residue: ",boundaryResidue];
Print["Plus tree / published kernel: ",Factor[plusTree/referenceTree]];
Print["Minus tree / published kernel: ",Factor[minusTree/referenceTree]];
Print["Plus tree: ",plusTree];
Print["Minus tree: ",minusTree];
Print["Published odd relation residue: ",Factor[{1,-1,1,-1}.(ordinaryResidue-boundaryResidue)]];
Print["Sign-repaired odd relation residue: ",Factor[{1,-1,1,-1}.(ordinaryResidue+boundaryResidue)]];

Put[<|
    "ordinaryResidue"->ordinaryResidue,
    "boundaryResidue"->boundaryResidue,
    "plusTree"->plusTree,
    "minusTree"->minusTree,
    "referenceTree"->referenceTree
|>,FileNameJoin[{workDirectory,"qbar-collinear-prefactor-result.wl"}]];

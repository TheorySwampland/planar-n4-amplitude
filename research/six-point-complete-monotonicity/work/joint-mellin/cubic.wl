(* Fixed cubic algebra and exact large-diagonal gamma normalization. *)
base=DirectoryName[$InputFileName];
p=(x-y)*(2*x+y)*(x+2*y);
cyclicResidual=Expand[ReplaceAll[p,{x->y,y->-x-y}]-p];
reflectionResidual=Expand[ReplaceAll[p,{x->-x,y->x+y}]-p];
monomials={x^3,x^2*y,x*y^2,y^3};
coefficientVector[expression_]:=Map[Coefficient[Expand[expression],#]&,monomials];
old={x^3,y^3,(x+y)^3};
oldRank=MatrixRank[Map[coefficientVector,old]];
fullRank=MatrixRank[Map[coefficientVector,Append[old,p]]];

sigmas={s,t,-s-t};
logQ=Zeta[2]*Total[Map[#^2&,sigmas]]+
    8*Zeta[3]*Total[Map[#^3&,sigmas]]/3//Expand;
expected=2*Zeta[2]*(s^2+s*t+t^2)-8*Zeta[3]*s*t*(s+t);
gammaResidual=Expand[logQ-expected];
evenConstant=Pi^2/8;
triangleConstant=Gamma[1/2]^3/Gamma[3/2]//FullSimplify;
overallConstant=2*evenConstant*triangleConstant//FullSimplify;

If[{cyclicResidual,reflectionResidual,gammaResidual,oldRank,fullRank}=!={0,0,0,3,4},
    Print["Cubic algebra mismatch"];Abort[]
];
Export[FileNameJoin[{base,"cubic.json"}],<|
    "complement"->ToString[Expand[p],InputForm],
    "cyclic_residual"->0,
    "odd_parameter_transposition_residual"->0,
    "old_cubic_rank"->oldRank,
    "rank_with_complement"->fullRank,
    "large_diagonal_prefactor"->ToString[overallConstant,InputForm],
    "normalized_log_gamma_through_degree_three"->ToString[logQ,InputForm],
    "joint_coefficient_21_relative_to_Phi6"->ToString[-8*Zeta[3],InputForm],
    "normalized_p_relative_to_Phi6"->ToString[96*Zeta[3],InputForm],
    "raw_p_relative_to_Phi6"->ToString[84*Zeta[3],InputForm]
|>,"RawJSON"];
Print["Cubic ranks: ",{oldRank,fullRank},"; exact normalization: ",overallConstant];

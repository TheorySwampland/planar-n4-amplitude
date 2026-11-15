(* Exact insertion path; do not set the transverse regulator to zero early. *)

workDirectory=DirectoryName[$InputFileName];
Get[FileNameJoin[{workDirectory,"qbar-collinear-prefactor.wl"}]];
spinBracket[i_Integer,j_Integer]:=Det[{twistor[i][[1;;2]],twistor[j][[1;;2]]}];
crossU[i_Integer]:=Factor[bracket[i-1,i,i+1,i+2]/
    (spinBracket[i-1,i]*spinBracket[i+1,i+2])];
crossV[i_Integer]:=Factor[bracket[i-1,i,i+2,i+3]/
    (spinBracket[i-1,i]*spinBracket[i+2,i+3])];

uCross=Table[crossU[i],{i,4}];
vCross=Table[crossV[i],{i,4}];
Print["Exact u: ",uCross];
Print["Exact v: ",vCross];
Print["Leading u: ",Map[Factor[Limit[#,eps->0]]&,uCross]];
Print["Leading v: ",Map[Factor[Limit[#,eps->0]]&,vCross]];

Put[<|"u"->uCross,"v"->vCross|>,
    FileNameJoin[{workDirectory,"qbar-collinear-kinematic-result.wl"}]];

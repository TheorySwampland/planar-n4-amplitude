(* Triangle prefactors from the two cut roots, with the Grassmann projection
   performed before the transverse collinear residue. *)

workDirectory=DirectoryName[$InputFileName];
Clear[eps,tau,u,v,h];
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
spinor[k_Integer]:=twistor[k][[1;;2]];
fermionCoefficient[k_Integer]:=Switch[Mod[k-1,4],2,{1,0},3,{0,1},_,{0,0}];
region[k_Integer]:=region[k]=Factor[
    Transpose[{twistor[k-1][[3;;4]],twistor[k][[3;;4]]}].
    Inverse[Transpose[{spinor[k-1],spinor[k]}]]
];
theta[k_Integer]:=theta[k]=Factor[
    Transpose[{fermionCoefficient[k-1],fermionCoefficient[k]}].
    Inverse[Transpose[{spinor[k-1],spinor[k]}]]
];
spinBracket[a_,b_]:=Det[{a,b}];

(* For q(h)=h^2-t*h+u, trace a rational function over its two roots.
   Solve the inverse denominator in the degree-one quotient ring. *)
quadraticTrace[expression_,polynomial_]:=Module[{num,den,n,d,inv,result,t},
    {num,den}=Through[{Numerator,Denominator}[Together[expression]]];
    n=PolynomialRemainder[num,polynomial,h]//Factor;
    d=PolynomialRemainder[den,polynomial,h]//Factor;
    inv=PolynomialExtendedGCD[d,polynomial,h][[2,1]];
    result=PolynomialRemainder[n*inv,polynomial,h]//Factor;
    t=-Coefficient[polynomial,h,1];
    Factor[2*Coefficient[result,h,0]+t*Coefficient[result,h,1]]
];

triangleTrace[i_Integer]:=Module[{separation,cut,lambda,grassmann,uv,poly,numerator,denominator},
    separation=region[i+4]-region[i+2];
    cut=h*IdentityMatrix[2]-separation;
    lambda={-cut[[1,2]],cut[[1,1]]};
    grassmann=Factor[(theta[i+2]-theta[i+4]).lambda];
    poly=Factor[Det[cut]];
    numerator=spinBracket[spinor[i+3],spinor[i+4]]*
        spinBracket[spinor[i+1],spinor[i+2]]*
        grassmann[[2]]^3*Total[grassmann];
    denominator=h*(1-h)*Apply[Times,Table[spinBracket[spinor[j],lambda],{j,i+1,i+4}]];
    quadraticTrace[Factor[numerator/denominator],poly]
];

trace=Table[triangleTrace[i],{i,2}];
residue=Map[Factor[Limit[eps^2*#,eps->0]]&,trace];
kernel={residue[[1]]/(1-u),residue[[2]]*(1+tau)/rad};
expected={-1/((1-u-v)*(1-u)*tau),
    (tau*(1-v)-u-v)/(v*(1-u-v)*tau*rad)};
comparison=Map[Factor,kernel-expected];
Print["Trace residue before inverse root: ",residue];
Print["Triangle kernel: ",kernel];
Print["Difference from published collinear integrand: ",comparison];
Put[<|"exactTrace"->trace,"traceResidue"->residue,"kernel"->kernel,"comparison"->comparison|>,
    FileNameJoin[{workDirectory,"qbar-triangle-result.wl"}]];
If[comparison=!={0,0},Exit[1]];

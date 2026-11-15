(* Nested positive spurious-pole alphabet, retaining the analytic root orientation. *)

workDirectory=DirectoryName[$InputFileName];
kinematic=Get[FileNameJoin[{workDirectory,"qbar-collinear-kinematic-result.wl"}]];
old=Get[FileNameJoin[{workDirectory,"qbar-collinear-alphabet-result.wl"}]];
Get[FileNameJoin[{workDirectory,"source","arxiv-2411.01571v3","anc","AntipodalAlphabet.m"}]];
active=Complement[Range[93],{43,44,73,76,87}];
order=6;

valuation[expression_]:=Module[{num,den,numOrder,denOrder},
    {num,den}=Through[{Numerator,Denominator}[Together[expression]]];
    If[num===0,Return[Missing["Zero"]]];
    numOrder=Min[Map[#[[1,1]]&,CoefficientRules[num,eps]]];
    denOrder=Min[Map[#[[1,1]]&,CoefficientRules[den,eps]]];
    {numOrder-denOrder,Factor[Coefficient[Expand[num],eps,numOrder]/Coefficient[Expand[den],eps,denOrder]]}
];

regional[name_,replacement_,rootLead_]:=Module[
    {kinRule,polynomial,rootSeries,rootRule,logArgs,leading,letterResult,leadLog,monomialize,rootCheck,maxArgumentPower},
    kinRule=Thread[{u1,u2,u3,v1,v2}->Map[
        Factor[ReplaceAll[#,tau->replacement]]&,
        Join[kinematic["u"][[1;;3]],kinematic["v"][[1;;2]]]
    ]];
    polynomial=Map[Factor[ReplaceAll[#,tau->replacement]]&,old["rootPolynomial"]];
    rootCheck=MapThread[
        {2*#1[[1]]-#2[[1]],Factor[#1[[2]]^2-#2[[2]]]}&,
        {rootLead,Map[valuation,polynomial]}
    ];
    If[rootCheck=!={{0,0},{0,0},{0,0},{0,0},{0,0}},Print["Root seed mismatch: ",rootCheck];Abort[]];
    rootSeries=Table[Module[{power,base,coeff,pcoeff},
        {power,base}=rootLead[[i]];
        pcoeff=Table[Factor[SeriesCoefficient[polynomial[[i]],{eps,0,2*power+k}]],{k,0,order-power}];
        coeff={base};
        Do[AppendTo[coeff,Factor[(pcoeff[[k+1]]-Sum[coeff[[j+1]]*coeff[[k-j+1]],{j,1,k-1}])/(2*base)]],
            {k,1,order-power}];
        eps^power*Sum[coeff[[k+1]]*eps^k,{k,0,order-power}]
    ],{i,5}];
    rootRule=Thread[Map[First,fourPointRoots]->rootSeries];
    logArgs=Union[Flatten[Map[Cases[aletters[[#,2]],Log[arg_]:>arg,{0,Infinity}]&,active]]];
    Print[name," root series built; logarithmic arguments: ",Length[logArgs]];
    leadLog[arg_]:=leadLog[arg]=valuation[ReplaceAll[ReplaceAll[arg,kinRule],rootRule]];
    leading=Map[#->leadLog[#]&,logArgs];
    If[!FreeQ[leading,_Missing|Indeterminate|ComplexInfinity],Print["Unresolved argument: ",Cases[leading,_Missing|Indeterminate|ComplexInfinity,Infinity]];Abort[]];
    maxArgumentPower=Max[Map[#[[2,1]]&,leading]];
    Print[name," maximal logarithmic argument valuation: ",maxArgumentPower];
    If[maxArgumentPower>order,Print["Insufficient root-series order"];Abort[]];
    monomialize[index_]:=Module[{expr,terms,pieces,log,coefficient},
        expr=aletters[[index,2]];
        terms=If[Head[expr]===Plus,Apply[List,expr],{expr}];
        pieces=Map[Function[term,
            log=First[Cases[term,Log[_],{0,Infinity}]];
            coefficient=Cancel[term/log];
            {coefficient,leadLog[log[[1]]]}
        ],terms];
        <|"original_index"->index,
          "epsilon_power"->Total[Map[#[[1]]*#[[2,1]]&,pieces]],
          "leading_factor"->ToString[Factor[Apply[Times,Map[#[[2,2]]^#[[1]]&,pieces]]],InputForm]|>
    ];
    letterResult=Map[monomialize,active];
    Export[FileNameJoin[{workDirectory,"qbar-nmhv-spurious-"<>name<>"-alphabet.json"}],letterResult,"RawJSON"];
    Print[name," completed letters: ",Length[letterResult]];
];

w=1-u-v;
s=1-u;
regionChoice=Environment["QBAR_NMHV_SPURIOUS_DEPTH"];
If[regionChoice==="4",
    regional["depth4",eps/s+eps^2*w/s^2+eps^3*w*(1-v)/s^3+eps^4*tt,
        {{0,u+v},{0,s},{1,u^2*w/s},{0,v},{1,u*w}}],
    regional["depth3",eps/s+eps^2*w/s^2+eps^3*tt,
        {{0,u+v},{0,s},{1,u^2*w/s},{0,v},{1,u*w}}]
];

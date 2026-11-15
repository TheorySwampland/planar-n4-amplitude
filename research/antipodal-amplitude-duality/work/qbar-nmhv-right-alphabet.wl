(* Right regional leading letters for the complete two-loop NMHV alphabet.
   eps denotes positive h, while the exact transverse regulator is -eps.
   Sigma2 is analytically oriented from the overlap T->0, not reset to
   a positive square root beyond its leading collision T=1/(u+v).
   Run each selected chart in a fresh Wolfram process. *)

workDirectory=DirectoryName[$InputFileName];
kinematic=Get[FileNameJoin[{workDirectory,"qbar-collinear-kinematic-result.wl"}]];
old=Get[FileNameJoin[{workDirectory,"qbar-collinear-alphabet-result.wl"}]];
Get[FileNameJoin[{workDirectory,"source","arxiv-2411.01571v3","anc","AntipodalAlphabet.m"}]];
active=Complement[Range[93],{43,44,73,76,87}];
order=4;

valuation[expression_]:=Module[{num,den,numOrder,denOrder},
    {num,den}=Through[{Numerator,Denominator}[Together[expression]]];
    If[num===0,Return[Missing["Zero"]]];
    numOrder=Min[Map[#[[1,1]]&,CoefficientRules[num,eps]]];
    denOrder=Min[Map[#[[1,1]]&,CoefficientRules[den,eps]]];
    {numOrder-denOrder,Factor[Coefficient[Expand[num],eps,numOrder]/Coefficient[Expand[den],eps,denOrder]]}
];

regional[name_,replacement_,rootLead_]:=Module[
    {kinRule,polynomial,rootSeries,rootRule,logArgs,leading,letterResult,leadLog,monomialize,
     rootCheck,invalidArgument,maximumArgumentPower},
    kinRule=Thread[{u1,u2,u3,v1,v2}->Map[
        Factor[ReplaceAll[#,{eps->-eps,tau->replacement}]]&,
        Join[kinematic["u"][[1;;3]],kinematic["v"][[1;;2]]]
    ]];
    polynomial=Map[Factor[ReplaceAll[#,{eps->-eps,tau->replacement}]]&,old["rootPolynomial"]];
    rootCheck=MapThread[
        {2*#1[[1]]-#2[[1]],Factor[#1[[2]]^2-#2[[2]]]}&,
        {rootLead,Map[valuation,polynomial]}
    ];
    If[rootCheck=!={{0,0},{0,0},{0,0},{0,0},{0,0}},Print["Root seed mismatch: ",rootCheck];Abort[]];
    Print[name," substitution: transverse eps -> -eps, tau -> ",replacement];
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
    invalidArgument=Select[leading,Function[entry,With[{value=Last[entry]},
        !MatchQ[value,{_Integer,_}]||value[[2]]===0||
        !FreeQ[value[[2]],_Missing|Indeterminate|ComplexInfinity|DirectedInfinity[_]]||
        Complement[Cases[value[[2]],_Symbol,Infinity],{u,v,tt}]=!={}
    ]]];
    If[invalidArgument=!={},Print["Invalid leading argument: ",invalidArgument];Exit[1]];
    maximumArgumentPower=Max[Map[First[Last[#]]&,leading]];
    Print[name," argument count: ",Length[leading],
        "; maximum argument valuation: ",maximumArgumentPower,
        "; retained root order: ",order];
    If[maximumArgumentPower>order,
        Print["Root truncation is insufficient for a leading argument."];Exit[1]
    ];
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
    Export[FileNameJoin[{workDirectory,"qbar-nmhv-"<>name<>"-alphabet.json"}],letterResult,"RawJSON"];
    Print[name," completed letters: ",Length[letterResult]];
];

w=1-u-v;
regionChoice=Environment["QBAR_NMHV_RIGHT_REGION"];
Which[
    regionChoice==="power2",
    regional["right-power2",tt/eps^2,
        {{0,1-v},{0,1-u},{0,w},{1,-v*(u+v)},{1,v*w}}],
    regionChoice==="spurious1",
    regional["right-spurious1",(1-u)/(eps*v)+tt,
        {{0,1-v},{0,1-u},{0,w},{1,-u*v*w/(1-u)},{1,v*w}}],
    regionChoice==="spurious2",
    regional["right-spurious2",u/(eps*(1-v))+tt,
        {{0,1-v},{0,1-u},{0,w},{1,v*w*(1+u)/u},{1,v*w}}],
    True,
    regional["right",tt/eps,
        {{0,1-v},{0,1-u},{0,w},{1,v*(1/tt-u-v)},{1,v*w}}]
];

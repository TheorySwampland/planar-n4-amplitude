(* Derive cyclic letter action before restriction to a fixed collinear edge. *)

workDirectory=DirectoryName[$InputFileName];
Get[FileNameJoin[{workDirectory,"source","arxiv-2411.01571v3","anc","AntipodalAlphabet.m"}]];

logProduct[expression_]:=Module[{terms},
    terms=If[Head[expression]===Plus,Apply[List,expression],{expression}];
    Factor[Apply[Times,Map[Function[term,Module[{log},
        log=First[Cases[term,Log[_],{0,Infinity}]];
        log[[1]]^Cancel[term/log]
    ]],terms]]]
];
letters=Map[logProduct[Last[#]]&,aletters];
cyclicRule={
    u1->u2,u2->u3,u3->1+u2-v1-v2,
    v1->v2,v2->1-u1+u3-v2,
    sqrt1a->sqrt1b,sqrt1b->sqrt1a,
    sqrt2a->sqrt2b,sqrt2b->sqrt2a,sqrt3->-sqrt3
};
cyclicLetters=Map[Factor[ReplaceAll[#,cyclicRule]]&,letters];
points={
    {u1->1/7,u2->2/9,u3->1/8,v1->3/5,v2->4/7},
    {u1->2/11,u2->1/13,u3->3/17,v1->5/7,v2->7/11}
};
evaluate[expression_,point_]:=N[ReplaceAll[ReplaceAll[expression,fourPointRoots],point],70];
letterValue=Table[Map[evaluate[#,point]&,letters],{point,points}];
cyclicValue=Table[Map[evaluate[#,point]&,cyclicLetters],{point,points}];
rootSymbol=Map[First,fourPointRoots];
rootRelation=Map[First[#]^2-Last[#]^2&,fourPointRoots];
exactZero[expression_]:=Factor[Last[PolynomialReduce[
    Numerator[Together[expression]],rootRelation,rootSymbol]] ]===0;

cyclicMap=Table[Module[{candidate={},r1,r2,constant,verified},
    Do[
        r1=cyclicValue[[1,i]]/letterValue[[1,j]]^exponent;
        r2=cyclicValue[[2,i]]/letterValue[[2,j]]^exponent;
        If[Abs[r1-r2]<10^-45*Max[1,Abs[r1],Abs[r2]]&&Abs[Im[r1]]<10^-45,
            constant=Rationalize[Re[r1],10^-40];
            verified=exactZero[cyclicLetters[[i]]-constant*letters[[j]]^exponent];
            If[verified,AppendTo[candidate,{j,exponent,constant}]]
        ],
        {j,93},{exponent,{1,-1}}
    ];
    i->candidate
],{i,93}];

(* A few parity letters transform into products in this alphabet. *)
parityIndex=Range[74,93];
Do[If[Last[cyclicMap[[i]]]==={},Module[{found=False,r1,r2,constant},
    Do[If[!found,
        r1=cyclicValue[[1,i]]/(letterValue[[1,j]]^p*letterValue[[1,k]]^q);
        r2=cyclicValue[[2,i]]/(letterValue[[2,j]]^p*letterValue[[2,k]]^q);
        If[Abs[r1-r2]<10^-45*Max[1,Abs[r1],Abs[r2]]&&Abs[Im[r1]]<10^-45,
            constant=Rationalize[Re[r1],10^-40];
            If[exactZero[cyclicLetters[[i]]-constant*letters[[j]]^p*letters[[k]]^q],
                cyclicMap[[i]]=i->{{j,p,1},{k,q,constant}};
                found=True
            ]
        ]
    ],{j,parityIndex},{k,Select[parityIndex,#>=j&]},{p,{1,-1,2,-2}},{q,{1,-1,2,-2}}]
]],{i,93}];

(* Resolve the remaining images by rational dlog linear algebra. Multiplying
   a parity-odd logarithmic derivative by sqrt3 removes its square root. *)
pureParityIndex=Join[Range[74,84],Range[86,89],{93}];
kinematicVariable={u1,u2,u3,v1,v2};
paritySquare=Last[Last[fourPointRoots]]^2;
scaledDerivative[expression_,variable_]:=Module[{fraction,num,den},
    fraction=Together[(sqrt3*D[expression,variable]+
        D[expression,sqrt3]*D[paritySquare,variable]/2)/expression];
    num=Last[PolynomialReduce[Numerator[fraction],{sqrt3^2-paritySquare},{sqrt3}]];
    den=Last[PolynomialReduce[Denominator[fraction],{sqrt3^2-paritySquare},{sqrt3}]];
    Factor[num/den]
];
derivativeBasis=Table[scaledDerivative[letters[[i]],variable],
    {i,pureParityIndex},{variable,kinematicVariable}];
If[!FreeQ[derivativeBasis,sqrt3],Print["Unreduced parity derivative"];Exit[1]];
samplePoints=Join[points,{
    {u1->3/13,u2->4/17,u3->2/19,v1->7/11,v2->9/13},
    {u1->5/23,u2->3/29,u3->7/31,v1->11/17,v2->13/19}
}];
sampleMatrix=Join[Apply[Sequence,
    Table[Transpose[ReplaceAll[derivativeBasis,point]],{point,samplePoints}]]];
unknown=Array[cyclicCoefficient,Length[pureParityIndex]];
Do[If[Last[cyclicMap[[i]]]==={},Module[{target,rhs,solution,coefficient,den,product},
    target=Map[scaledDerivative[cyclicLetters[[i]],#]&,kinematicVariable];
    rhs=Flatten[Table[ReplaceAll[target,point],{point,samplePoints}]];
    solution=Solve[Thread[sampleMatrix.unknown==rhs],unknown];
    If[Length[solution]>0,
        coefficient=ReplaceAll[ReplaceAll[unknown,First[solution]],Thread[unknown->0]];
        den=Apply[LCM,Map[Denominator,coefficient]];
        product=Apply[Times,MapThread[#1^(den*#2)&,{letters[[pureParityIndex]],coefficient}]];
        If[exactZero[cyclicLetters[[i]]^den-product],
            cyclicMap[[i]]=i->Select[MapThread[{#1,#2,1}&,{pureParityIndex,coefficient}],#[[2]]=!=0&]
        ]
    ]
]],{i,93}];

Print["Missing single-letter images: ",Cases[cyclicMap,Rule[i_,{}]:>i]];
Print["Product images: ",Select[cyclicMap,Length[Last[#]]>1&]];
Print["Cyclic map: ",cyclicMap];
Put[<|"cyclicRule"->cyclicRule,"cyclicMap"->cyclicMap|>,
    FileNameJoin[{workDirectory,"qbar-cyclic-alphabet-result.wl"}]];
Export[FileNameJoin[{workDirectory,"qbar-cyclic-alphabet.json"}],
    Map[Function[rule,<|
        "original_index"->First[rule],
        "image"->Map[<|"index"->#[[1]],"exponent"->ToString[#[[2]],InputForm]|>&,Last[rule]]
    |>],cyclicMap],"RawJSON"];

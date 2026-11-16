(* Parse the primary odd weight-six coproducts without changing the source. *)

here=DirectoryName[$InputFileName];
source=FileNameJoin[{here,"source","1509.08127v1","OddHexagonBasisWeight6.m"}];
inventory=Import[FileNameJoin[{here,"full-basis-inventory.json"}],"RawJSON"];
Get[source];

letters={u,v,w,1-u,1-v,1-w,yu,yv,yw};
letterNames={"u","v","w","1-u","1-v","1-w","yu","yv","yw"};
variables={u,v,w};
variableNames={"u","v","w"};
functionWeight=<|"Phi6"->3,"F1"->4,"Omega2"->4,"G"->5,"H1"->5,
    "J1"->5,"K1"->5,"M1"->5,"Nt"->5,"Ot"->5,"Qep"->5|>;
oddHeads={"Phi6","F1","G","H1","J1","K1"};
atomExpressions={};
atomData={};
atomIndex=<||>;

fail[message_]:=(Print["FAIL: ",message];Exit[1]);
ensure[condition_,message_]:=If[!TrueQ[condition],fail[message]];
variableName[x_]:=variableNames[[First[FirstPosition[variables,x]]]];

compressWord[word_List]:=Module[{count=0,result={}},
    Do[
        count=count+1;
        If[letter===1,AppendTo[result,count];count=0],
        {letter,word}
    ];
    ensure[count===0,"HPL word does not end in 1"];
    result
];

describeAtom[atom_]:=Module[{head=Head[atom],name,args,word,variable},
    If[head===HPL,
        word=atom[[1]];
        ensure[VectorQ[word,(#===0||#===1)&],"Unexpected HPL alphabet"];
        variable=1-atom[[2]];
        ensure[MemberQ[variables,variable],"Unexpected HPL argument"];
        Return[<|"kind"->"HPL","word"->word,"indices"->compressWord[word],
            "variable"->variableName[variable],"argument"->("1-"<>variableName[variable]),
            "weight"->Length[word],"parity"->1|>]
    ];
    If[head===\[Zeta],
        ensure[IntegerQ[atom[[1]]]&&atom[[1]]>1,"Unexpected zeta index"];
        Return[<|"kind"->"zeta","index"->atom[[1]],"weight"->atom[[1]],"parity"->1|>]
    ];
    If[head===Log,
        ensure[MemberQ[variables,atom[[1]]],"Unexpected logarithm"];
        Return[<|"kind"->"log","variable"->variableName[atom[[1]]],
            "weight"->1,"parity"->1|>]
    ];
    name=ToString[head,InputForm];
    ensure[KeyExistsQ[functionWeight,name],"Unexpected function head: "<>name];
    args=Apply[List,atom];
    ensure[Sort[args]===Sort[variables],"Unexpected named-function arguments"];
    <|"kind"->"function","head"->name,"arguments"->Map[variableName,args],
        "weight"->functionWeight[name],"parity"->If[MemberQ[oddHeads,name],-1,1]|>
];

intern[atom_]:=Module[{key=ToString[atom,InputForm],index},
    If[KeyExistsQ[atomIndex,key],Return[atomIndex[key]]];
    index=Length[atomData];
    AssociateTo[atomIndex,key->index];
    AppendTo[atomExpressions,atom];
    AppendTo[atomData,Join[<|"id"->index,"source"->key|>,describeAtom[atom]]];
    index
];

termData[term_]:=Module[{factors,coefficient=1,powers={},base,power},
    factors=If[Head[term]===Times,Apply[List,term],{term}];
    Do[
        If[IntegerQ[factor]||Head[factor]===Rational,
            coefficient=coefficient*factor,
            {base,power}=If[Head[factor]===Power,{factor[[1]],factor[[2]]},{factor,1}];
            ensure[IntegerQ[power]&&power>0,"Unexpected polynomial exponent"];
            AppendTo[powers,{intern[base],power}]
        ],
        {factor,factors}
    ];
    <|"coefficient"->ToString[coefficient,InputForm],"factor"->SortBy[powers,First]|>
];

polynomialData[expression_]:=Module[{expanded=Expand[expression],terms,result,reconstructed},
    If[expanded===0,Return[{}]];
    terms=If[Head[expanded]===Plus,Apply[List,expanded],{expanded}];
    result=Map[termData,terms];
    reconstructed=Total[Map[
        Function[term,ToExpression[term["coefficient"]]*Apply[Times,Map[
            Function[factor,atomExpressions[[factor[[1]]+1]]^factor[[2]]],term["factor"]]]],
        result
    ]];
    ensure[Expand[reconstructed-expanded]===0,"Polynomial round-trip failed"];
    result
];

sourceEntries=Map[AuvwCoproductEntries,letters];
Do[
    ensure[PolynomialQ[entry,Table[a[n],{n,11}]],"Source is not polynomial in a[n]"];
    ensure[Expand[entry-Sum[a[n]*Coefficient[entry,a[n]],{n,11}]]===0,
        "Source is not homogeneous and linear in a[n]"],
    {entry,sourceEntries}
];

output={};
Do[
    n=ToExpression[StringDrop[orbit["name"],1]];
    Do[
        permutation=Map[ToExpression,Characters[orientation]];
        rules=Join[Thread[variables->permutation],Thread[{yu,yv,yw}->Map[
            Function[x,ToExpression["y"<>ToString[x,InputForm]]],permutation]]];
        cofunctions=Association[Thread[letterNames->ConstantArray[{},9]]];
        Do[
            targetLetter=ReplaceAll[letters[[letter]],rules];
            targetIndex=First[FirstPosition[letters,targetLetter]];
            expression=ReplaceAll[Coefficient[sourceEntries[[letter]],a[n]],rules];
            polynomial=polynomialData[expression];
            Do[
                ensure[Total[Map[Function[factor,atomData[[factor[[1]]+1]]["weight"]*factor[[2]]],
                    term["factor"]]]===5,"A coproduct term has wrong weight"];
                ensure[Apply[Times,Map[Function[factor,atomData[[factor[[1]]+1]]["parity"]^factor[[2]]],
                    term["factor"]]]===If[targetIndex<=6,-1,1],
                    "A coproduct term has wrong parity"],
                {term,polynomial}
            ];
            AssociateTo[cofunctions,letterNames[[targetIndex]]->polynomial],
            {letter,9}
        ];
        AppendTo[output,<|"name"->orbit["name"],"orientation"->orientation,
            "id"->(orbit["name"]<>"["<>StringRiffle[Characters[orientation],","]<>"]"),
            "weight"->6,"parity"->-1,"boundary_111"->"0","coproduct"->cofunctions|>],
        {orientation,orbit["chosen_orientations"]}
    ],
    {orbit,inventory["A_orbit"]}
];
ensure[Length[output]===33,"Expected 33 source A directions"];

integrabilitySource=FileNameJoin[{here,"source","1509.08127v1","IntegrabilityRelations.m"}];
integrabilityExpressions=DeleteCases[Map[ReleaseHold,ReadList[integrabilitySource,Hold[Expression]]],Null];
integrabilityData={};
integrabilityRows={};
Do[
    ensure[Head[equation]===Equal,"Expected an integrability equation"];
    residual=Expand[equation[[1]]-equation[[2]]];
    coefficientMatrix=Table[Coefficient[residual,F[letters[[i]],letters[[j]]]],{i,9},{j,9}];
    ensure[coefficientMatrix+Transpose[coefficientMatrix]===ConstantArray[0,{9,9}],
        "Integrability relation is not antisymmetric"];
    ensure[Expand[residual-Sum[coefficientMatrix[[i,j]]*F[letters[[i]],letters[[j]]],
        {i,9},{j,9}]]===0,"Integrability relation is not linear"];
    terms=Flatten[Table[If[coefficientMatrix[[i,j]]===0,Nothing,
        {{ToString[coefficientMatrix[[i,j]],InputForm],letterNames[[i]],letterNames[[j]]}}],
        {i,9},{j,9}],2];
    AppendTo[integrabilityData,<|"source"->ToString[equation,InputForm],"term"->terms|>];
    AppendTo[integrabilityRows,Flatten[coefficientMatrix]],
    {equation,integrabilityExpressions}
];
ensure[Length[integrabilityData]===26,"Expected 26 integrability equations"];
ensure[MatrixRank[integrabilityRows]===26,"Expected 26 independent integrability equations"];

result=<|
    "schema"->"rational-polynomial-atom-v1",
    "scope"->"Primary A6 coproduct import only; no lower-function alias resolution, integrability test, or function fit.",
    "source"->"source/1509.08127v1/OddHexagonBasisWeight6.m",
    "source_sha256"->FileHash[source,"SHA256","HexString"],
    "inventory_sha256"->FileHash[FileNameJoin[{here,"full-basis-inventory.json"}],"SHA256","HexString"],
    "letter_order"->letterNames,
    "permutation_convention"->"Simultaneous variable and y-letter substitution; each original final letter is permuted with its cofunction.",
    "unresolved_source_labels"->{"Nt","Ot"},
    "integrability"-><|
        "source"->"source/1509.08127v1/IntegrabilityRelations.m",
        "source_sha256"->FileHash[integrabilitySource,"SHA256","HexString"],
        "convention"->"Each term [coefficient,a,b] preserves the author notation F[a,b]=F^{a,b}. The source does not spell out composition order; reversing all pairs multiplies each equation by -1, checked exactly.",
        "equation"->integrabilityData,"rank"->26,"all_relations_antisymmetric"->True
    |>,
    "atom"->atomData,
    "function"->output,
    "validation"-><|"source_linear_in_a"->True,"exact_polynomial_round_trip"->True,
        "cofunction_weight_5"->True,"cofunction_parity"->True,"function_count"->Length[output]|>
|>;
Export[FileNameJoin[{here,"full-basis-a.json"}],result,"RawJSON"];
Print["EXPORTED ",Length[output]," functions, ",Length[atomData]," atoms, ",
    Total[Map[Length,Flatten[Map[Values[#["coproduct"]]&,output],1]]]," polynomial terms"];

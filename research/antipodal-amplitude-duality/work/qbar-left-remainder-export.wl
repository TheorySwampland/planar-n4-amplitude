(* Export the independent four-point two-loop remainder symbol. *)

workDirectory=DirectoryName[$InputFileName];
Get[FileNameJoin[{workDirectory,"source","arxiv-2411.01571v3","anc","R42funcCoTable.m"}]];
letter=Table[Symbol["a"<>ToString[i]],{i,93}];
dimension={1,8,33,9,1};
symbol[0,1]={{ {},1}};
symbol[weight_,index_]:=symbol[weight,index]=Module[{result={},cop,coefficient},
    Do[
        cop=If[weight==4,MP[weight,letter[[a]]],Coefficient[MP[weight,letter[[a]]],g[index]]];
        If[weight==1,
            If[cop=!=0,AppendTo[result,{{a},cop}]],
            Do[
                coefficient=Coefficient[cop,P[weight-1,j]];
                If[coefficient=!=0,
                    result=Join[result,Map[{Append[First[#],a],coefficient*Last[#]}&,symbol[weight-1,j]]]
                ],
                {j,dimension[[weight]]}
            ]
        ],
        {a,93}
    ];
    Map[{First[First[#]],Total[Map[Last,#]]}&,GatherBy[result,First]]
];
remainder=Select[symbol[4,1],Last[#]=!=0&];
Export[FileNameJoin[{workDirectory,"qbar-left-remainder-symbol.json"}],
    Map[<|"word"->First[#],"coefficient"->ToString[Last[#],InputForm]|>&,remainder],"RawJSON"];
Print["Four-point remainder symbol words: ",Length[remainder]];
Print["Active alphabet indices: ",Union[Flatten[Map[First,remainder]]]];

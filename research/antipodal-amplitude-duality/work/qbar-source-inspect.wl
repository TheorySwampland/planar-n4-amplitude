(* Inspect independently bootstrapped two-loop data before constructing the collinear source. *)

workDirectory=DirectoryName[$InputFileName];
nmhvDirectory=FileNameJoin[{workDirectory,"source","arxiv-2605.28955v2","anc"}];
mhvDirectory=FileNameJoin[{workDirectory,"source","arxiv-2411.01571v3","anc"}];

ratioTwoLoop=Import[FileNameJoin[{nmhvDirectory,"NMHVFF4pt2LRatioFunction.wxf"}]];
hardTwoLoop=Import[FileNameJoin[{nmhvDirectory,"NMHVFF4pt2LHardFunction.wxf"}]];
Get[FileNameJoin[{mhvDirectory,"AntipodalAlphabet.m"}]];

alphabetIndex=Complement[Range[93],{43,44,73,76,87}];
Print["Ratio component dimensions: ",Map[Dimensions,ratioTwoLoop]];
Print["Ratio component nonzero counts: ",Map[Length[#1["NonzeroValues"]]&,ratioTwoLoop]];
Print["Hard component nonzero counts: ",Map[Length[#1["NonzeroValues"]]&,hardTwoLoop]];
Print["First ratio entries: ",Take[ArrayRules[ratioTwoLoop[[1]]],5]];
Print["Alphabet count: ",Length[aletters]];
Print["Alphabet index: ",alphabetIndex];
activeIndex=Union[Flatten[Map[#["NonzeroPositions"]&,ratioTwoLoop]]];
Print["Active original indices: ",alphabetIndex[[activeIndex]]];
Export[FileNameJoin[{workDirectory,"qbar-source-data.json"}],<|
    "componentOrder"->{"even","odd1","odd2","odd3","triangle"},
    "dimensions"->Map[Dimensions,ratioTwoLoop],
    "nonzeroCounts"->Map[Length[#["NonzeroValues"]]&,ratioTwoLoop],
    "alphabetIndex"->alphabetIndex,
    "activeOriginalIndex"->alphabetIndex[[activeIndex]]
|>,"RawJSON"];
componentName={"even","odd1","odd2","odd3","triangle"};
Export[FileNameJoin[{workDirectory,"qbar-source-symbol.json"}],
    Association[MapThread[Function[{name,tensor},
        name->Map[Function[rule,<|
            "word"->alphabetIndex[[First[rule]]],
            "coefficient"->ToString[Last[rule],InputForm]
        |>],Most[ArrayRules[tensor]]]
    ],{componentName,ratioTwoLoop}]],"RawJSON"];

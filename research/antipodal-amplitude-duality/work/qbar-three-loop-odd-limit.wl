(* Contract projected factors; never construct the original rank-six tensor. *)

workDirectory=DirectoryName[$InputFileName];
alphabet=Import[FileNameJoin[{workDirectory,"qbar-longitudinal-alphabet.json"}],"RawJSON"];
tailRecord=Import[FileNameJoin[{workDirectory,"qbar-three-loop-odd-tail.json"}],"RawJSON"];
prefix=Import[FileNameJoin[{workDirectory,"qbar-three-loop-prefix.wxf"}]];
If[Apply[Times,Dimensions[prefix]]!=21^4*3197,Print["Unexpected prefix dimensions"];Exit[1]];
prefix=ArrayReshape[prefix,{21^4,3197}];
prefixLatent=Union[prefix["NonzeroPositions"][[All,2]]];
record=<|
    "scope"->"Leading fixed-longitudinal normal-cone symbol of the published three-loop NMHV ratio odd combinations",
    "source"->"arXiv:2605.28955v2; factorized ratio ancillary data",
    "coefficient_order"->{"f_minus_1+f_minus_4","f_minus_2-f_minus_4","f_minus_3+f_minus_4"},
    "basis"->alphabet["matrix_basis"],
    "regulator_retained"->True,
    "projection"->"Exact integer 88-to-21 map in every slot, before contracting the 3197-dimensional coproduct index",
    "alphabet_sha256"->IntegerString[FileHash[FileNameJoin[{workDirectory,"qbar-longitudinal-alphabet.json"}],"SHA256"],16,64],
    "prefix_nonzero"->Length[prefix["NonzeroValues"]],
    "prefix_active_latent"->Length[prefixLatent],
    "component"->Association[]
|>;
Do[
    started=AbsoluteTime[];
    tail=Import[FileNameJoin[{workDirectory,"qbar-three-loop-"<>name<>"-tail.wxf"}]];
    result=MemoryConstrained[prefix.tail,4*1024^3,$Failed];
    If[result===$Failed,Print[name,": contraction exceeded 4GiB cap"];Exit[1]];
    stored=Length[result["NonzeroValues"]];
    nonzero=Count[result["NonzeroValues"],Except[0]];
    absoluteSum=Total[Abs[result["NonzeroValues"]]];
    summary=<|
        "dimension"->Dimensions[result],"common_denominator"->tailRecord[name]["common_denominator"],
        "latent_support_overlap"->Length[Intersection[prefixLatent,Union[tail["NonzeroPositions"][[All,1]]]]],
        "stored_entry_count"->stored,"word_count"->nonzero,"leading_symbol_zero"->(nonzero==0),
        "sum_absolute_scaled_coefficients"->absoluteSum,
        "seconds"->AbsoluteTime[]-started
    |>;
    If[nonzero>0,
        filename="qbar-three-loop-"<>name<>"-limit.wxf";
        Export[FileNameJoin[{workDirectory,filename}],result,"WXF"];
        AssociateTo[summary,"file"->filename];
        sampleIndex=First[FirstPosition[result["NonzeroValues"],Except[0],Missing["NotFound"],{1}]];
        sample=result["NonzeroPositions"][[sampleIndex]];
        word=Join[IntegerDigits[sample[[1]]-1,21,4],IntegerDigits[sample[[2]]-1,21,2]];
        AssociateTo[summary,{"sample_word"->word,"sample_scaled_coefficient"->Extract[result,sample]}]
    ];
    Print[name,": ",summary];
    AssociateTo[record["component"],name->summary];
    Clear[tail,result],
    {name,{"odd1","odd2","odd3"}}
];
Export[FileNameJoin[{workDirectory,"qbar-three-loop-odd-limit.json"}],record,"RawJSON"];

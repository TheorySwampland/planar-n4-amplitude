(* Apply the exact normal-cone letter map to the last two slots only. *)

workDirectory=DirectoryName[$InputFileName];
sourceDirectory=FileNameJoin[{workDirectory,"source","arxiv-2605.28955v2","anc"}];
alphabet=Import[FileNameJoin[{workDirectory,"qbar-longitudinal-alphabet.json"}],"RawJSON"];
letterMatrix=SparseArray[alphabet["letter_matrix"]];
pairMatrix=KroneckerProduct[letterMatrix,letterMatrix];
record=Association[];
Do[
    started=AbsoluteTime[];
    sourceName="NMHVFF3L4pt_Ratio_cop56_"<>name<>".wxf";
    tensor=Import[FileNameJoin[{sourceDirectory,sourceName}]];
    dimension=Dimensions[tensor];
    denominator=Apply[LCM,Denominator[tensor["NonzeroValues"]]];
    projected=ArrayReshape[denominator*tensor,{First[dimension],88^2}].pairMatrix;
    stored=Length[projected["NonzeroValues"]];
    mask=Unitize[projected["NonzeroValues"]];
    projected=SparseArray[
        Thread[Pick[projected["NonzeroPositions"],mask,1]->Pick[projected["NonzeroValues"],mask,1]],
        Dimensions[projected]
    ];
    nonzero=Length[projected["NonzeroValues"]];
    filename="qbar-three-loop-"<>name<>"-tail.wxf";
    Export[FileNameJoin[{workDirectory,filename}],projected,"WXF"];
    summary=<|
        "input_dimension"->dimension,"common_denominator"->denominator,
        "projected_dimension"->Dimensions[projected],"stored_before_pruning"->stored,"projected_nonzero"->nonzero,
        "active_latent"->Length[Union[projected["NonzeroPositions"][[All,1]]]],
        "byte_count"->ByteCount[projected],"seconds"->AbsoluteTime[]-started,
        "file"->filename
    |>;
    Print[name,": ",summary];
    AssociateTo[record,name->summary];
    Clear[tensor,projected],
    {name,{"odd1","odd2","odd3"}}
];
Export[FileNameJoin[{workDirectory,"qbar-three-loop-odd-tail.json"}],record,"RawJSON"];

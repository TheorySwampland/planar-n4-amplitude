(* Inspect compressed three-loop ratio symbols without forming the full tensor. *)

workDirectory=DirectoryName[$InputFileName];
sourceDirectory=FileNameJoin[{workDirectory,"source","arxiv-2605.28955v2","anc"}];
componentName={"1234","56_odd1","56_odd2","56_odd3"};
record=Association[];
Do[
    sourceName="NMHVFF3L4pt_Ratio_cop"<>name<>".wxf";
    tensor=Import[FileNameJoin[{sourceDirectory,sourceName}]];
    summary=<|
        "file"->sourceName,
        "head"->ToString[Head[tensor]],
        "dimension"->Dimensions[tensor],
        "nonzero"->Length[tensor["NonzeroValues"]],
        "byte_count"->ByteCount[tensor],
        "coefficient_denominator"->Union[Denominator[tensor["NonzeroValues"]]]
    |>;
    Print[summary];
    AssociateTo[record,name->summary];
    Clear[tensor],
    {name,componentName}
];
Export[FileNameJoin[{workDirectory,"qbar-three-loop-odd-inspect.json"}],record,"RawJSON"];

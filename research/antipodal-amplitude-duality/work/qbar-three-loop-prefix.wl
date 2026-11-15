(* Pull the first four slots of the factorized three-loop ratio data back,
   retaining the latent coproduct index and every regulator letter.
   Contracted axes are moved first to bound sparse row-pointer storage. *)

workDirectory=DirectoryName[$InputFileName];
sourceDirectory=FileNameJoin[{workDirectory,"source","arxiv-2605.28955v2","anc"}];

Clear[pruneSparse];
pruneSparse[tensor_SparseArray]:=Module[{positions,values,selector},
    positions=tensor["NonzeroPositions"];
    values=tensor["NonzeroValues"];
    selector=Unitize[values];
    SparseArray[
        Thread[Pick[positions,selector,1]->Pick[values,selector,1]],
        Dimensions[tensor]
    ]
];

Clear[pullbackFirstAxis];
pullbackFirstAxis[tensor_SparseArray,image_SparseArray,slot_Integer]:=Module[
    {dimensions,rank,order,permutation,rotated,matrix,product,rotatedDimensions,result,
     positions,values,activeColumns,columnIndex,compressed,logicalColumns,selector},
    dimensions=Dimensions[tensor];
    rank=Length[dimensions];
    order=Prepend[Delete[Range[rank],slot],slot];
    permutation=Ordering[order];
    rotated=Transpose[tensor,permutation];
    If[Dimensions[rotated]=!=dimensions[[order]],Print["Axis permutation failed"];Abort[]];
    matrix=ArrayReshape[rotated,{dimensions[[slot]],Apply[Times,Delete[dimensions,slot]]}];
    (* Sparse Dot can allocate a marker array at the logical column dimension.
       Compress observed columns first; the largest first-stage dimension is
       more than two billion, although only 609921 input entries are present. *)
    logicalColumns=Dimensions[matrix][[2]];
    positions=matrix["NonzeroPositions"];
    values=matrix["NonzeroValues"];
    selector=Unitize[values];
    positions=Pick[positions,selector,1];
    values=Pick[values,selector,1];
    Clear[selector];
    If[Length[values]==0,
        Return[SparseArray[{},ReplacePart[dimensions,slot->Dimensions[image][[2]]]]]
    ];
    activeColumns=Union[positions[[All,2]]];
    columnIndex=AssociationThread[activeColumns,Range[Length[activeColumns]]];
    positions[[All,2]]=Lookup[columnIndex,positions[[All,2]]];
    compressed=SparseArray[Thread[positions->values],{dimensions[[slot]],Length[activeColumns]}];
    Clear[rotated,matrix,positions,values,columnIndex];
    product=pruneSparse[Transpose[image].compressed];
    Clear[compressed];
    positions=product["NonzeroPositions"];
    values=product["NonzeroValues"];
    If[Length[values]>0,positions[[All,2]]=activeColumns[[positions[[All,2]]]]];
    product=SparseArray[Thread[positions->values],{Dimensions[image][[2]],logicalColumns}];
    Clear[positions,values,activeColumns];
    rotatedDimensions=Prepend[Delete[dimensions,slot],Dimensions[image][[2]]];
    result=Transpose[ArrayReshape[product,rotatedDimensions],order];
    If[Dimensions[result]=!=ReplacePart[dimensions,slot->Dimensions[image][[2]]],
        Print["Inverse axis permutation failed"];Abort[]
    ];
    result
];

(* Bounded non-square check fixes the index convention of Transpose. *)
testTensor=SparseArray[Array[Function[Null,FromDigits[{##},10]],{2,3,4}]];
Do[
    testImage=SparseArray[Table[If[EvenQ[i+j],i-j,0],{i,Dimensions[testTensor][[testSlot]]},{j,2}]];
    testDimensions=ReplacePart[Dimensions[testTensor],testSlot->2];
    directValue[indices__Integer]:=Module[{position={indices}},
        Total[Table[
            Extract[testTensor,ReplacePart[position,testSlot->k]]*testImage[[k,position[[testSlot]]]],
            {k,Dimensions[testTensor][[testSlot]]}
        ]]
    ];
    If[Normal[pullbackFirstAxis[testTensor,testImage,testSlot]]=!=Array[directValue,testDimensions],
        Print["Sparse axis check failed at ",testSlot];Abort[]
    ],
    {testSlot,3}
];
Clear[testTensor,testImage,testDimensions,directValue];

(* Dot may retain explicit zero storage. Storage count is not tensor support. *)
zeroTestLeft=SparseArray[{{1,1}->1,{1,2}->1,{2,1}->1,{2,2}->-1},{2,2}];
zeroTestRight=SparseArray[{{1,1}->1,{2,1}->-1},{2,1}];
zeroTestProduct=zeroTestLeft.zeroTestRight;
zeroTestClean=pruneSparse[zeroTestProduct];
If[Normal[zeroTestClean]=!=Normal[zeroTestProduct]||
   Count[zeroTestClean["NonzeroValues"],0]=!=0||
   Length[zeroTestClean["NonzeroValues"]]=!=1,
    Print["Explicit-zero pruning failed"];Abort[]
];
Clear[zeroTestLeft,zeroTestRight,zeroTestProduct,zeroTestClean];

alphabet=Import[FileNameJoin[{workDirectory,"qbar-longitudinal-alphabet.json"}],"RawJSON"];
image=SparseArray[alphabet["letter_matrix"]];
prefix=Import[FileNameJoin[{sourceDirectory,"NMHVFF3L4pt_Ratio_cop1234.wxf"}]];
If[Dimensions[prefix]=!={88,88,88,88,3197},Print["Unexpected source dimensions"];Abort[]];
If[Dimensions[image]=!={88,21},Print["Unexpected alphabet dimensions"];Abort[]];

record=<|
    "scope"->"Exact first-four-slot normal-cone pullback, latent index uncontracted",
    "source"->"NMHVFF3L4pt_Ratio_cop1234.wxf",
    "regulator_basis_index"->0,
    "axis_order"->{4,3,2,1},
    "source_dimensions"->Dimensions[prefix],
    "source_stored_entry_count"->Length[prefix["NonzeroValues"]],
    "source_nonzero"->Count[Unitize[prefix["NonzeroValues"]],1],
    "axis_permutation_check"->True,
    "explicit_zero_pruning_check"->True,
    "stage"->{}
|>;
started=AbsoluteTime[];
Do[
    next=MemoryConstrained[pullbackFirstAxis[prefix,image,slot],2*1024^3,$Failed];
    If[next===$Failed,
        Export[FileNameJoin[{workDirectory,"qbar-three-loop-prefix-checkpoint.wxf"}],prefix,"WXF"];
        record["stopped_before_slot"]=slot;
        record["status"]="Bounded memory limit reached; checkpoint preserves preceding stage";
        Export[FileNameJoin[{workDirectory,"qbar-three-loop-prefix.json"}],record,"RawJSON"];
        Print[record];Exit[2]
    ];
    prefix=next;Clear[next];
    stage=<|
        "slot"->slot,"dimensions"->Dimensions[prefix],
        "stored_entry_count"->Length[prefix["NonzeroValues"]],
        "nonzero"->Count[Unitize[prefix["NonzeroValues"]],1],
        "byte_count"->ByteCount[prefix],"seconds"->AbsoluteTime[]-started
    |>;
    If[stage["stored_entry_count"]=!=stage["nonzero"],
        Print["Unexpected explicit zero after cleanup"];Abort[]
    ];
    record["stage"]=Append[record["stage"],stage];
    Print[stage];
    If[stage["nonzero"]>8000000,
        Export[FileNameJoin[{workDirectory,"qbar-three-loop-prefix-checkpoint.wxf"}],prefix,"WXF"];
        record["status"]="Eight-million-entry bound reached; checkpoint preserves current stage";
        Export[FileNameJoin[{workDirectory,"qbar-three-loop-prefix.json"}],record,"RawJSON"];
        Exit[2]
    ];
    ClearSystemCache[],
    {slot,{4,3,2,1}}
];
If[Dimensions[prefix]=!={21,21,21,21,3197},Print["Unexpected final dimensions"];Abort[]];
output=ArrayReshape[prefix,{21^4,3197}];
Export[FileNameJoin[{workDirectory,"qbar-three-loop-prefix.wxf"}],output,"WXF"];
record["status"]="complete";
record["output_dimensions"]=Dimensions[output];
record["output_stored_entry_count"]=Length[output["NonzeroValues"]];
record["output_nonzero"]=Count[Unitize[output["NonzeroValues"]],1];
record["seconds"]=AbsoluteTime[]-started;
Export[FileNameJoin[{workDirectory,"qbar-three-loop-prefix.json"}],record,"RawJSON"];
Print["Finished ",record["output_dimensions"]," nonzero ",record["output_nonzero"]];

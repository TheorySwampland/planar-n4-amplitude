(* Regional NMHV prefactor measures with the common Grassmann projection.
   Convention: R_i=O_i and bar R_i=-B_i.  Every kernel includes eps^2
   and the longitudinal Jacobian d tau/d T.  The first nonzero coefficient
   and its power of h are retained; a positive power is suppressed.

   The two triangle traces are divided by r_2 and r_1 respectively.
   In all left charts these roots have nonzero limits 1-u and u+v;
   in the right charts they tend to 1-u and 1-v.  Their leading constants
   suffice even at a rational prefactor pole. *)

workDirectory=DirectoryName[$InputFileName];
Clear[eps,tau,u,v,h,T];
raw=Import[FileNameJoin[{workDirectory,"qbar-endpoint-exact.json"}],"RawJSON"];
exact=Map[Map[ToExpression,#]&,raw];
ordinary=exact["ordinary"];
boundary=exact["boundary"];
even=Map[Factor,ordinary-boundary];
odd=Map[Factor,ordinary+boundary];
names=Join[Table["even"<>ToString[i],{i,4}],
    Table["odd"<>ToString[i],{i,3}],{"triangle1","triangle2","tree"}];

leadingRational[expression_]:=Module[{r,n,d,pn,pd,c},
    r=Factor[expression];
    If[r===0,Return[<|"power"->Null,"coefficient"->"0"|>]];
    n=Numerator[r]//Expand;
    d=Denominator[r]//Expand;
    pn=Exponent[n,h,Min];
    pd=Exponent[d,h,Min];
    c=Factor[Coefficient[n,h,pn]/Coefficient[d,h,pd]];
    <|"power"->pn-pd,"coefficient"->ToString[c,InputForm]|>
];

region[name_,rules_,jacobian_,roots_:{1-u,u+v}]:=Module[{kernel,measure,leading},
    kernel=Join[even,odd[[1;;3]],exact["triangle_trace"]/roots,{Total[even]/2}];
    measure=Map[Factor[ReplaceAll[eps^2*#,rules]*jacobian]&,kernel];
    leading=Map[leadingRational,measure];
    Print[name,": ",AssociationThread[names,leading]];
    <|
        "substitution"->Map[ToString[#,InputForm]&,rules],
        "jacobian"->ToString[jacobian,InputForm],
        "triangle_root_limits"->Map[ToString[#,InputForm]&,roots],
        "kernel"->AssociationThread[names,leading]
    |>
];

result=<|
    "convention"->"R_i=O_i; bar R_i=-B_i; kernels include eps^2*d tau/dT",
    "triangle_root_limits"-><|"triangle1"->"1-u","triangle2"->"u+v"|>,
    "exact_odd_relation"->ToString[Factor[{1,-1,1,-1}.odd],InputForm],
    "exact_even3"->ToString[even[[3]],InputForm],
    "exact_odd3"->ToString[odd[[3]],InputForm],
    "negative_left"->region["negative_left",{eps->-h,tau->h*T},h],
    "positive_left"->region["positive_left",{eps->h,tau->h*T},h],
    "positive_pole"->region["positive_pole",{eps->h,tau->h*(u+v)/v+h^2*T},h^2],
    "positive_spurious_pole"->region["positive_spurious_pole",
        {eps->h,tau->h/(1-u)+h^2*T},h^2],
    "negative_right"->region["negative_right",{eps->-h,tau->T/h},1/h,{1-u,1-v}],
    "negative_right_power2"->region["negative_right_power2",
        {eps->-h,tau->T/h^2},1/h^2,{1-u,1-v}],
    "negative_right_power3"->region["negative_right_power3",
        {eps->-h,tau->T/h^3},1/h^3,{1-u,1-v}],
    "negative_right_spurious1"->region["negative_right_spurious1",
        {eps->-h,tau->(1-u)/(h*v)+T},1,{1-u,1-v}],
    "negative_right_spurious2"->region["negative_right_spurious2",
        {eps->-h,tau->u/(h*(1-v))+T},1,{1-u,1-v}]
|>;
Export[FileNameJoin[{workDirectory,"qbar-nmhv-regional-prefactor.json"}],result,"RawJSON"];

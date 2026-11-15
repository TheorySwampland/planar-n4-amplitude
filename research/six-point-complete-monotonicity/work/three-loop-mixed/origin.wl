(* Differentiate the exact total-degree-one origin data for signed log E. *)
base=DirectoryName[$InputFileName];
vars={u,v,w};
logVariable[x_]:=-Log[x];
r21First[x_]:=x*(logVariable[x]^2/2+logVariable[x]+1-Zeta[2])/16;
r11First[x_]:=-x*(
    logVariable[x]^2/2+(2+2*Zeta[2])*logVariable[x]+3+Zeta[2]+Zeta[3]
)/4;
axisTerm[x_,y_,z_]:=r21First[x]*(
    logVariable[y]^2*logVariable[z]+logVariable[y]*logVariable[z]^2
)+r11First[x]*logVariable[y]*logVariable[z];
firstPower=axisTerm[u,v,w]+axisTerm[v,w,u]+axisTerm[w,u,v];
triple=D[firstPower,u,v,w];
sixth=D[firstPower,{u,2},{v,2},{w,2}];
diagonal[expr_]:=ReplaceAll[
    ReplaceAll[expr,{u->x,v->x,w->x}]//Expand,
    Log[x]->-t
]//Together;
tripleExpected=3*(
    t^3-t^2-(2+6*Zeta[2])*t-2+2*Zeta[2]-2*Zeta[3]
)/(8*x^2);
sixthExpected=3*(1+2*Zeta[2]-t^2)/(4*x^5);
residual={
    diagonal[triple]-tripleExpected,
    diagonal[sixth]-sixthExpected
}//FullSimplify;
result=<|
    "log_convention"->"t=-log(x); h3=-[a^3]log(E)",
    "r21_first_power"->ToString[r21First[u],InputForm],
    "r11_first_power"->ToString[r11First[u],InputForm],
    "triple_diagonal"->ToString[tripleExpected,InputForm],
    "sixth_diagonal"->ToString[sixthExpected,InputForm],
    "identity_residual"->Map[ToString[#,InputForm]&,residual]
|>;
Export[FileNameJoin[{base,"origin.json"}],result,"RawJSON"];
Print["Exact asymptotic differentiation residuals: ",residual];

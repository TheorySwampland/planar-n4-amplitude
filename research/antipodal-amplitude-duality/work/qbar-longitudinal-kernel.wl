(* Longitudinal source kernels on the rationalized conic. *)

workDirectory=DirectoryName[$InputFileName];
w=1-u-v;
s=1-u;
tauX=(v*x-u*w)*(x+1)/((w-v*x)*(x+u));
radX=s*(v*x^2+u*w)/((w-v*x)*(x+u));
kernelTau=<|
    "even1"->(tau-u)/(tau*s*v*(tau+u)),
    "even2"->-1/(tau*v*w),
    "even4"->(tau*u-1)/(tau*s*w*(1+tau*u)),
    "triangle1"->-1/(tau*w*s),
    "triangle2"->(tau*(1-v)-u-v)/(tau*v*w*rad)
|>;
kernelX=Map[Factor[ReplaceAll[#,{tau->tauX,rad->radX}]*D[tauX,x]]&,kernelTau];
partialFraction=Map[Apart[#,x]&,kernelX];
Print["Kernel partial fractions: ",partialFraction];
Put[<|
    "tau"->tauX,"rad"->radX,
    "kernelX"->kernelX,"partialFraction"->partialFraction,
    "lower"->u*w/v,"upper"->w/v
|>,FileNameJoin[{workDirectory,"qbar-longitudinal-kernel-result.wl"}]];

(* Apply the fixed primitive functional to the pure weight-seven sector only. *)
base=DirectoryName[$InputFileName];
certificate=Import[FileNameJoin[{base,"odd-structure.json"}],"RawJSON"];
functional=certificate["odd_functional"];
expression=Get[FileNameJoin[{base,"ordinary-3.m"}]];

projected=Total[Map[
    Function[row,ToExpression[row["coefficient"]]*Coefficient[expression,G[7,row["index"]]]],
    functional
]]//Together//Factor;

epsilon=1-u-v-w;
delta=epsilon^2-4*u*v*w;
expected=-(u-v)*(epsilon*(1-u-v+2*w)+2*u*v*w)/(64*r*delta^2);
residual=Together[projected-expected];
If[residual=!=0,Print["Projection mismatch: ",InputForm[residual]];Abort[]];
Put[projected,FileNameJoin[{base,"odd-top.m"}]];
Export[FileNameJoin[{base,"odd-top.json"}],<|
    "target"->"pure weight-seven sector of -E4_uvw; algebraic prefactors held fixed",
    "r"->"positive sqrt(Delta) on P",
    "projection"->ToString[expected,InputForm],
    "identity_residual"->ToString[residual,InputForm]
|>,"RawJSON"];
Print["Exact projection residual: ",residual];

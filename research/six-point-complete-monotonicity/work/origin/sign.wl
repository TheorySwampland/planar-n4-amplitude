(* Inspect the author-supplied 25-loop origin expansion; no full-amplitude derivatives are evaluated. *)

originDirectory=DirectoryName[$InputFileName];
Get[FileNameJoin[{originDirectory,"GammaCalNDExpansionsL25.m"}]];

gammaOctSeries=Series[GammaOctExact,{g,0,50}]//Normal;
determinantOctSeries=Series[DOctExact,{g,0,50}]//Normal;
constantSeries=lnCalN-DHex-determinantOctSeries/2;

signRows=Table[
    {
        loop,
        (-1)^(loop+1)*Coefficient[gammaOctSeries,g,2*loop],
        (-1)^(loop+1)*Coefficient[GammaHex,g,2*loop],
        (-1)^(loop+1)*Coefficient[gammaOctSeries-GammaHex,g,2*loop],
        (-1)^loop*Coefficient[constantSeries,g,2*loop]
    },
    {loop,1,25}
];

Print[N[signRows,20]];
Export[FileNameJoin[{originDirectory,"sign.json"}],N[signRows,25],"RawJSON"];

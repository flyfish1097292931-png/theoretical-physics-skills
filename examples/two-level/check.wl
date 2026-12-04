(* Exact-parameter example. Run with wolframscript -file examples/two-level/check.wl *)
ClearAll[model, gap, measured, wrong];
model[d_, g_] := {{d, g}, {g, -d}};
gap[d_, g_] := 2 Sqrt[d^2 + g^2];
wrong[d_, g_] := 2 Sqrt[d^2 + (2 g)^2];
measured[d_, g_] := With[{e = Sort[Eigenvalues[model[d,g]]]}, Last[e] - First[e]];
points = {{1,0}, {0,0}, {0,1/2}, {3/5,4/5}, {3/5,-4/5}};
observed = measured @@@ points;
checks = {observed === {2,0,1,2,2}, observed === gap @@@ points,
  wrong[1,0] === measured[1,0], wrong[0,1/2] === 2, wrong[0,1/2] =!= measured[0,1/2]};
Print[InputForm[{observed, checks}]];
Exit[If[And @@ checks, 0, 1]];

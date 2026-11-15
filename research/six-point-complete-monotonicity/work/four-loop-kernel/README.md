# Four-loop bulk artifact

This directory preserves the exact structural extraction for [four-loop-kernel.md](../four-loop-kernel.md). The target is \(-\partial_u\partial_v\partial_w\mathcal E^{(4)}\), with \(\mathcal E^{(4)}=\mathtt{euvw[4]}/16\) and no cosmic rescaling.

## Provenance

* Original primary input: [hexagon_coproducts_5loops.m](../three-loop/hexagon_coproducts_5loops.m), supplied through the [official Steinmann repository](https://s3df.slac.stanford.edu/people/lance/Steinmann/index.html), ancillary to [arXiv:1609.00669](https://arxiv.org/abs/1609.00669). SHA-256: `337fa11cb69400d82eafcd3318086198e6da4b151fdfcf7eb90e6aa6e1454b72`.
* Exact sparse export: [system-exact.json](../four-loop-scan/system-exact.json), produced by [extract.wl](../four-loop-scan/extract.wl). SHA-256: `d054eb66b78ecda28f3e07198a7c560bcd8cfdc38b15761507684a45482553ff`. This export retains the full weight-eight source basis.
* Ladder recursion: the retained primary source [omega.tex](../two-loop/source/1806.01361v2/omega.tex), from [arXiv:1806.01361v2](https://arxiv.org/abs/1806.01361).

The original inputs are reused in place. No numerical amplitude jet or fitted function identity enters the extraction.

## Reproduction

```sh
uv run research/six-point-complete-monotonicity/work/four-loop-kernel/extract.py
WolframKernel -script research/six-point-complete-monotonicity/work/four-loop-kernel/ordinary.wl
```

The first command records the normalized amplitude vector, all first coproducts, exact source hashes, and basis parity. The second command computes the ordinary mixed derivative, its even-entry contribution, and the zero residual of the normalized-odd operator identity. The `.m` expressions and JSON coefficient arrays retain the exact formulas, including rational kinematic factors and the formal root \(r=\sqrt\Delta\).

The companion ladder and primitive-functional artifacts specify their own finite constructions. These are structural algebra results; no sign certificate for the four-loop amplitude is claimed.
